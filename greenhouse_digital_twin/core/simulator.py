"""Domain-level V1 simulator API."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import timedelta
from math import isfinite

from ..actuators.base import ActuatorLimits, clip_action
from ..actuators.heating import HeatingActuator, HeatingParameters
from ..actuators.led import LEDActuator, LEDParameters
from ..actuators.ventilation import VentilationActuator, VentilationParameters
from ..actuators.screens import ScreenActuator, ScreenParameters
from ..actuators.co2 import CO2Actuator, CO2Parameters
from ..actuators.irrigation import IrrigationActuator, IrrigationParameters
from ..climate.physics import ClimateParameters, outdoor_humidity_ratio, update_climate_state
from ..climate.coupling import build_coupled_flux_bundle, merge_flux_bundles
from ..climate.action_effect_models import (
    ActionEffectModelParameters,
    NATURAL_VENTILATION_CANDIDATE,
    SHARED_AIRFLOW_CANDIDATE,
    PIPE_HEAT_TRANSFER_CANDIDATE,
    natural_ventilation_output,
    pipe_heat_transfer_output,
    screen_optical_components,
    shared_airflow_output,
)
from ..climate.structure_models import StructureModelParameters
from ..climate.typed_update import advance_state_from_flux_bundle
from ..data.contracts import FluxBundle
from ..data.contracts import CommandAfterConstraints, PhysicalCommand, RealizedActuatorState
from ..data.command_adapters import action_to_command_after_constraints, action_to_physical_command, actuator_trace_to_realized_states, observed_output_to_realized_states
from ..data.schema import Action, Disturbance, GreenhouseState, ObservedActuatorOutput
from .snapshot import SimulationSnapshot


@dataclass(frozen=True)
class SimulatorParameters:
    climate: ClimateParameters = field(default_factory=ClimateParameters)
    limits: ActuatorLimits = field(default_factory=ActuatorLimits)
    heating: HeatingParameters = field(default_factory=HeatingParameters)
    led: LEDParameters = field(default_factory=LEDParameters)
    ventilation: VentilationParameters = field(default_factory=VentilationParameters)
    screens: ScreenParameters = field(default_factory=ScreenParameters)
    co2: CO2Parameters = field(default_factory=CO2Parameters)
    irrigation: IrrigationParameters = field(default_factory=IrrigationParameters)
    # Effective initial conversion from the AGC one-step dosage calibration;
    # this is not a gas-system specification and remains separately auditable.
    co2_dosage_to_ppm_m2_kg: float = 200_000.0
    # Explicit physical interpretation of the effective AGC dosage mapping.
    # When set, retained ppm = dosage / air_capacity * efficiency.  ``None``
    # preserves the legacy effective conversion for backward compatibility.
    co2_injection_retention_efficiency: float | None = None
    # The AGC actuation-state semantics improve one-step identification in a
    # gated diagnostic, but worsened full measured-output replay.  Keep raw
    # metered dosage as the default until that semantic conflict is resolved.
    gate_observed_co2_dosage_by_state: bool = False
    # Effective observed-output mapping, separate from command-side heating
    # capacity.  It is calibrated from measured pipe temperature and remains
    # explicit so it cannot be mistaken for a hidden unit conversion.
    observed_pipe_heat_gain_w_m2_k: float = 250.0 / 45.0
    # The AGC channel is named ``energy_use.heating`` and its metadata says MJ.
    # The official Challenge derivation and exact row identity make it a
    # pipe/air-temperature-derived 5-minute heating proxy; they do not make it
    # an independent calorimeter. The per-area interpretation is retained from
    # the existing local semantic mapping. The area field remains diagnostic
    # only and must not divide this value a second time.
    observed_heating_energy_efficiency: float = 1.0
    prefer_observed_heating_energy: bool = True
    observed_compartment_area_m2: float | None = None
    # Explicit uncertainty in the within-interval timing of an observed CO2
    # dose.  ``uniform`` is the runtime default; alternatives are diagnostic
    # candidates and preserve the same integrated dose over dt.
    observed_co2_delivery_profile: str = "uniform"
    internal_substep_s: float = 30.0
    # Literature-derived action-effect candidates. The legacy model remains
    # the default and preserves existing replay semantics.
    action_effects: ActionEffectModelParameters = field(default_factory=ActionEffectModelParameters)
    structure: StructureModelParameters = field(default_factory=StructureModelParameters)

    def __post_init__(self) -> None:
        if not isfinite(self.internal_substep_s) or self.internal_substep_s <= 0:
            raise ValueError("internal_substep_s must be finite and positive")
        if self.structure.mode != "disabled" and self.climate.thermal_storage_capacity_j_m2_k > 0.0:
            raise ValueError(
                "candidate structure models cannot be combined with the legacy thermal storage state"
            )
        if self.action_effects.ventilation_model == SHARED_AIRFLOW_CANDIDATE:
            if any(
                value is not None
                for value in (
                    self.climate.humidity_ventilation_gain_s_inv,
                    self.climate.thermal_ventilation_gain_w_m2_k,
                    self.climate.co2_ventilation_gain_s_inv,
                )
            ):
                raise ValueError(
                    "shared airflow candidate cannot use independent legacy ventilation gains"
                )


@dataclass(frozen=True)
class SimulationResult:
    next_state: GreenhouseState
    requested_action: Action
    applied_action: Action
    diagnostics: dict[str, float | str | tuple[str, ...]]
    actuator_outputs: dict[str, float] = field(default_factory=dict)
    # One entry per internal substep.  This is intentionally separate from
    # aggregate diagnostics so command-side clipping and actuator dynamics
    # cannot be mistaken for the final climate balance.
    actuator_trace: tuple[dict[str, object], ...] = ()
    # Typed diagnostic coupling records.  The V1 climate solver remains the
    # sole state-update owner; this bundle is not fed back into the solver.
    flux_bundle: FluxBundle = field(default_factory=FluxBundle)
    physical_command: PhysicalCommand | None = None
    command_after_constraints: CommandAfterConstraints | None = None
    realized_actuator_states: tuple[RealizedActuatorState, ...] = ()
    # Per-substep bundles are retained so an experimental central updater can
    # replay the same realized actuator boundary without treating summed
    # rates as one interval rate.
    substep_flux_bundles: tuple[FluxBundle, ...] = ()
    substep_durations_s: tuple[float, ...] = ()


@dataclass(frozen=True)
class ObservedOutputResult:
    next_state: GreenhouseState
    observed_output: ObservedActuatorOutput
    diagnostics: dict[str, float | str | tuple[str, ...]]
    flux_bundle: FluxBundle = field(default_factory=FluxBundle)
    realized_actuator_states: tuple[RealizedActuatorState, ...] = ()
    substep_flux_bundles: tuple[FluxBundle, ...] = ()
    substep_durations_s: tuple[float, ...] = ()


class GreenhouseSimulator:
    """Low-level physical-command simulator.

    High-level setpoint controllers are intentionally outside this class.
    """

    def __init__(self, parameters: SimulatorParameters = SimulatorParameters()):
        self.parameters = parameters
        self.heating = HeatingActuator(parameters.heating)
        self.led = LEDActuator(parameters.led)
        self.ventilation = VentilationActuator(parameters.ventilation)
        self.screens = ScreenActuator(parameters.screens)
        self.co2 = CO2Actuator(parameters.co2)
        self.irrigation = IrrigationActuator(parameters.irrigation)

    def _typed_thermal_capacities(self) -> dict[str, float]:
        """Return capacities for hidden nodes explicitly enabled in V2."""

        climate = self.parameters.climate
        capacities: dict[str, float] = {}
        structure = self.parameters.structure
        if structure.mode == "lumped_structure":
            capacities["structure"] = float(structure.structure_capacity_j_m2_k)
        elif structure.mode == "multi_node_candidate":
            capacities.update({
                "glass": float(structure.glass_capacity_j_m2_k),
                "top_air": 1.2 * float(structure.top_air_volume_m3_m2) * float(climate.air_heat_capacity_j_kg_k),
                "canopy": float(structure.canopy_capacity_j_m2_k),
                "floor": float(structure.floor_capacity_j_m2_k),
                "thermal_screen": float(structure.screen_capacity_j_m2_k),
            })
        return capacities

    def reset(self, state: GreenhouseState) -> GreenhouseState:
        self.heating.reset(state.pipe_temperature_c)
        self.led.reset()
        self.ventilation.reset()
        self.screens.reset(state.energy_screen_position_pct, state.blackout_screen_position_pct)
        self.co2.reset()
        self.irrigation.reset()
        return state

    def snapshot(
        self,
        state: GreenhouseState,
        controller_state: dict[str, object] | None = None,
        observation_queue: list[dict[str, object]] | None = None,
        event_queue: list[dict[str, object]] | None = None,
        random_state: dict[str, object] | None = None,
        runtime_config: dict[str, object] | None = None,
    ) -> SimulationSnapshot:
        """Capture state and all mutable actuator internals for later resume."""

        self._synchronize_actuator_state(state)
        return SimulationSnapshot(
            state,
            {
                "heating_pipe_temperature_c": self.heating.pipe_temperature_c,
                "heating_applied_request": self.heating.applied_request,
                "ventilation_opening_pct": self.ventilation.opening_pct,
                "energy_screen_position_pct": self.screens.energy_position_pct,
                "blackout_screen_position_pct": self.screens.blackout_position_pct,
                "led_activation_pct": self.led.activation_pct,
                "co2_applied_request": self.co2.applied_request,
                "co2_cumulative_request_seconds": self.co2.cumulative_request_seconds,
                "irrigation_applied_duration_s": self.irrigation.applied_duration_s,
                "irrigation_cumulative_water_kg_m2": self.irrigation.cumulative_water_kg_m2,
            },
            controller_state=controller_state,
            observation_queue=observation_queue,
            simulation_time=state.timestamp,
            event_queue=event_queue,
            random_state=random_state,
            runtime_config=runtime_config,
        )

    def restore(self, snapshot: SimulationSnapshot) -> GreenhouseState:
        """Restore a snapshot and return its explicit domain state."""

        values = snapshot.actuator_state
        self.heating.pipe_temperature_c = values.get(
            "heating_pipe_temperature_c", snapshot.state.pipe_temperature_c
        )
        self.heating.applied_request = values.get(
            "heating_applied_request", snapshot.state.heating_applied_request or 0.0
        )
        self.ventilation.opening_pct = values.get(
            "ventilation_opening_pct", snapshot.state.ventilation_applied_opening_pct or 0.0
        )
        self.screens.energy_position_pct = values.get(
            "energy_screen_position_pct", snapshot.state.energy_screen_position_pct
        )
        self.screens.blackout_position_pct = values.get(
            "blackout_screen_position_pct", snapshot.state.blackout_screen_position_pct
        )
        self.led.activation_pct = values.get(
            "led_activation_pct", snapshot.state.led_activation_pct or 0.0
        )
        self.co2.applied_request = values.get(
            "co2_applied_request", snapshot.state.co2_applied_request or 0.0
        )
        self.co2.cumulative_request_seconds = values.get("co2_cumulative_request_seconds", 0.0)
        self.irrigation.applied_duration_s = values.get(
            "irrigation_applied_duration_s", snapshot.state.irrigation_applied_duration_s or 0.0
        )
        self.irrigation.cumulative_water_kg_m2 = values.get("irrigation_cumulative_water_kg_m2", 0.0)
        return snapshot.state

    def _synchronize_actuator_state(self, state: GreenhouseState) -> None:
        """Load explicit actuator states before a command-driven step.

        The optional fields keep old state objects valid while making states
        returned by V1 self-contained.  This prevents a reused simulator
        instance from leaking actuator history across episodes.
        """
        if state.heating_applied_request is not None:
            self.heating.applied_request = max(0.0, min(1.0, state.heating_applied_request))
        self.heating.pipe_temperature_c = state.pipe_temperature_c
        if state.ventilation_applied_opening_pct is not None:
            self.ventilation.opening_pct = max(0.0, min(100.0, state.ventilation_applied_opening_pct))
        self.screens.energy_position_pct = max(0.0, min(100.0, state.energy_screen_position_pct))
        self.screens.blackout_position_pct = max(0.0, min(100.0, state.blackout_screen_position_pct))
        if state.led_activation_pct is not None:
            self.led.activation_pct = max(0.0, min(100.0, state.led_activation_pct))
        if state.co2_applied_request is not None:
            self.co2.applied_request = max(0.0, min(self.parameters.co2.max_injection_request, state.co2_applied_request))
        if state.irrigation_applied_duration_s is not None:
            self.irrigation.applied_duration_s = max(0.0, min(self.parameters.irrigation.max_duration_s, state.irrigation_applied_duration_s))

    def step(self, state: GreenhouseState, action: Action, weather: Disturbance, dt: float = 300.0) -> SimulationResult:
        if not isfinite(dt) or dt <= 0:
            raise ValueError("dt must be finite and positive")
        self._synchronize_actuator_state(state)
        clipped = clip_action(action, self.parameters.limits)
        current = state
        remaining = float(dt)
        diagnostics: dict[str, float | str | tuple[str, ...]] = {
            "substeps": 0.0,
            "outdoor_co2_boundary_ppm": weather.outdoor_co2_ppm,
            "outdoor_co2_boundary_provenance": weather.outdoor_co2_provenance,
            "constraint_reasons": clipped.reasons,
            "heating_energy_j_m2": 0.0,
            "led_electricity_j_m2": 0.0,
            "co2_request_seconds": 0.0,
            "irrigation_water_kg_m2": 0.0,
            "root_zone_drainage_kg_m2": 0.0,
            "root_zone_natural_drainage_kg_m2": 0.0,
            "transpiration_water_kg_m2": 0.0,
            "root_zone_unmet_demand_kg_m2": 0.0,
            "root_zone_balance_residual_kg_m2": 0.0,
            "root_zone_balance_residual_abs_kg_m2": 0.0,
        }
        actuator_outputs: dict[str, float] = {}
        actuator_trace: list[dict[str, object]] = []
        flux_bundles: list[FluxBundle] = []
        substep_durations_s: list[float] = []
        while remaining > 1e-9:
            substep = min(self.parameters.internal_substep_s, remaining)
            substep_durations_s.append(substep)
            state_before = {
                "heating": self.heating.applied_request,
                "ventilation": self.ventilation.opening_pct,
                "energy_screen": self.screens.energy_position_pct,
                "blackout_screen": self.screens.blackout_position_pct,
                "led": self.led.activation_pct,
                "co2": self.co2.applied_request,
                "irrigation": self.irrigation.applied_duration_s,
            }
            heat = self.heating.step(
                clipped.applied.heating_request,
                substep,
                weather.outdoor_temperature_c,
            )
            if self.parameters.action_effects.heating_model == PIPE_HEAT_TRANSFER_CANDIDATE:
                heat = pipe_heat_transfer_output(
                    heat,
                    pipe_temperature_c=heat["pipe_temperature_c"],
                    air_temperature_c=current.air_temperature_c,
                    parameters=self.parameters.action_effects.pipe_heat_transfer,
                )
            led = self.led.step(clipped.applied.led_activation_pct, substep)
            ventilation = self.ventilation.step_with_dt(
                clipped.applied.ventilation_opening_pct,
                substep,
                weather.wind_speed_m_s,
                current.air_temperature_c,
                weather.outdoor_temperature_c,
            )
            if self.parameters.action_effects.ventilation_model == NATURAL_VENTILATION_CANDIDATE:
                ventilation = natural_ventilation_output(
                    ventilation,
                    opening_fraction=ventilation["opening_fraction"],
                    wind_speed_m_s=weather.wind_speed_m_s,
                    indoor_temperature_c=current.air_temperature_c,
                    outdoor_temperature_c=weather.outdoor_temperature_c,
                    parameters=self.parameters.action_effects.natural_ventilation,
                )
            if self.parameters.action_effects.ventilation_model == SHARED_AIRFLOW_CANDIDATE:
                shared_flow = shared_airflow_output(
                    lee_opening_pct=ventilation["opening_pct"],
                    wind_opening_pct=ventilation["opening_pct"],
                    wind_speed_m_s=weather.wind_speed_m_s,
                    indoor_temperature_c=current.air_temperature_c,
                    outdoor_temperature_c=weather.outdoor_temperature_c,
                    parameters=self.parameters.action_effects.natural_ventilation,
                    air_density_kg_m3=self.parameters.climate.air_density_kg_m3,
                )
                if shared_flow is not None:
                    ventilation.update({
                        "shared_ventilation_flow_m3_m2_s": shared_flow.volume_flow_m3_m2_s,
                        "shared_air_mass_flow_kg_m2_s": shared_flow.mass_flow_kg_m2_s,
                        "shared_ventilation_lee_flow_m3_m2_s": shared_flow.lee_component_m3_m2_s,
                        "shared_ventilation_wind_flow_m3_m2_s": shared_flow.wind_component_m3_m2_s,
                        "shared_ventilation_leakage_flow_m3_m2_s": shared_flow.leakage_component_m3_m2_s,
                        "shared_airflow_candidate_status": "configured",
                        "shared_airflow_candidate_status_code": 0.0,
                    })
                else:
                    missing_geometry = not self.parameters.action_effects.natural_ventilation.configured
                    ventilation.update({
                        "shared_airflow_candidate_status": (
                            "fallback_missing_geometry" if missing_geometry else "fallback_missing_parameter"
                        ),
                        "shared_airflow_candidate_status_code": 1.0 if missing_geometry else 2.0,
                    })
            screens = self.screens.step(
                clipped.applied.energy_screen_position_pct,
                clipped.applied.blackout_screen_position_pct,
                substep,
            )
            co2 = self.co2.step(clipped.applied.co2_injection_request, substep)
            # Duration is specified for the whole external step; distribute
            # it across internal substeps instead of replaying the pulse.
            irrigation = self.irrigation.step(
                clipped.applied.irrigation_duration_s * (substep / dt),
                substep,
            )
            screens.update(
                screen_optical_components(
                    screens["energy_screen_position_pct"],
                    screens["blackout_screen_position_pct"],
                    energy_transmission_reduction=self.parameters.screens.energy_screen_transmission_reduction,
                    blackout_transmission_reduction=self.parameters.screens.blackout_screen_transmission_reduction,
                )
            )
            screen_transmission = screens["transmission_fraction"]
            solar_radiation = (
                (self.parameters.climate.cover_transmission if self.parameters.climate.solar_heat_gain_fraction is None else self.parameters.climate.solar_heat_gain_fraction)
                * max(0.0, weather.global_radiation_w_m2)
                * screen_transmission
            )
            solar_par = (
                self.parameters.climate.par_from_global_radiation
                * max(0.0, weather.global_radiation_w_m2)
                * screen_transmission
            )
            actuator = {
                **heat,
                "led_heat_flux_w_m2": led["heat_flux_w_m2"],
                "solar_gain_w_m2": solar_radiation,
                "indoor_par_umol_m2_s": solar_par + led["ppfd_umol_m2_s"],
                **ventilation,
                "co2_injection_request": co2["physical_output"],
                "irrigation_water_kg_m2": irrigation["water_input_kg_m2"],
                "energy_screen_position_pct": screens["energy_screen_position_pct"],
                "blackout_screen_position_pct": screens["blackout_screen_position_pct"],
            }
            actuator_outputs = {key: float(value) for key, value in actuator.items() if isinstance(value, (int, float))}
            actuator_trace.append({
                "dt_s": substep,
                "requested_action": action,
                "applied_action": clipped.applied,
                "global_clip_reasons": clipped.reasons,
                "actuators": {
                    "heating": {
                        "raw_request": action.heating_request,
                        "applied_command": clipped.applied.heating_request,
                        "state_before": state_before["heating"],
                        "state_after": heat["applied_request"],
                        "physical_output": heat["heat_flux_w_m2"],
                        "resource_increment": heat["energy_j_m2"],
                        "internal_rate_limited": abs(heat["applied_request"] - clipped.applied.heating_request) > 1e-12,
                    },
                    "ventilation": {
                        "raw_request": action.ventilation_opening_pct,
                        "applied_command": clipped.applied.ventilation_opening_pct,
                        "state_before": state_before["ventilation"],
                        "state_after": ventilation["opening_pct"],
                        "physical_output": ventilation["air_changes_per_hour"],
                        "resource_increment": 0.0,
                        "internal_rate_limited": abs(ventilation["opening_pct"] - clipped.applied.ventilation_opening_pct) > 1e-12,
                    },
                    "energy_screen": {
                        "raw_request": action.energy_screen_position_pct,
                        "applied_command": clipped.applied.energy_screen_position_pct,
                        "state_before": state_before["energy_screen"],
                        "state_after": screens["energy_screen_position_pct"],
                        "physical_output": screens["transmission_fraction"],
                        "resource_increment": 0.0,
                        "internal_rate_limited": abs(screens["energy_screen_position_pct"] - clipped.applied.energy_screen_position_pct) > 1e-12,
                    },
                    "blackout_screen": {
                        "raw_request": action.blackout_screen_position_pct,
                        "applied_command": clipped.applied.blackout_screen_position_pct,
                        "state_before": state_before["blackout_screen"],
                        "state_after": screens["blackout_screen_position_pct"],
                        "physical_output": screens["transmission_fraction"],
                        "resource_increment": 0.0,
                        "internal_rate_limited": abs(screens["blackout_screen_position_pct"] - clipped.applied.blackout_screen_position_pct) > 1e-12,
                    },
                    "led": {
                        "raw_request": action.led_activation_pct,
                        "applied_command": clipped.applied.led_activation_pct,
                        "state_before": state_before["led"],
                        "state_after": led["activation_pct"],
                        "physical_output": led["ppfd_umol_m2_s"],
                        "resource_increment": led["electricity_j_m2"],
                        "internal_rate_limited": abs(led["activation_pct"] - clipped.applied.led_activation_pct) > 1e-12,
                    },
                    "co2": {
                        "raw_request": action.co2_injection_request,
                        "applied_command": clipped.applied.co2_injection_request,
                        "state_before": state_before["co2"],
                        "state_after": co2["applied_request"],
                        "physical_output": co2["physical_output"],
                        "resource_increment": co2["applied_request"] * substep,
                        "internal_rate_limited": abs(co2["applied_request"] - clipped.applied.co2_injection_request) > 1e-12,
                    },
                    "irrigation": {
                        "raw_request": action.irrigation_duration_s,
                        "applied_command": clipped.applied.irrigation_duration_s * (substep / dt),
                        "state_before": state_before["irrigation"],
                        "state_after": irrigation["applied_duration_s"],
                        "physical_output": irrigation["water_input_kg_m2"],
                        "resource_increment": irrigation["water_input_kg_m2"],
                        "internal_rate_limited": abs(irrigation["applied_duration_s"] - clipped.applied.irrigation_duration_s * (substep / dt)) > 1e-12,
                    },
                },
            })
            state_before_temperature = current.air_temperature_c
            state_before_humidity_ratio = current.humidity_ratio
            state_before_co2_ppm = current.co2_ppm
            current, balance = update_climate_state(
                current,
                weather,
                actuator,
                substep,
                self.parameters.climate,
                structure_parameters=self.parameters.structure,
            )
            coupling_actuator = {
                **actuator,
                "transpiration_kg_m2_s": float(balance.get("transpiration_kg_m2_s", 0.0)),
                "condensation_kg_m2_s": float(balance.get("condensation_kg_m2_s", 0.0)),
                "latent_heat_loss_w_m2": float(balance.get("latent_heat_loss_w_m2", 0.0)),
                "condensation_heat_release_w_m2": float(balance.get("condensation_heat_release_w_m2", 0.0)),
                "co2_photosynthesis_kg_m2_s": float(balance.get("co2_photosynthesis_ppm_s", 0.0)) * self.parameters.climate.co2_air_capacity_kg_m2_ppm,
                "co2_injection_kg_m2_s": float(balance.get("co2_injection_ppm_s", 0.0)) * self.parameters.climate.co2_air_capacity_kg_m2_ppm,
                "heat_emission_w_m2": float(balance.get("heat_emission_w_m2", 0.0)),
                "unresolved_heat_flux_w_m2": float(balance.get("unresolved_heat_flux_w_m2", 0.0)),
                "structure_air_heat_flux_w_m2": float(balance.get("structure_air_heat_flux_w_m2", 0.0)),
                "structure_outdoor_loss_w_m2": float(balance.get("structure_outdoor_loss_w_m2", 0.0)),
                "structure_model": str(balance.get("structure_model", "disabled")),
                "structure_input_w_m2": float(balance.get("structure_input_w_m2", 0.0)),
                "air_direct_input_w_m2": float(balance.get("air_direct_input_w_m2", 0.0)),
                "structure_input_glass_w_m2": float(balance.get("structure_input_glass_w_m2", 0.0)),
                "structure_input_top_air_w_m2": float(balance.get("structure_input_top_air_w_m2", 0.0)),
                "structure_input_canopy_w_m2": float(balance.get("structure_input_canopy_w_m2", 0.0)),
                "structure_input_floor_w_m2": float(balance.get("structure_input_floor_w_m2", 0.0)),
                "structure_input_screen_w_m2": float(balance.get("structure_input_screen_w_m2", 0.0)),
                "structure_flux_structure_to_air_w_m2": float(balance.get("structure_flux_structure_to_air_w_m2", 0.0)),
                "structure_flux_structure_to_outdoor_w_m2": float(balance.get("structure_flux_structure_to_outdoor_w_m2", 0.0)),
                "structure_flux_top_air_to_air_w_m2": float(balance.get("structure_flux_top_air_to_air_w_m2", 0.0)),
                "structure_flux_glass_to_air_w_m2": float(balance.get("structure_flux_glass_to_air_w_m2", 0.0)),
                "structure_flux_canopy_to_air_w_m2": float(balance.get("structure_flux_canopy_to_air_w_m2", 0.0)),
                "structure_flux_floor_to_air_w_m2": float(balance.get("structure_flux_floor_to_air_w_m2", 0.0)),
                "structure_flux_screen_to_air_w_m2": float(balance.get("structure_flux_screen_to_air_w_m2", 0.0)),
                "structure_flux_glass_to_outdoor_w_m2": float(balance.get("structure_flux_glass_to_outdoor_w_m2", 0.0)),
                "structure_flux_floor_to_outdoor_w_m2": float(balance.get("structure_flux_floor_to_outdoor_w_m2", 0.0)),
                "root_transpiration_kg_m2_s": float(balance.get("transpiration_kg_m2_s", 0.0)),
                "root_zone_drainage_kg_m2_s": float(balance.get("root_zone_drainage_kg_m2", 0.0)) / substep,
                "root_zone_natural_drainage_kg_m2_s": float(balance.get("root_zone_natural_drainage_kg_m2", 0.0)) / substep,
                "irrigation_water_kg_m2_s": float(actuator.get("irrigation_water_kg_m2", 0.0)) / substep,
            }
            flux_bundles.append(
                build_coupled_flux_bundle(
                    coupling_actuator,
                    timestamp=current.timestamp,
                    indoor_temperature_c=state_before_temperature,
                    outdoor_temperature_c=weather.outdoor_temperature_c,
                    air_density_kg_m3=self.parameters.climate.air_density_kg_m3,
                    effective_air_volume_m3_m2=self.parameters.climate.effective_air_volume_m3_m2,
                    air_heat_capacity_j_kg_k=self.parameters.climate.air_heat_capacity_j_kg_k,
                    indoor_humidity_ratio=state_before_humidity_ratio,
                    outdoor_humidity_ratio=outdoor_humidity_ratio(weather, self.parameters.climate),
                    indoor_co2_ppm=state_before_co2_ppm,
                    outdoor_co2_ppm=weather.outdoor_co2_ppm,
                    co2_capacity_kg_m2_ppm=self.parameters.climate.co2_air_capacity_kg_m2_ppm,
                    dry_air_mass_kg_m2=self.parameters.climate.air_density_kg_m3 * self.parameters.climate.effective_air_volume_m3_m2,
                    envelope_heat_loss_w_m2=float(balance.get("envelope_heat_loss_w_m2", 0.0)),
                )
            )
            current = GreenhouseState(
                timestamp=current.timestamp + timedelta(seconds=substep),
                air_temperature_c=current.air_temperature_c,
                humidity_ratio=current.humidity_ratio,
                co2_ppm=current.co2_ppm,
                indoor_par_umol_m2_s=current.indoor_par_umol_m2_s,
                co2_canopy_ppm=current.co2_canopy_ppm,
                pipe_temperature_c=heat["pipe_temperature_c"],
                thermal_storage_temperature_c=current.thermal_storage_temperature_c,
                # Persist the actuator's physical position, not the target
                # command.  This keeps returned state semantics consistent
                # with the screen rate limiter and the climate balance.
                energy_screen_position_pct=screens["energy_screen_position_pct"],
                blackout_screen_position_pct=screens["blackout_screen_position_pct"],
                root_zone_water_fraction=current.root_zone_water_fraction,
                canopy_lai=current.canopy_lai,
                crop_biomass_kg_m2=current.crop_biomass_kg_m2,
                structure_temperature_c=current.structure_temperature_c,
                glass_temperature_c=current.glass_temperature_c,
                top_air_temperature_c=current.top_air_temperature_c,
                canopy_temperature_c=current.canopy_temperature_c,
                floor_temperature_c=current.floor_temperature_c,
                thermal_screen_temperature_c=current.thermal_screen_temperature_c,
                diagnostics=current.diagnostics,
                heating_applied_request=heat["applied_request"],
                ventilation_applied_opening_pct=ventilation["opening_pct"],
                led_activation_pct=led["activation_pct"],
                co2_applied_request=co2["applied_request"],
                irrigation_applied_duration_s=irrigation["applied_duration_s"],
            )
            prior_irrigation = float(diagnostics.get("irrigation_water_kg_m2", 0.0))
            # Save water totals before merging the latest substep's fields,
            # which carry the same names as the accumulated diagnostics.
            prior_drainage = float(diagnostics["root_zone_drainage_kg_m2"])
            prior_natural_drainage = float(diagnostics["root_zone_natural_drainage_kg_m2"])
            prior_unmet_demand = float(diagnostics["root_zone_unmet_demand_kg_m2"])
            diagnostics.update(balance)
            diagnostics["heating_energy_j_m2"] = float(diagnostics["heating_energy_j_m2"]) + heat["energy_j_m2"]
            diagnostics["led_electricity_j_m2"] = float(diagnostics["led_electricity_j_m2"]) + led["electricity_j_m2"]
            diagnostics["co2_request_seconds"] = float(diagnostics["co2_request_seconds"]) + co2["physical_output"] * substep
            diagnostics["irrigation_water_kg_m2"] = prior_irrigation + irrigation["water_input_kg_m2"]
            diagnostics["root_zone_drainage_kg_m2"] = prior_drainage + float(balance.get("root_zone_drainage_kg_m2", 0.0))
            diagnostics["root_zone_natural_drainage_kg_m2"] = prior_natural_drainage + float(balance.get("root_zone_natural_drainage_kg_m2", 0.0))
            diagnostics["transpiration_water_kg_m2"] = float(diagnostics["transpiration_water_kg_m2"]) + float(balance.get("transpiration_kg_m2_s", 0.0)) * substep
            diagnostics["root_zone_unmet_demand_kg_m2"] = prior_unmet_demand + float(balance.get("root_zone_unmet_demand_kg_m2", 0.0))
            root_residual = float(balance.get("root_zone_water_balance_residual_kg_m2_s", 0.0)) * substep
            diagnostics["root_zone_balance_residual_kg_m2"] = float(diagnostics["root_zone_balance_residual_kg_m2"]) + root_residual
            diagnostics["root_zone_balance_residual_abs_kg_m2"] = float(diagnostics["root_zone_balance_residual_abs_kg_m2"]) + abs(root_residual)
            diagnostics["substeps"] = float(diagnostics["substeps"]) + 1.0
            remaining -= substep
        return SimulationResult(
            current,
            action,
            clipped.applied,
            diagnostics,
            actuator_outputs,
            tuple(actuator_trace),
            merge_flux_bundles(flux_bundles),
            action_to_physical_command(action, state.timestamp),
            action_to_command_after_constraints(action, state.timestamp, limits=self.parameters.limits),
            actuator_trace_to_realized_states(tuple(actuator_trace), current.timestamp),
            tuple(flux_bundles),
            tuple(substep_durations_s),
        )

    def step_typed_flux(
        self,
        state: GreenhouseState,
        action: Action,
        weather: Disturbance,
        dt: float = 300.0,
    ) -> SimulationResult:
        """Run an experimental central-update replay from typed substep fluxes.

        The command-side actuator boundary is generated by the existing V1
        path, while the environment state is reconstructed only by
        ``advance_state_from_flux_bundle``.  This makes the migration boundary
        executable and auditable without silently promoting uncertain AGC
        geometry or flow semantics.  The ordinary ``step`` method remains the
        compatibility/default path until this replay passes physical holdouts.
        """

        result = self.step(state, action, weather, dt=dt)
        typed_state = state
        for bundle, substep_s in zip(result.substep_flux_bundles, result.substep_durations_s):
            typed_state = advance_state_from_flux_bundle(
                typed_state,
                bundle,
                dt_s=float(substep_s),
                parameters=self.parameters.climate,
                thermal_capacities_j_m2_k=self._typed_thermal_capacities(),
            )
        # Actuator state is owned by the actuator boundary; only the climate,
        # inventory and crop-facing fields come from the typed central update.
        typed_state = replace(
            typed_state,
            pipe_temperature_c=result.next_state.pipe_temperature_c,
            thermal_storage_temperature_c=result.next_state.thermal_storage_temperature_c,
            energy_screen_position_pct=result.next_state.energy_screen_position_pct,
            blackout_screen_position_pct=result.next_state.blackout_screen_position_pct,
            canopy_lai=result.next_state.canopy_lai,
            crop_biomass_kg_m2=result.next_state.crop_biomass_kg_m2,
            heating_applied_request=result.next_state.heating_applied_request,
            ventilation_applied_opening_pct=result.next_state.ventilation_applied_opening_pct,
            led_activation_pct=result.next_state.led_activation_pct,
            co2_applied_request=result.next_state.co2_applied_request,
            irrigation_applied_duration_s=result.next_state.irrigation_applied_duration_s,
            diagnostics={
                **result.diagnostics,
                **typed_state.diagnostics,
                "typed_flux_replay": "experimental",
                "typed_flux_replay_source": "substep_flux_bundles",
            },
        )
        return replace(
            result,
            next_state=typed_state,
            diagnostics={
                **result.diagnostics,
                "typed_flux_replay": "experimental",
                "typed_flux_replay_source": "substep_flux_bundles",
            },
        )

    def step_observed_output(
        self,
        state: GreenhouseState,
        observed_output: ObservedActuatorOutput,
        weather: Disturbance,
        dt: float = 300.0,
    ) -> ObservedOutputResult:
        """Advance climate physics using measured outputs as boundary forcing.

        This path bypasses command-to-actuator dynamics. It is for climate
        replay and diagnosis, not command calibration.
        """

        if not isfinite(dt) or dt <= 0:
            raise ValueError("dt must be finite and positive")
        pipe_temperature = observed_output.heating_pipe_temperature_c
        pipe_gain = self.parameters.observed_pipe_heat_gain_w_m2_k
        pipe_heat = 0.0 if pipe_temperature is None else pipe_gain * max(0.0, pipe_temperature - state.air_temperature_c)
        measured_heating_energy = observed_output.heating_energy_mj
        measured_lighting_electricity = observed_output.lighting_electricity_kwh
        heating_action_effect_model = self.parameters.action_effects.heating_model
        heating_action_effect_status = "legacy_model_selected"
        lighting_electricity_provenance = (
            "agc_published_value_matches_led_derived_750w_per_lamp_8_lamp_96m2_5min_identity"
            if measured_lighting_electricity is not None
            else "not_available"
        )
        if self.parameters.prefer_observed_heating_energy and measured_heating_energy is not None:
            measured_heat_flux = (
                max(0.0, measured_heating_energy)
                * 1_000_000.0
                * max(0.0, self.parameters.observed_heating_energy_efficiency)
                / dt
            )
            heat_input_flux = measured_heat_flux
            heating_input_mode = "metered_energy"
            heating_input_provenance = "agc_official_pipe_air_temperature_derived_interval_proxy"
            heating_action_effect_status = (
                "bypassed_by_observed_heating_energy_proxy"
                if heating_action_effect_model == PIPE_HEAT_TRANSFER_CANDIDATE
                else "not_requested"
            )
        else:
            measured_heat_flux = 0.0
            heat_input_flux = pipe_heat
            heating_input_mode = "pipe_temperature_proxy"
            heating_input_provenance = "pipe_temperature_difference_proxy"
            if self.parameters.action_effects.heating_model == PIPE_HEAT_TRANSFER_CANDIDATE:
                if pipe_temperature is None:
                    heat_input_flux = 0.0
                    heating_action_effect_status = "not_applied_missing_pipe_temperature"
                else:
                    candidate_output = pipe_heat_transfer_output(
                        {"heat_flux_w_m2": pipe_heat},
                        pipe_temperature_c=pipe_temperature,
                        air_temperature_c=state.air_temperature_c,
                        parameters=self.parameters.action_effects.pipe_heat_transfer,
                    )
                    heat_input_flux = candidate_output["heat_flux_w_m2"]
                    heating_action_effect_status = (
                        "applied"
                        if candidate_output["heating_action_effect_model_code"] == 1.0
                        else "fallback_missing_pipe_geometry"
                    )
            else:
                heating_action_effect_status = "legacy_pipe_temperature_difference_proxy"
        opening = max(0.0, min(100.0, ((observed_output.ventilation_opening_lee_pct or 0.0) + (observed_output.ventilation_opening_wind_pct or 0.0)) / 2.0))
        energy_screen = max(0.0, min(100.0, observed_output.energy_screen_position_pct or 0.0))
        blackout_screen = max(0.0, min(100.0, observed_output.blackout_screen_position_pct or 0.0))
        led_activation = observed_output.led_activation_pct or 0.0
        raw_co2_dosage = observed_output.co2_dosage_kg_m2 or 0.0
        co2_state = observed_output.co2_actuation_state
        co2_dosage_gated = (
            raw_co2_dosage
            if not self.parameters.gate_observed_co2_dosage_by_state or co2_state is None or co2_state == 1.0
            else 0.0
        )
        # Candidate/legacy tooling historically varied the effective mapping
        # directly.  Treat a non-default mapping as an explicit override so
        # those scans cannot silently keep using the registry efficiency.
        legacy_mapping_overridden = abs(self.parameters.co2_dosage_to_ppm_m2_kg - 200_000.0) > 1e-9
        if self.parameters.co2_injection_retention_efficiency is None or legacy_mapping_overridden:
            co2_dose_to_ppm = self.parameters.co2_dosage_to_ppm_m2_kg
            co2_conversion_source = "effective_mapping_override" if legacy_mapping_overridden else "legacy_effective_mapping"
        else:
            co2_dose_to_ppm = (
                max(0.0, self.parameters.co2_injection_retention_efficiency)
                / max(1e-12, self.parameters.climate.co2_air_capacity_kg_m2_ppm)
            )
            co2_conversion_source = "physical_capacity_times_retention_efficiency"
        co2_injection_ppm_s = max(0.0, co2_dosage_gated) * co2_dose_to_ppm / dt
        physical_co2_dose_ppm = (
            max(0.0, co2_dosage_gated)
            / max(1e-12, self.parameters.climate.co2_air_capacity_kg_m2_ppm)
        )
        irrigation_duration_s = max(0.0, observed_output.irrigation_duration_s or 0.0)
        irrigation_water_kg_m2 = self.parameters.irrigation.max_flow_kg_m2_s * min(dt, irrigation_duration_s)
        current = state
        remaining = float(dt)
        elapsed_s = 0.0
        co2_profile_integral_s = 0.0
        flux_bundles: list[FluxBundle] = []
        substep_durations_s: list[float] = []
        diagnostics: dict[str, float | str | tuple[str, ...]] = {
            "forcing_mode": "observed_output",
            "outdoor_co2_boundary_ppm": weather.outdoor_co2_ppm,
            "outdoor_co2_boundary_provenance": weather.outdoor_co2_provenance,
            "co2_dosage_kg_m2": co2_dosage_gated,
            "co2_dosage_raw_kg_m2": raw_co2_dosage,
            "co2_dosage_state_gated": co2_state not in (None, 1.0),
            "co2_dose_to_ppm_m2_kg_effective": co2_dose_to_ppm,
            "co2_conversion_source": co2_conversion_source,
            "co2_injection_retention_efficiency": (
                self.parameters.co2_injection_retention_efficiency
                if self.parameters.co2_injection_retention_efficiency is not None
                else co2_dose_to_ppm * self.parameters.climate.co2_air_capacity_kg_m2_ppm
            ),
            "co2_dose_effective_ppm_increment": co2_injection_ppm_s * dt,
            "co2_dose_physical_capacity_ppm_increment": physical_co2_dose_ppm,
            "co2_effective_to_capacity_ratio": (
                (co2_injection_ppm_s * dt) / physical_co2_dose_ppm
                if physical_co2_dose_ppm > 0.0
                else 0.0
            ),
            "irrigation_duration_s": irrigation_duration_s,
            # Accumulate the mass actually delivered across internal substeps;
            # the interval request is retained separately as duration.
            "irrigation_water_kg_m2": 0.0,
            "observed_output_missing_co2_dosage": observed_output.co2_dosage_kg_m2 is None,
            "observed_drainage_volume_l_m2": float(observed_output.drainage_volume_l_m2 or 0.0),
            "observed_heating_energy_area_missing": False,
            "observed_heating_energy_is_per_area": measured_heating_energy is not None,
            "heating_input_mode": heating_input_mode,
            # Keep the legacy mode label for compatibility; expose the source
            # nature separately so reports do not mistake the proxy for an
            # independent heat meter.
            "heating_input_provenance": heating_input_provenance,
            "heating_action_effect_model_requested": heating_action_effect_model,
            "heating_action_effect_model_status": heating_action_effect_status,
            "heating_input_pump_run_state_observed": False,
            "heating_energy_mj": float(measured_heating_energy or 0.0),
            "heating_heat_flux_w_m2": heat_input_flux,
            "lighting_electricity_kwh": float(measured_lighting_electricity or 0.0),
            "lighting_electricity_j": float(measured_lighting_electricity or 0.0) * 3_600_000.0,
            "lighting_electricity_observed": measured_lighting_electricity is not None,
            # Preserve the raw published value, but prevent it being mistaken
            # for an independent meter signal: the six-team audit found an
            # exact LED-derived identity at the published row grain.
            "lighting_electricity_provenance": lighting_electricity_provenance,
            "lighting_electricity_independent_meter_evidence": False,
            "lighting_electricity_area_interval_semantics": (
                "inferred_5min_kWh_m2_from_cross_channel_identity; source_metadata_unit_kWh"
                if measured_lighting_electricity is not None
                else "unknown"
            ),
            "lighting_electricity_model_j_m2": 0.0,
            "root_zone_drainage_kg_m2": 0.0,
            "root_zone_natural_drainage_kg_m2": 0.0,
            "transpiration_water_kg_m2": 0.0,
            "root_zone_unmet_demand_kg_m2": 0.0,
            "root_zone_balance_residual_kg_m2": 0.0,
            "root_zone_balance_residual_abs_kg_m2": 0.0,
            "substeps": 0.0,
        }
        while remaining > 1e-9:
            substep = min(self.parameters.internal_substep_s, remaining)
            substep_durations_s.append(substep)
            profile_factor = self._observed_co2_delivery_factor(elapsed_s, substep, dt)
            co2_profile_integral_s += profile_factor * substep
            ventilation = self.ventilation.observed_output(opening, weather.wind_speed_m_s, current.air_temperature_c, weather.outdoor_temperature_c)
            if self.parameters.action_effects.ventilation_model == NATURAL_VENTILATION_CANDIDATE:
                ventilation = natural_ventilation_output(
                    ventilation,
                    opening_fraction=ventilation["opening_fraction"],
                    wind_speed_m_s=weather.wind_speed_m_s,
                    indoor_temperature_c=current.air_temperature_c,
                    outdoor_temperature_c=weather.outdoor_temperature_c,
                    parameters=self.parameters.action_effects.natural_ventilation,
                )
            if self.parameters.action_effects.ventilation_model == SHARED_AIRFLOW_CANDIDATE:
                shared_flow = shared_airflow_output(
                    lee_opening_pct=float(observed_output.ventilation_opening_lee_pct or 0.0),
                    wind_opening_pct=float(observed_output.ventilation_opening_wind_pct or 0.0),
                    wind_speed_m_s=weather.wind_speed_m_s,
                    indoor_temperature_c=current.air_temperature_c,
                    outdoor_temperature_c=weather.outdoor_temperature_c,
                    parameters=self.parameters.action_effects.natural_ventilation,
                    air_density_kg_m3=self.parameters.climate.air_density_kg_m3,
                )
                if shared_flow is not None:
                    ventilation.update({
                        "shared_ventilation_flow_m3_m2_s": shared_flow.volume_flow_m3_m2_s,
                        "shared_air_mass_flow_kg_m2_s": shared_flow.mass_flow_kg_m2_s,
                        "shared_ventilation_lee_flow_m3_m2_s": shared_flow.lee_component_m3_m2_s,
                        "shared_ventilation_wind_flow_m3_m2_s": shared_flow.wind_component_m3_m2_s,
                        "shared_ventilation_leakage_flow_m3_m2_s": shared_flow.leakage_component_m3_m2_s,
                        "shared_airflow_candidate_status": "configured",
                        "shared_airflow_candidate_status_code": 0.0,
                    })
                else:
                    missing_geometry = not self.parameters.action_effects.natural_ventilation.configured
                    ventilation.update({
                        "shared_airflow_candidate_status": (
                            "fallback_missing_geometry" if missing_geometry else "fallback_missing_parameter"
                        ),
                        "shared_airflow_candidate_status_code": 1.0 if missing_geometry else 2.0,
                    })
            led = self.led.outputs_from_activation(led_activation, substep)
            # Measured positions are already physical outputs.  Do not pass
            # them through the command-side rate limiter on this path.
            energy_fraction = energy_screen / 100.0
            blackout_fraction = blackout_screen / 100.0
            transmission = max(
                0.0,
                1.0
                - self.parameters.screens.energy_screen_transmission_reduction * energy_fraction
                - self.parameters.screens.blackout_screen_transmission_reduction * blackout_fraction,
            )
            solar_heat_gain_fraction = (
                self.parameters.climate.cover_transmission
                if self.parameters.climate.solar_heat_gain_fraction is None
                else self.parameters.climate.solar_heat_gain_fraction
            )
            solar_radiation = solar_heat_gain_fraction * max(0.0, weather.global_radiation_w_m2) * transmission
            solar_par = self.parameters.climate.par_from_global_radiation * max(0.0, weather.global_radiation_w_m2) * transmission
            state_before_temperature = current.air_temperature_c
            state_before_humidity_ratio = current.humidity_ratio
            state_before_co2_ppm = current.co2_ppm
            observed_actuator = {
                "heat_flux_w_m2": heat_input_flux,
                "led_heat_flux_w_m2": led["heat_flux_w_m2"],
                "solar_gain_w_m2": solar_radiation,
                "indoor_par_umol_m2_s": solar_par + led["ppfd_umol_m2_s"],
                **ventilation,
                "co2_injection_kg_m2_s": (
                    max(0.0, co2_dosage_gated)
                    / max(1e-12, dt)
                    * max(0.0, self.parameters.co2_injection_retention_efficiency or 0.0)
                    * profile_factor
                    if self.parameters.co2_injection_retention_efficiency is not None
                    and not legacy_mapping_overridden
                    else co2_injection_ppm_s
                    * self.parameters.climate.co2_air_capacity_kg_m2_ppm
                    * profile_factor
                ),
                "irrigation_water_kg_m2": irrigation_water_kg_m2 * (substep / dt),
                "energy_screen_position_pct": energy_screen,
                "blackout_screen_position_pct": blackout_screen,
            }
            current, balance = update_climate_state(
                current,
                weather,
                observed_actuator,
                substep,
                self.parameters.climate,
                structure_parameters=self.parameters.structure,
            )
            coupling_actuator = {
                **observed_actuator,
                "transpiration_kg_m2_s": float(balance.get("transpiration_kg_m2_s", 0.0)),
                "condensation_kg_m2_s": float(balance.get("condensation_kg_m2_s", 0.0)),
                "latent_heat_loss_w_m2": float(balance.get("latent_heat_loss_w_m2", 0.0)),
                "condensation_heat_release_w_m2": float(balance.get("condensation_heat_release_w_m2", 0.0)),
                "co2_photosynthesis_kg_m2_s": float(balance.get("co2_photosynthesis_ppm_s", 0.0)) * self.parameters.climate.co2_air_capacity_kg_m2_ppm,
                "co2_injection_kg_m2_s": float(balance.get("co2_injection_ppm_s", 0.0)) * self.parameters.climate.co2_air_capacity_kg_m2_ppm,
                "heat_emission_w_m2": float(balance.get("heat_emission_w_m2", 0.0)),
                "unresolved_heat_flux_w_m2": float(balance.get("unresolved_heat_flux_w_m2", 0.0)),
                "structure_air_heat_flux_w_m2": float(balance.get("structure_air_heat_flux_w_m2", 0.0)),
                "structure_outdoor_loss_w_m2": float(balance.get("structure_outdoor_loss_w_m2", 0.0)),
                "structure_model": str(balance.get("structure_model", "disabled")),
                "structure_input_w_m2": float(balance.get("structure_input_w_m2", 0.0)),
                "air_direct_input_w_m2": float(balance.get("air_direct_input_w_m2", 0.0)),
                "structure_input_glass_w_m2": float(balance.get("structure_input_glass_w_m2", 0.0)),
                "structure_input_top_air_w_m2": float(balance.get("structure_input_top_air_w_m2", 0.0)),
                "structure_input_canopy_w_m2": float(balance.get("structure_input_canopy_w_m2", 0.0)),
                "structure_input_floor_w_m2": float(balance.get("structure_input_floor_w_m2", 0.0)),
                "structure_input_screen_w_m2": float(balance.get("structure_input_screen_w_m2", 0.0)),
                "structure_flux_structure_to_air_w_m2": float(balance.get("structure_flux_structure_to_air_w_m2", 0.0)),
                "structure_flux_structure_to_outdoor_w_m2": float(balance.get("structure_flux_structure_to_outdoor_w_m2", 0.0)),
                "structure_flux_top_air_to_air_w_m2": float(balance.get("structure_flux_top_air_to_air_w_m2", 0.0)),
                "structure_flux_glass_to_air_w_m2": float(balance.get("structure_flux_glass_to_air_w_m2", 0.0)),
                "structure_flux_canopy_to_air_w_m2": float(balance.get("structure_flux_canopy_to_air_w_m2", 0.0)),
                "structure_flux_floor_to_air_w_m2": float(balance.get("structure_flux_floor_to_air_w_m2", 0.0)),
                "structure_flux_screen_to_air_w_m2": float(balance.get("structure_flux_screen_to_air_w_m2", 0.0)),
                "structure_flux_glass_to_outdoor_w_m2": float(balance.get("structure_flux_glass_to_outdoor_w_m2", 0.0)),
                "structure_flux_floor_to_outdoor_w_m2": float(balance.get("structure_flux_floor_to_outdoor_w_m2", 0.0)),
                "root_transpiration_kg_m2_s": float(balance.get("transpiration_kg_m2_s", 0.0)),
                "root_zone_drainage_kg_m2_s": float(balance.get("root_zone_drainage_kg_m2", 0.0)) / substep,
                "root_zone_natural_drainage_kg_m2_s": float(balance.get("root_zone_natural_drainage_kg_m2", 0.0)) / substep,
                "irrigation_water_kg_m2_s": irrigation_water_kg_m2 / dt,
            }
            flux_bundles.append(
                build_coupled_flux_bundle(
                    coupling_actuator,
                    timestamp=current.timestamp,
                    indoor_temperature_c=state_before_temperature,
                    outdoor_temperature_c=weather.outdoor_temperature_c,
                    air_density_kg_m3=self.parameters.climate.air_density_kg_m3,
                    effective_air_volume_m3_m2=self.parameters.climate.effective_air_volume_m3_m2,
                    air_heat_capacity_j_kg_k=self.parameters.climate.air_heat_capacity_j_kg_k,
                    indoor_humidity_ratio=state_before_humidity_ratio,
                    outdoor_humidity_ratio=outdoor_humidity_ratio(weather, self.parameters.climate),
                    indoor_co2_ppm=state_before_co2_ppm,
                    outdoor_co2_ppm=weather.outdoor_co2_ppm,
                        co2_capacity_kg_m2_ppm=self.parameters.climate.co2_air_capacity_kg_m2_ppm,
                        dry_air_mass_kg_m2=self.parameters.climate.air_density_kg_m3 * self.parameters.climate.effective_air_volume_m3_m2,
                        envelope_heat_loss_w_m2=float(balance.get("envelope_heat_loss_w_m2", 0.0)),
                    )
            )
            current = GreenhouseState(
                timestamp=current.timestamp + timedelta(seconds=substep),
                air_temperature_c=current.air_temperature_c,
                humidity_ratio=current.humidity_ratio,
                co2_ppm=current.co2_ppm,
                indoor_par_umol_m2_s=current.indoor_par_umol_m2_s,
                co2_canopy_ppm=current.co2_canopy_ppm,
                pipe_temperature_c=current.pipe_temperature_c if pipe_temperature is None else pipe_temperature,
                thermal_storage_temperature_c=current.thermal_storage_temperature_c,
                energy_screen_position_pct=energy_screen,
                blackout_screen_position_pct=blackout_screen,
                root_zone_water_fraction=current.root_zone_water_fraction,
                canopy_lai=current.canopy_lai,
                crop_biomass_kg_m2=current.crop_biomass_kg_m2,
                structure_temperature_c=current.structure_temperature_c,
                glass_temperature_c=current.glass_temperature_c,
                top_air_temperature_c=current.top_air_temperature_c,
                canopy_temperature_c=current.canopy_temperature_c,
                floor_temperature_c=current.floor_temperature_c,
                thermal_screen_temperature_c=current.thermal_screen_temperature_c,
                diagnostics=current.diagnostics,
                # Carry known measured physical outputs into a later
                # command-driven step. CO2 dosage is intentionally not
                # converted into a normalized request because that mapping
                # is not observable from AGC.
                ventilation_applied_opening_pct=opening,
                led_activation_pct=max(0.0, min(100.0, led_activation)),
                irrigation_applied_duration_s=irrigation_duration_s,
            )
            elapsed_s += substep
            prior_drainage = float(diagnostics.get("root_zone_drainage_kg_m2", 0.0))
            prior_irrigation = float(diagnostics.get("irrigation_water_kg_m2", 0.0))
            prior_natural_drainage = float(diagnostics.get("root_zone_natural_drainage_kg_m2", 0.0))
            prior_transpiration = float(diagnostics.get("transpiration_water_kg_m2", 0.0))
            prior_unmet_demand = float(diagnostics.get("root_zone_unmet_demand_kg_m2", 0.0))
            diagnostics.update(balance)
            diagnostics["lighting_electricity_model_j_m2"] = float(diagnostics["lighting_electricity_model_j_m2"]) + led["electricity_j_m2"]
            diagnostics["root_zone_drainage_kg_m2"] = prior_drainage + float(balance.get("root_zone_drainage_kg_m2", 0.0))
            diagnostics["root_zone_natural_drainage_kg_m2"] = prior_natural_drainage + float(balance.get("root_zone_natural_drainage_kg_m2", 0.0))
            diagnostics["transpiration_water_kg_m2"] = prior_transpiration + float(balance.get("transpiration_kg_m2_s", 0.0)) * substep
            diagnostics["root_zone_unmet_demand_kg_m2"] = prior_unmet_demand + float(balance.get("root_zone_unmet_demand_kg_m2", 0.0))
            root_residual = float(balance.get("root_zone_water_balance_residual_kg_m2_s", 0.0)) * substep
            diagnostics["root_zone_balance_residual_kg_m2"] = float(diagnostics["root_zone_balance_residual_kg_m2"]) + root_residual
            diagnostics["root_zone_balance_residual_abs_kg_m2"] = float(diagnostics["root_zone_balance_residual_abs_kg_m2"]) + abs(root_residual)
            diagnostics["irrigation_water_kg_m2"] = prior_irrigation + irrigation_water_kg_m2 * (substep / dt)
            diagnostics["substeps"] = float(diagnostics["substeps"]) + 1.0
            remaining -= substep
        diagnostics["co2_delivery_profile_integral_s"] = co2_profile_integral_s
        return ObservedOutputResult(
            current,
            observed_output,
            diagnostics,
            merge_flux_bundles(flux_bundles),
            observed_output_to_realized_states(observed_output),
            tuple(flux_bundles),
            tuple(substep_durations_s),
        )

    def step_observed_output_typed_flux(
        self,
        state: GreenhouseState,
        observed_output: ObservedActuatorOutput,
        weather: Disturbance,
        dt: float = 300.0,
    ) -> ObservedOutputResult:
        """Replay observed outputs with the experimental typed central update.

        Observed actuator values remain boundary forcing; only the climate and
        inventory state is replaced by sequential consumption of the recorded
        typed substep bundles.  This is a diagnostic parallel arm and does not
        alter the default observed-output replay.
        """

        result = self.step_observed_output(state, observed_output, weather, dt=dt)
        typed_state = state
        for bundle, substep_s in zip(result.substep_flux_bundles, result.substep_durations_s):
            typed_state = advance_state_from_flux_bundle(
                typed_state,
                bundle,
                dt_s=float(substep_s),
                parameters=self.parameters.climate,
                thermal_capacities_j_m2_k=self._typed_thermal_capacities(),
            )
        typed_state = replace(
            typed_state,
            pipe_temperature_c=result.next_state.pipe_temperature_c,
            thermal_storage_temperature_c=result.next_state.thermal_storage_temperature_c,
            energy_screen_position_pct=result.next_state.energy_screen_position_pct,
            blackout_screen_position_pct=result.next_state.blackout_screen_position_pct,
            canopy_lai=result.next_state.canopy_lai,
            crop_biomass_kg_m2=result.next_state.crop_biomass_kg_m2,
            ventilation_applied_opening_pct=result.next_state.ventilation_applied_opening_pct,
            led_activation_pct=result.next_state.led_activation_pct,
            irrigation_applied_duration_s=result.next_state.irrigation_applied_duration_s,
            diagnostics={
                **result.diagnostics,
                **typed_state.diagnostics,
                "typed_flux_replay": "experimental",
                "typed_flux_replay_source": "observed_substep_flux_bundles",
            },
        )
        return replace(
            result,
            next_state=typed_state,
            diagnostics={
                **result.diagnostics,
                "typed_flux_replay": "experimental",
                "typed_flux_replay_source": "observed_substep_flux_bundles",
            },
        )

    def _observed_co2_delivery_factor(self, elapsed_s: float, substep_s: float, dt_s: float) -> float:
        """Return a normalized within-step CO2 delivery profile factor.

        Each profile integrates to one over the external interval, so the
        total retained dose is unchanged.  The alternatives are diagnostic
        timing assumptions for an interval-valued AGC dosage, not extra gas.
        """

        profile = self.parameters.observed_co2_delivery_profile
        if profile == "uniform":
            return 1.0
        if profile not in {"front_loaded", "back_loaded", "centered"}:
            raise ValueError(f"unknown observed_co2_delivery_profile: {profile}")
        start = elapsed_s / dt_s
        end = (elapsed_s + substep_s) / dt_s
        if profile == "front_loaded":
            overlap = max(0.0, min(end, 0.5) - start)
            return overlap / max(1e-12, end - start) * 2.0
        if profile == "back_loaded":
            overlap = max(0.0, end - max(start, 0.5))
            return overlap / max(1e-12, end - start) * 2.0
        overlap = max(0.0, min(end, 0.75) - max(start, 0.25))
        return overlap / max(1e-12, end - start) * 2.0
