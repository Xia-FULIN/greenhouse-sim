"""Literature-derived action-effect candidates for the glasshouse model.

The candidates in this module are deliberately downstream of the existing
actuator contracts.  They do not own state and they never update a
``GreenhouseState``.  They are disabled by default because the AGC geometry
authority does not yet identify all required equipment dimensions.

The equations are adapted from the pinned Greenhouses Modelica Library and
GreenLight references.  The implementation is intentionally small and
dependency-free so it can be tested against hand-computed cases in the
existing Python runtime.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
import math
from typing import Mapping


LEGACY = "legacy"
NATURAL_VENTILATION_CANDIDATE = "natural_ventilation_candidate"
SHARED_AIRFLOW_CANDIDATE = "shared_airflow_candidate"
PIPE_HEAT_TRANSFER_CANDIDATE = "pipe_heat_transfer_candidate"


@dataclass(frozen=True)
class NaturalVentilationParameters:
    """Geometry and coefficients for a roof/side natural-vent model.

    Areas are total greenhouse areas in m2; ``floor_area_m2`` converts the
    result to the repository's floor-area basis.  ``None`` means that the
    local evidence is not available and the caller must retain the legacy
    model.
    """

    floor_area_m2: float | None = None
    roof_vent_area_m2: float | None = None
    side_vent_area_m2: float | None = None
    leeward_roof_vent_area_m2: float | None = None
    windward_roof_vent_area_m2: float | None = None
    vent_height_m: float | None = None
    effective_air_volume_m3_m2: float | None = None
    discharge_coefficient: float = 0.75
    wind_pressure_coefficient: float = 0.09
    leakage_coefficient_m_s: float = 1.5e-4
    leakage_velocity_factor: float | None = None
    insect_screen_factor: float = 1.0
    gravity_m_s2: float = 9.81

    def __post_init__(self) -> None:
        optional_values = (
            self.floor_area_m2, self.roof_vent_area_m2, self.side_vent_area_m2,
            self.leeward_roof_vent_area_m2, self.windward_roof_vent_area_m2,
            self.vent_height_m, self.effective_air_volume_m3_m2,
        )
        if any(value is not None and not math.isfinite(value) for value in optional_values):
            raise ValueError("natural-ventilation geometry values must be finite or None")
        for name in (
            "floor_area_m2", "roof_vent_area_m2", "side_vent_area_m2",
            "leeward_roof_vent_area_m2", "windward_roof_vent_area_m2",
            "vent_height_m", "effective_air_volume_m3_m2",
        ):
            value = getattr(self, name)
            if value is not None and value < 0.0:
                raise ValueError(f"{name} must be non-negative")
        coefficients = (
            self.discharge_coefficient,
            self.wind_pressure_coefficient,
            self.leakage_coefficient_m_s,
            self.insect_screen_factor,
            self.gravity_m_s2,
        )
        if any(not math.isfinite(value) for value in coefficients):
            raise ValueError("natural-ventilation coefficients must be finite")
        if self.discharge_coefficient < 0.0 or self.wind_pressure_coefficient < 0.0 or self.leakage_coefficient_m_s < 0.0:
            raise ValueError("natural-ventilation resistance/flow coefficients must be non-negative")
        if not 0.0 <= self.insect_screen_factor <= 1.0:
            raise ValueError("insect_screen_factor must be in [0, 1]")
        if self.gravity_m_s2 <= 0.0:
            raise ValueError("gravity_m_s2 must be positive")
        if self.leakage_velocity_factor is not None and (
            not math.isfinite(self.leakage_velocity_factor) or self.leakage_velocity_factor < 0.0
        ):
            raise ValueError("leakage_velocity_factor must be finite and non-negative")

    @property
    def configured(self) -> bool:
        required = (self.floor_area_m2, self.vent_height_m, self.effective_air_volume_m3_m2)
        has_opening_area = any(
            value is not None and value > 0.0
            for value in (
                self.roof_vent_area_m2,
                self.side_vent_area_m2,
                self.leeward_roof_vent_area_m2,
                self.windward_roof_vent_area_m2,
            )
        )
        return all(value is not None and value > 0.0 for value in required) and has_opening_area


@dataclass(frozen=True)
class PipeHeatTransferParameters:
    """Pipe-to-air free-convection parameters.

    ``pipe_length_m_per_m2`` is pipe length normalized by floor area.  This
    avoids silently interpreting a total pipe length as a per-area quantity.
    """

    pipe_length_m_per_m2: float | None = None
    pipe_diameter_m: float | None = None
    transfer_efficiency: float = 1.0
    convection_coefficient: float = 1.99

    @property
    def configured(self) -> bool:
        return (
            self.pipe_length_m_per_m2 is not None
            and self.pipe_length_m_per_m2 > 0.0
            and self.pipe_diameter_m is not None
            and self.pipe_diameter_m > 0.0
        )


@dataclass(frozen=True)
class ActionEffectModelParameters:
    """Explicit model-selection boundary; all defaults preserve V1."""

    ventilation_model: str = LEGACY
    heating_model: str = LEGACY
    screen_model: str = LEGACY
    natural_ventilation: NaturalVentilationParameters = NaturalVentilationParameters()
    pipe_heat_transfer: PipeHeatTransferParameters = PipeHeatTransferParameters()


@dataclass(frozen=True)
class VentilationFlowResult:
    volume_flow_m3_m2_s: float
    mass_flow_kg_m2_s: float
    lee_component_m3_m2_s: float
    wind_component_m3_m2_s: float
    leakage_component_m3_m2_s: float
    diagnostics: Mapping[str, float | str]


def shared_airflow_output(
    *,
    lee_opening_pct: float,
    wind_opening_pct: float,
    wind_speed_m_s: float,
    indoor_temperature_c: float,
    outdoor_temperature_c: float,
    parameters: NaturalVentilationParameters,
    air_density_kg_m3: float = 1.2,
) -> VentilationFlowResult | None:
    """Compute one candidate airflow shared by heat, water and CO2 balances."""

    if not parameters.configured:
        return None
    # ``leakage_coefficient_m_s`` is a legacy compatibility field with a
    # different declared unit. The shared-flow equation requires the
    # dimensionless factor used by the pinned references; never substitute
    # the legacy field into this product.
    if parameters.leakage_velocity_factor is None:
        return None
    floor_area = max(1e-12, float(parameters.floor_area_m2))
    if (
        parameters.leeward_roof_vent_area_m2 is not None
        and parameters.windward_roof_vent_area_m2 is not None
    ):
        lee_ratio = max(0.0, float(parameters.leeward_roof_vent_area_m2)) / floor_area
        wind_ratio = max(0.0, float(parameters.windward_roof_vent_area_m2)) / floor_area
    else:
        # Generic legacy candidate mapping retained for V1 comparison only.
        lee_ratio = max(0.0, float(parameters.side_vent_area_m2 or 0.0)) / floor_area
        wind_ratio = max(0.0, float(parameters.roof_vent_area_m2 or 0.0)) / floor_area
    mean_temperature_k = max(1.0, (indoor_temperature_c + outdoor_temperature_c) / 2.0 + 273.15)
    wind = max(0.0, wind_speed_m_s)
    buoyancy = max(0.0, parameters.gravity_m_s2 * float(parameters.vent_height_m) * abs(indoor_temperature_c - outdoor_temperature_c) / (2.0 * mean_temperature_k))
    wind_pressure = max(0.0, parameters.wind_pressure_coefficient * wind * wind)
    lee = max(0.0, min(1.0, lee_opening_pct / 100.0))
    wind_opening = max(0.0, min(1.0, wind_opening_pct / 100.0))
    screen = max(0.0, min(1.0, parameters.insect_screen_factor))
    discharge = max(0.0, parameters.discharge_coefficient) * screen / 2.0
    lee_flow = discharge * lee_ratio * lee * math.sqrt(wind_pressure + buoyancy)
    wind_flow = discharge * wind_ratio * wind_opening * math.sqrt(wind_pressure + buoyancy)
    leakage = max(wind, 0.25) * parameters.leakage_velocity_factor
    volume = max(0.0, lee_flow + wind_flow + leakage)
    return VentilationFlowResult(
        volume,
        air_density_kg_m3 * volume,
        lee_flow,
        wind_flow,
        leakage,
        {
            "candidate_status": "configured",
            "shared_mass_flow": "heat_water_co2",
            "flow_formula": "wind_pressure_plus_thermal_buoyancy",
        },
    )


def natural_ventilation_output(
    legacy_output: Mapping[str, float],
    *,
    opening_fraction: float,
    wind_speed_m_s: float,
    indoor_temperature_c: float,
    outdoor_temperature_c: float,
    parameters: NaturalVentilationParameters,
) -> dict[str, float]:
    """Return candidate natural-ventilation output or an explicit fallback.

    The driving term follows the Boulard--Baille/Vanthoor form used by both
    pinned references: wind pressure and thermal buoyancy are combined under
    a square root, with a separate leakage term.  The result is converted
    from m3 m-2 s-1 to ACH using the supplied effective air volume.
    """

    output = dict(legacy_output)
    if not parameters.configured:
        output["action_effect_model_code"] = 0.0
        output["action_effect_model_fallback"] = 1.0
        output["action_effect_model_fallback_reason_code"] = 1.0
        return output
    if parameters.leakage_velocity_factor is None:
        # Retain the legacy model output when the candidate lacks its
        # dimensionless leakage parameter. The old m/s field is not
        # dimensionally interchangeable with this parameter.
        output["action_effect_model_code"] = 0.0
        output["action_effect_model_fallback"] = 1.0
        output["action_effect_model_fallback_reason_code"] = 2.0
        return output

    opening = max(0.0, min(1.0, opening_fraction))
    floor_area = max(1e-12, float(parameters.floor_area_m2))
    roof_ratio = max(0.0, float(parameters.roof_vent_area_m2)) / floor_area
    side_ratio = max(0.0, float(parameters.side_vent_area_m2)) / floor_area
    wind = max(0.0, float(wind_speed_m_s))
    mean_temperature_k = max(
        1.0,
        ((float(indoor_temperature_c) + 273.15) + (float(outdoor_temperature_c) + 273.15)) / 2.0,
    )
    buoyancy_and_wind = (
        parameters.gravity_m_s2
        * float(parameters.vent_height_m)
        * (float(indoor_temperature_c) - float(outdoor_temperature_c))
        / (2.0 * mean_temperature_k)
        + parameters.wind_pressure_coefficient * wind * wind
    )
    driving_velocity = math.sqrt(abs(buoyancy_and_wind))
    opening_flow = (
        opening
        * max(0.0, min(1.0, parameters.insect_screen_factor))
        * max(0.0, parameters.discharge_coefficient)
        / 2.0
        * (roof_ratio + side_ratio)
        * driving_velocity
    )
    leakage_flow = max(wind, 0.25) * parameters.leakage_velocity_factor
    flow_m3_m2_s = max(0.0, opening_flow + leakage_flow)
    air_volume = max(1e-12, float(parameters.effective_air_volume_m3_m2))
    ach = flow_m3_m2_s / air_volume * 3600.0
    output.update(
        {
            "air_changes_per_hour": ach,
            "ventilation_fraction_per_s": ach / 3600.0,
            "natural_ventilation_flow_m3_m2_s": flow_m3_m2_s,
            "natural_ventilation_opening_flow_m3_m2_s": opening_flow,
            "natural_ventilation_leakage_flow_m3_m2_s": leakage_flow,
            "action_effect_model_code": 1.0,
            "action_effect_model_fallback": 0.0,
            "action_effect_model_fallback_reason_code": 0.0,
        }
    )
    return output


def pipe_heat_transfer_output(
    legacy_output: Mapping[str, float],
    *,
    pipe_temperature_c: float,
    air_temperature_c: float,
    parameters: PipeHeatTransferParameters,
) -> dict[str, float]:
    """Replace direct command heat by pipe-to-air free-convection heat.

    The pinned GreenLight/Greenhouses equations use a conductance proportional
    to ``|T_pipe-T_air|**0.32`` and then multiply by the signed temperature
    difference.  A heating actuator cannot provide cooling, so the candidate
    retains only the non-negative heating direction.
    """

    output = dict(legacy_output)
    if not parameters.configured:
        output["heating_action_effect_model_code"] = 0.0
        output["heating_action_effect_model_fallback"] = 1.0
        return output

    delta_t = float(pipe_temperature_c) - float(air_temperature_c)
    conductance = (
        max(0.0, parameters.convection_coefficient)
        * math.pi
        * float(parameters.pipe_diameter_m)
        * float(parameters.pipe_length_m_per_m2)
        * abs(delta_t) ** 0.32
    )
    heat_flux = max(0.0, conductance * delta_t) * max(0.0, min(1.0, parameters.transfer_efficiency))
    output.update(
        {
            "heat_flux_w_m2": heat_flux,
            "heating_action_effect_model_code": 1.0,
            "heating_action_effect_model_fallback": 0.0,
        }
    )
    return output


def screen_optical_components(
    energy_position_pct: float,
    blackout_position_pct: float,
    *,
    energy_transmission_reduction: float,
    blackout_transmission_reduction: float,
) -> dict[str, float]:
    """Expose the existing screen optical balance as auditable components.

    This is intentionally behavior-preserving.  Air-through-screen exchange,
    screen temperature, and condensation remain deferred until a top-air or
    screen-temperature observation boundary is available.
    """

    energy = max(0.0, min(1.0, energy_position_pct / 100.0))
    blackout = max(0.0, min(1.0, blackout_position_pct / 100.0))
    energy_reduction = max(0.0, energy_transmission_reduction) * energy
    blackout_reduction = max(0.0, blackout_transmission_reduction) * blackout
    return {
        "energy_screen_optical_reduction_fraction": energy_reduction,
        "blackout_screen_optical_reduction_fraction": blackout_reduction,
        "screen_optical_transmission_fraction": max(0.0, 1.0 - energy_reduction - blackout_reduction),
    }


def with_model_selection(
    parameters: ActionEffectModelParameters,
    *,
    ventilation_model: str | None = None,
    heating_model: str | None = None,
) -> ActionEffectModelParameters:
    """Small immutable helper for experiment configuration."""

    return replace(
        parameters,
        ventilation_model=ventilation_model or parameters.ventilation_model,
        heating_model=heating_model or parameters.heating_model,
    )
