"""Explicit inventory conversions used by the V2-A compatibility layer.

The functions are pure adapters. They do not change the V1 state or runtime
defaults, and every conversion requires the relevant control-volume factor.
"""

from __future__ import annotations


def co2_ppm_to_mass_kg_m2(co2_ppm: float, air_capacity_kg_m2_ppm: float) -> float:
    """Convert indoor CO2 concentration to a floor-area inventory."""
    if co2_ppm < 0.0 or air_capacity_kg_m2_ppm < 0.0:
        raise ValueError("CO2 concentration and capacity must be non-negative")
    return co2_ppm * air_capacity_kg_m2_ppm


def co2_mass_kg_m2_to_ppm(co2_mass_kg_m2: float, air_capacity_kg_m2_ppm: float) -> float:
    """Convert a floor-area CO2 inventory back to concentration."""
    if co2_mass_kg_m2 < 0.0 or air_capacity_kg_m2_ppm <= 0.0:
        raise ValueError("CO2 mass must be non-negative and capacity must be positive")
    return co2_mass_kg_m2 / air_capacity_kg_m2_ppm


def humidity_ratio_to_water_kg_m2(humidity_ratio: float, dry_air_mass_kg_m2: float) -> float:
    """Convert kg water/kg dry air to kg water per floor area."""
    if humidity_ratio < 0.0 or dry_air_mass_kg_m2 < 0.0:
        raise ValueError("humidity ratio and dry-air mass must be non-negative")
    return humidity_ratio * dry_air_mass_kg_m2


def water_kg_m2_to_humidity_ratio(water_kg_m2: float, dry_air_mass_kg_m2: float) -> float:
    """Convert a floor-area water inventory to humidity ratio."""
    if water_kg_m2 < 0.0 or dry_air_mass_kg_m2 <= 0.0:
        raise ValueError("water inventory must be non-negative and dry-air mass positive")
    return water_kg_m2 / dry_air_mass_kg_m2


def root_water_fraction_to_mass_kg_m2(
    water_fraction: float,
    *,
    bulk_density_kg_m3: float,
    effective_depth_m: float,
) -> float:
    """Convert a volumetric root-zone water fraction to floor-area mass.

    Bulk density and depth are explicit because AGC does not establish them as
    measured universal values. Callers must record their provenance separately.
    """
    if not 0.0 <= water_fraction <= 1.0:
        raise ValueError("root-zone water fraction must be in [0, 1]")
    if bulk_density_kg_m3 < 0.0 or effective_depth_m < 0.0:
        raise ValueError("bulk density and depth must be non-negative")
    return water_fraction * bulk_density_kg_m3 * effective_depth_m


def root_water_mass_kg_m2_to_fraction(
    water_kg_m2: float,
    *,
    bulk_density_kg_m3: float,
    effective_depth_m: float,
) -> float:
    """Convert floor-area water mass to root-zone fraction."""
    capacity = bulk_density_kg_m3 * effective_depth_m
    if water_kg_m2 < 0.0 or capacity <= 0.0:
        raise ValueError("water mass must be non-negative and root-zone capacity positive")
    return water_kg_m2 / capacity
