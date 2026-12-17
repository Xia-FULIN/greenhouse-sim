"""Lean single-zone greenhouse climate core (Temperature + Humidity + Light)
and physical prior uncertainty envelope.

This module intentionally trims unobserved high-order subsystems (top-air,
multi-node glass/screen/floor temperatures, fogging, dynamic root-zone water
inventories, and dynamic LAI growth) while fixing two diagnosed V1 structural
issues without mutating the frozen V1 defaults:

1. Overly large placeholder effective thermal capacity (12 MJ m-2 K-1 ->
   bounded single-zone effective thermal capacity ~0.45 MJ m-2 K-1).
2. Decoupled sensible-heat vs. moisture ventilation scales (replaced with one
   shared physical air mass flow via ``SHARED_AIRFLOW_CANDIDATE`` plus paired
   low-order latent-heat transpiration).
3. Clean optical PAR separation (calibrated solar PAR transmission + screen
   optical factors + registered blocked-fold LED->PAR slope without double
   counting LED heat).

All configurations remain explicitly marked ``experimental`` / ``hold``.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
import math
from typing import Mapping

from ..calibration.runtime_parameters import simulator_parameters_from_registry
from ..climate.action_effect_models import (
    ActionEffectModelParameters,
    NaturalVentilationParameters,
    SHARED_AIRFLOW_CANDIDATE,
)
from ..climate.structure_models import STRUCTURE_DISABLED, StructureModelParameters
from .simulator import SimulatorParameters


# Registered blocked-fold LED->PAR slope from EffectiveLedParObservationParameters
# (kept as a pure constant here so core/ never depends upward on validation/).
_VERIFIED_LED_PPFD_SLOPE = 193.68745258673368


@dataclass(frozen=True)
class LeanClimateParameters:
    """Physically bounded single-zone parameters for Temperature, Humidity, and Light."""

    thermal_capacity_j_m2_k: float = 450_000.0
    effective_air_volume_m3_m2: float = 5.5
    vent_area_scale: float = 0.010
    base_leeward_vent_ratio: float = 0.08
    base_windward_vent_ratio: float = 0.12
    vent_height_m: float = 0.70
    leakage_velocity_factor: float = 2.0e-5
    envelope_heat_loss_w_m2_k: float = 6.0
    solar_heat_gain_fraction: float = 0.20
    crop_transpiration_coeff_kg_m2_s_pa: float = 3.0e-9
    par_from_global_radiation: float = 0.65
    energy_screen_transmission_reduction: float = 0.15
    blackout_screen_transmission_reduction: float = 0.98
    led_max_ppfd_umol_m2_s: float = _VERIFIED_LED_PPFD_SLOPE
    internal_substep_s: float = 30.0
    model_status: str = "experimental"
    promotion_status: str = "hold"

    def __post_init__(self) -> None:
        numeric_fields = (
            ("thermal_capacity_j_m2_k", self.thermal_capacity_j_m2_k, 1.0e4, 5.0e6),
            ("effective_air_volume_m3_m2", self.effective_air_volume_m3_m2, 1.5, 12.0),
            ("vent_area_scale", self.vent_area_scale, 1.0e-4, 1.0),
            ("base_leeward_vent_ratio", self.base_leeward_vent_ratio, 0.0, 1.0),
            ("base_windward_vent_ratio", self.base_windward_vent_ratio, 0.0, 1.0),
            ("vent_height_m", self.vent_height_m, 0.1, 5.0),
            ("leakage_velocity_factor", self.leakage_velocity_factor, 0.0, 1.0e-2),
            ("envelope_heat_loss_w_m2_k", self.envelope_heat_loss_w_m2_k, 0.5, 25.0),
            ("solar_heat_gain_fraction", self.solar_heat_gain_fraction, 0.0, 1.0),
            ("crop_transpiration_coeff_kg_m2_s_pa", self.crop_transpiration_coeff_kg_m2_s_pa, 0.0, 1.0e-6),
            ("par_from_global_radiation", self.par_from_global_radiation, 0.0, 3.0),
            ("energy_screen_transmission_reduction", self.energy_screen_transmission_reduction, 0.0, 1.0),
            ("blackout_screen_transmission_reduction", self.blackout_screen_transmission_reduction, 0.0, 1.0),
            ("led_max_ppfd_umol_m2_s", self.led_max_ppfd_umol_m2_s, 0.0, 1000.0),
            ("internal_substep_s", self.internal_substep_s, 1.0, 300.0),
        )
        for name, value, low, high in numeric_fields:
            if not math.isfinite(value) or not (low <= value <= high):
                raise ValueError(f"{name}={value!r} outside bounded physical range [{low}, {high}]")
        if self.base_leeward_vent_ratio + self.base_windward_vent_ratio <= 0.0:
            raise ValueError("total base vent opening ratio must be positive")
        if self.model_status != "experimental" or self.promotion_status != "hold":
            raise ValueError("LeanClimateParameters must remain experimental/hold until external validation")

    def to_dict(self) -> dict[str, float | str]:
        return {
            "thermal_capacity_j_m2_k": self.thermal_capacity_j_m2_k,
            "effective_air_volume_m3_m2": self.effective_air_volume_m3_m2,
            "vent_area_scale": self.vent_area_scale,
            "base_leeward_vent_ratio": self.base_leeward_vent_ratio,
            "base_windward_vent_ratio": self.base_windward_vent_ratio,
            "vent_height_m": self.vent_height_m,
            "leakage_velocity_factor": self.leakage_velocity_factor,
            "envelope_heat_loss_w_m2_k": self.envelope_heat_loss_w_m2_k,
            "solar_heat_gain_fraction": self.solar_heat_gain_fraction,
            "crop_transpiration_coeff_kg_m2_s_pa": self.crop_transpiration_coeff_kg_m2_s_pa,
            "par_from_global_radiation": self.par_from_global_radiation,
            "energy_screen_transmission_reduction": self.energy_screen_transmission_reduction,
            "blackout_screen_transmission_reduction": self.blackout_screen_transmission_reduction,
            "led_max_ppfd_umol_m2_s": self.led_max_ppfd_umol_m2_s,
            "internal_substep_s": self.internal_substep_s,
            "model_status": self.model_status,
            "promotion_status": self.promotion_status,
        }


def build_lean_simulator_parameters(
    lean: LeanClimateParameters | None = None,
    *,
    base: SimulatorParameters | None = None,
) -> SimulatorParameters:
    """Build a lean single-zone ``SimulatorParameters`` without altering V1 defaults.

    Disabled subsystems:
    - Multi-node structure/top-air/glass/screen/floor thermal nodes
    - Legacy second thermal storage node
    - Dynamic biomass/LAI growth (fixed canopy prior only)
    - Fogging and independent humidity/thermal/CO2 ventilation gains
    """

    cfg = lean or LeanClimateParameters()
    root = base or simulator_parameters_from_registry()
    natural_ventilation = NaturalVentilationParameters(
        floor_area_m2=1.0,
        leeward_roof_vent_area_m2=cfg.base_leeward_vent_ratio * cfg.vent_area_scale,
        windward_roof_vent_area_m2=cfg.base_windward_vent_ratio * cfg.vent_area_scale,
        vent_height_m=cfg.vent_height_m,
        effective_air_volume_m3_m2=cfg.effective_air_volume_m3_m2,
        leakage_velocity_factor=cfg.leakage_velocity_factor,
    )
    lean_crop = replace(
        root.climate.crop,
        maximum_biomass_growth_kg_m2_s=0.0,
        maintenance_fraction_per_day=0.0,
    )
    lean_climate = replace(
        root.climate,
        thermal_capacity_j_m2_k=cfg.thermal_capacity_j_m2_k,
        thermal_storage_capacity_j_m2_k=0.0,
        air_structure_coupling_w_m2_k=0.0,
        effective_air_volume_m3_m2=cfg.effective_air_volume_m3_m2,
        envelope_heat_loss_w_m2_k=cfg.envelope_heat_loss_w_m2_k,
        solar_heat_gain_fraction=cfg.solar_heat_gain_fraction,
        par_from_global_radiation=cfg.par_from_global_radiation,
        crop_transpiration_coeff_kg_m2_s_pa=cfg.crop_transpiration_coeff_kg_m2_s_pa,
        # Force single shared physical air mass flow across heat, vapor, and CO2.
        humidity_ventilation_gain_s_inv=None,
        thermal_ventilation_gain_w_m2_k=None,
        co2_ventilation_gain_s_inv=None,
        crop=lean_crop,
    )
    lean_screens = replace(
        root.screens,
        energy_screen_transmission_reduction=cfg.energy_screen_transmission_reduction,
        blackout_screen_transmission_reduction=cfg.blackout_screen_transmission_reduction,
    )
    lean_led = replace(
        root.led,
        max_ppfd_umol_m2_s=cfg.led_max_ppfd_umol_m2_s,
    )
    return replace(
        root,
        climate=lean_climate,
        screens=lean_screens,
        led=lean_led,
        internal_substep_s=cfg.internal_substep_s,
        action_effects=ActionEffectModelParameters(
            ventilation_model=SHARED_AIRFLOW_CANDIDATE,
            natural_ventilation=natural_ventilation,
        ),
        structure=StructureModelParameters(mode=STRUCTURE_DISABLED),
    )


@dataclass(frozen=True)
class LeanPhysicalPriorEnvelope:
    """Explicit bounded prior intervals for unidentifiable greenhouse parameters.

    Used for simulation strategy studies under parameter and delay uncertainty
    (not claimed to be statistically identified posterior confidence intervals).
    """

    nominal: LeanClimateParameters = LeanClimateParameters()
    thermal_capacity_bounds_j_m2_k: tuple[float, float] = (250_000.0, 900_000.0)
    vent_area_scale_bounds: tuple[float, float] = (0.005, 0.025)
    envelope_heat_loss_bounds_w_m2_k: tuple[float, float] = (4.0, 8.0)
    solar_heat_gain_bounds: tuple[float, float] = (0.14, 0.30)
    transpiration_coeff_bounds_kg_m2_s_pa: tuple[float, float] = (1.5e-9, 8.0e-9)
    control_delay_steps_options: tuple[int, ...] = (0, 1, 2)

    def __post_init__(self) -> None:
        for name, bounds in (
            ("thermal_capacity_bounds_j_m2_k", self.thermal_capacity_bounds_j_m2_k),
            ("vent_area_scale_bounds", self.vent_area_scale_bounds),
            ("envelope_heat_loss_bounds_w_m2_k", self.envelope_heat_loss_bounds_w_m2_k),
            ("solar_heat_gain_bounds", self.solar_heat_gain_bounds),
            ("transpiration_coeff_bounds_kg_m2_s_pa", self.transpiration_coeff_bounds_kg_m2_s_pa),
        ):
            if len(bounds) != 2 or bounds[0] > bounds[1] or not all(math.isfinite(x) for x in bounds):
                raise ValueError(f"invalid prior bounds for {name}: {bounds!r}")
        if not self.control_delay_steps_options or any(step < 0 for step in self.control_delay_steps_options):
            raise ValueError("control_delay_steps_options must contain non-negative integers")

    def to_dict(self) -> Mapping[str, object]:
        return {
            "nominal": self.nominal.to_dict(),
            "thermal_capacity_bounds_j_m2_k": list(self.thermal_capacity_bounds_j_m2_k),
            "vent_area_scale_bounds": list(self.vent_area_scale_bounds),
            "envelope_heat_loss_bounds_w_m2_k": list(self.envelope_heat_loss_bounds_w_m2_k),
            "solar_heat_gain_bounds": list(self.solar_heat_gain_bounds),
            "transpiration_coeff_bounds_kg_m2_s_pa": list(self.transpiration_coeff_bounds_kg_m2_s_pa),
            "control_delay_steps_options": list(self.control_delay_steps_options),
        }


@dataclass(frozen=True)
class EnvelopeScenario:
    """One concrete physical + delay realization drawn from the prior envelope."""

    scenario_id: str
    description: str
    parameters: LeanClimateParameters
    control_delay_steps: int = 0

    def simulator_parameters(self) -> SimulatorParameters:
        return build_lean_simulator_parameters(self.parameters)

    def to_dict(self) -> dict[str, object]:
        return {
            "scenario_id": self.scenario_id,
            "description": self.description,
            "control_delay_steps": self.control_delay_steps,
            "parameters": self.parameters.to_dict(),
        }


def generate_prior_envelope_scenarios(
    envelope: LeanPhysicalPriorEnvelope | None = None,
) -> tuple[EnvelopeScenario, ...]:
    """Generate a deterministic ensemble covering nominal and worst-case corners."""

    env = envelope or LeanPhysicalPriorEnvelope()
    nom = env.nominal
    c_lo, c_hi = env.thermal_capacity_bounds_j_m2_k
    v_lo, v_hi = env.vent_area_scale_bounds
    u_lo, u_hi = env.envelope_heat_loss_bounds_w_m2_k
    s_lo, s_hi = env.solar_heat_gain_bounds
    t_lo, t_hi = env.transpiration_coeff_bounds_kg_m2_s_pa
    mid_delay = env.control_delay_steps_options[min(1, len(env.control_delay_steps_options) - 1)]
    max_delay = max(env.control_delay_steps_options)

    fast_hot = replace(
        nom,
        thermal_capacity_j_m2_k=c_lo,
        vent_area_scale=v_lo,
        envelope_heat_loss_w_m2_k=u_lo,
        solar_heat_gain_fraction=s_hi,
        crop_transpiration_coeff_kg_m2_s_pa=t_lo,
    )
    cold_loss = replace(
        nom,
        thermal_capacity_j_m2_k=c_lo,
        vent_area_scale=v_hi,
        envelope_heat_loss_w_m2_k=u_hi,
        solar_heat_gain_fraction=s_lo,
        crop_transpiration_coeff_kg_m2_s_pa=t_lo,
    )
    humid_tight = replace(
        nom,
        vent_area_scale=v_lo,
        crop_transpiration_coeff_kg_m2_s_pa=t_hi,
    )
    dry_open = replace(
        nom,
        vent_area_scale=v_hi,
        crop_transpiration_coeff_kg_m2_s_pa=t_lo,
    )
    slow_inertia = replace(
        nom,
        thermal_capacity_j_m2_k=c_hi,
    )

    return (
        EnvelopeScenario("nominal", "Nominal lean single-zone prior, zero delay", nom, 0),
        EnvelopeScenario("fast_hot_low_vent", "Low capacity + high solar + tight vents (overheating corner)", fast_hot, 0),
        EnvelopeScenario("cold_high_loss", "Low capacity + high heat loss + high vents (cold-drop corner)", cold_loss, 0),
        EnvelopeScenario("humid_tight_high_transp", "Tight vents + high transpiration (high-humidity corner)", humid_tight, 0),
        EnvelopeScenario("dry_open_low_transp", "High vents + low transpiration (fast-drying corner)", dry_open, 0),
        EnvelopeScenario("slow_thermal_inertia", "High thermal capacity (sluggish response corner)", slow_inertia, 0),
        EnvelopeScenario("delayed_mid_nominal", f"Nominal physics with {mid_delay * 5} min control delay", nom, mid_delay),
        EnvelopeScenario("delayed_max_fast_hot", f"Fast-hot overheating corner with {max_delay * 5} min delay", fast_hot, max_delay),
        EnvelopeScenario("delayed_max_cold_loss", f"Cold-loss corner with {max_delay * 5} min delay", cold_loss, max_delay),
    )
