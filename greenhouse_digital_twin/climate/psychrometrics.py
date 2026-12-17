"""Small, dependency-free psychrometric functions used by V1."""

from __future__ import annotations

import math


STANDARD_ATMOSPHERIC_PRESSURE_PA = 101_325.0
WATER_VAPOR_GAS_CONSTANT_J_KG_K = 461.5


def saturation_vapor_pressure_pa(temperature_c: float) -> float:
    """Tetens saturation vapor pressure approximation over water."""

    return 610.78 * math.exp((17.2694 * temperature_c) / (temperature_c + 237.29))


def humidity_ratio_from_rh(
    temperature_c: float,
    relative_humidity_pct: float,
    pressure_pa: float = STANDARD_ATMOSPHERIC_PRESSURE_PA,
) -> float:
    """Convert temperature/RH to kg water per kg dry air."""

    rh = max(0.0, min(100.0, relative_humidity_pct)) / 100.0
    vapor_pressure = rh * saturation_vapor_pressure_pa(temperature_c)
    return 0.62198 * vapor_pressure / max(1.0, pressure_pa - vapor_pressure)


def relative_humidity_from_ratio(
    temperature_c: float,
    humidity_ratio: float,
    pressure_pa: float = STANDARD_ATMOSPHERIC_PRESSURE_PA,
) -> float:
    """Convert humidity ratio to RH percentage, bounded to physical range."""

    ratio = max(0.0, humidity_ratio)
    vapor_pressure = pressure_pa * ratio / (0.62198 + ratio)
    rh = 100.0 * vapor_pressure / saturation_vapor_pressure_pa(temperature_c)
    return max(0.0, min(100.0, rh))


def vpd_pa(
    temperature_c: float,
    humidity_ratio: float,
    pressure_pa: float = STANDARD_ATMOSPHERIC_PRESSURE_PA,
) -> float:
    """Vapor pressure deficit in Pa."""

    ratio = max(0.0, humidity_ratio)
    actual_vapor_pressure = pressure_pa * ratio / (0.62198 + ratio)
    return max(0.0, saturation_vapor_pressure_pa(temperature_c) - actual_vapor_pressure)


def absolute_humidity_g_m3(
    temperature_c: float,
    humidity_ratio: float,
    pressure_pa: float = STANDARD_ATMOSPHERIC_PRESSURE_PA,
) -> float:
    """Return water-vapor density in g m-3."""

    vapor_pressure = pressure_pa * max(0.0, humidity_ratio) / (0.62198 + max(0.0, humidity_ratio))
    return 1000.0 * vapor_pressure / (WATER_VAPOR_GAS_CONSTANT_J_KG_K * (temperature_c + 273.15))


def humidity_deficit_g_m3(
    temperature_c: float,
    humidity_ratio: float,
    pressure_pa: float = STANDARD_ATMOSPHERIC_PRESSURE_PA,
) -> float:
    """Return saturation minus actual vapor density in g m-3."""

    saturation_ratio = humidity_ratio_from_rh(temperature_c, 100.0, pressure_pa)
    return max(0.0, absolute_humidity_g_m3(temperature_c, saturation_ratio, pressure_pa) - absolute_humidity_g_m3(temperature_c, humidity_ratio, pressure_pa))
