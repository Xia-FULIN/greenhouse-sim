"""Minimal, transparent canopy and biomass dynamics for V1 closure."""

from __future__ import annotations

from dataclasses import dataclass
from math import exp


@dataclass(frozen=True)
class CropGrowthParameters:
    maximum_biomass_growth_kg_m2_s: float = 2.0e-8
    reference_ppfd_umol_m2_s: float = 500.0
    co2_half_saturation_ppm: float = 300.0
    specific_leaf_area_m2_kg: float = 18.0
    max_lai: float = 8.0
    maintenance_fraction_per_day: float = 0.003


def canopy_absorbed_ppfd_umol_m2_s(
    incident_ppfd_umol_m2_s: float,
    lai: float | None,
    extinction_coefficient: float = 0.7,
) -> float:
    """Return canopy-intercepted PPFD using a bounded Beer--Lambert term."""

    incident = max(0.0, incident_ppfd_umol_m2_s)
    canopy_lai = max(0.0, lai or 0.0)
    coefficient = max(0.0, extinction_coefficient)
    return incident * (1.0 - exp(-coefficient * canopy_lai))


def update_crop_state(
    biomass_kg_m2: float | None,
    lai: float | None,
    ppfd_umol_m2_s: float,
    co2_ppm: float,
    dt_s: float,
    parameters: CropGrowthParameters,
) -> tuple[float | None, float | None, dict[str, float]]:
    """Advance a minimal biomass/LAI state.

    The model is a closure for climate feedback, not a validated yield model.
    Growth is bounded and reported explicitly for later calibration.
    """

    if biomass_kg_m2 is None and lai is None:
        return None, None, {"growth_rate_kg_m2_s": 0.0, "maintenance_rate_kg_m2_s": 0.0}
    biomass = max(0.0, biomass_kg_m2 or 0.0)
    canopy = max(0.0, lai if lai is not None else biomass * parameters.specific_leaf_area_m2_kg)
    light_factor = max(0.0, min(1.0, ppfd_umol_m2_s / parameters.reference_ppfd_umol_m2_s))
    co2_factor = max(0.0, co2_ppm) / (max(1.0, co2_ppm) + parameters.co2_half_saturation_ppm)
    growth_rate = parameters.maximum_biomass_growth_kg_m2_s * light_factor * co2_factor
    maintenance_rate = biomass * parameters.maintenance_fraction_per_day / 86_400.0
    next_biomass = max(0.0, biomass + (growth_rate - maintenance_rate) * dt_s)
    next_lai = min(parameters.max_lai, max(0.0, next_biomass * parameters.specific_leaf_area_m2_kg))
    return next_biomass, next_lai, {
        "growth_rate_kg_m2_s": growth_rate,
        "maintenance_rate_kg_m2_s": maintenance_rate,
    }
