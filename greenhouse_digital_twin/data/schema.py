"""Canonical V1 data contracts.

All numeric fields use SI-like engineering units documented in the dataclasses.
The contracts deliberately distinguish observations, disturbances, setpoints,
and physical actuator commands; these are not interchangeable.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Mapping, Optional


@dataclass(frozen=True)
class GreenhouseState:
    """Internal simulator state at one instant.

    Temperature is in degC, humidity_ratio in kg water/kg dry air, CO2 in ppm,
    and all masses/flows are explicit model quantities rather than raw sensor
    aliases.  Optional crop/root-zone fields are retained for V1 closure.
    """

    timestamp: datetime
    air_temperature_c: float
    humidity_ratio: float
    co2_ppm: float
    indoor_par_umol_m2_s: float
    pipe_temperature_c: float = 0.0
    energy_screen_position_pct: float = 0.0
    blackout_screen_position_pct: float = 0.0
    root_zone_water_fraction: Optional[float] = None
    canopy_lai: Optional[float] = None
    crop_biomass_kg_m2: Optional[float] = None
    diagnostics: Mapping[str, float] = field(default_factory=dict)
    thermal_storage_temperature_c: Optional[float] = None
    # Actuator physical states are carried with the domain state so a step is
    # reproducible from its explicit inputs rather than from simulator-object
    # history.  None preserves compatibility with legacy callers; the
    # simulator then uses the actuator's documented initial state.
    heating_applied_request: Optional[float] = None
    ventilation_applied_opening_pct: Optional[float] = None
    led_activation_pct: Optional[float] = None
    co2_applied_request: Optional[float] = None
    irrigation_applied_duration_s: Optional[float] = None
    # Optional canopy-zone CO2 concentration for the diagnostic two-node
    # mixing model. None retains the single well-mixed air-node model.
    co2_canopy_ppm: Optional[float] = None
    # Optional P1 thermal structure states. None preserves V1 behavior.
    structure_temperature_c: Optional[float] = None
    glass_temperature_c: Optional[float] = None
    top_air_temperature_c: Optional[float] = None
    canopy_temperature_c: Optional[float] = None
    floor_temperature_c: Optional[float] = None
    thermal_screen_temperature_c: Optional[float] = None


@dataclass(frozen=True)
class Action:
    """Physical actuator command, before actuator constraints are applied.

    Percentages are in [0, 100] before clipping. Heating is a normalized
    request [0, 1] in V1; future adapters may expose engineering units while
    preserving this physical-command boundary.
    """

    heating_request: float = 0.0
    ventilation_opening_pct: float = 0.0
    energy_screen_position_pct: float = 0.0
    blackout_screen_position_pct: float = 0.0
    led_activation_pct: float = 0.0
    co2_injection_request: float = 0.0
    irrigation_duration_s: float = 0.0


@dataclass(frozen=True)
class Disturbance:
    """External forcing for one simulation step."""

    timestamp: datetime
    outdoor_temperature_c: float
    outdoor_relative_humidity_pct: float
    global_radiation_w_m2: float
    wind_speed_m_s: float
    wind_direction_deg: Optional[float] = None
    rain_state: Optional[float] = None
    outdoor_co2_ppm: float = 420.0
    # Signed net outdoor long-wave heat flux from the AGC pyrgeometer.
    # Negative values denote net heat emission to the sky.
    heat_emission_w_m2: Optional[float] = None
    # Outdoor CO2 is absent from the AGC weather feed; callers must not infer
    # that a numeric default is an observed boundary.
    outdoor_co2_provenance: str = "unspecified_scenario_or_software_default"


@dataclass(frozen=True)
class Observation:
    """Raw/derived observation values, preserving their source labels."""

    timestamp: datetime
    team: str
    values: Mapping[str, Optional[float]]
    source_file: str
    row_number: int


@dataclass(frozen=True)
class ObservedActuatorOutput:
    """Measured device result; not assumed to be the original command."""

    timestamp: datetime
    heating_pipe_temperature_c: Optional[float] = None
    ventilation_opening_lee_pct: Optional[float] = None
    ventilation_opening_wind_pct: Optional[float] = None
    energy_screen_position_pct: Optional[float] = None
    blackout_screen_position_pct: Optional[float] = None
    led_activation_pct: Optional[float] = None
    co2_actuation_state: Optional[float] = None
    irrigation_duration_s: Optional[float] = None
    drainage_volume_l_m2: Optional[float] = None
    co2_dosage_minutes_cumulative: Optional[float] = None
    co2_dosage_kg_m2: Optional[float] = None
    heating_energy_mj: Optional[float] = None
    lighting_electricity_kwh: Optional[float] = None
    # None means publication/controller availability is unknown, not zero delay.
    # Kept last to preserve positional-constructor compatibility.
    available_time: datetime | None = None

    def __post_init__(self) -> None:
        if self.available_time is None:
            return
        if self.available_time.tzinfo is None or self.available_time.utcoffset() is None:
            raise ValueError("observed actuator available_time must be timezone-aware when known")
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("observed actuator timestamp must be timezone-aware when available_time is known")
        if self.available_time < self.timestamp:
            raise ValueError("observed actuator available_time cannot precede its physical timestamp")


@dataclass(frozen=True)
class ClippedAction:
    """Result of applying physical actuator limits."""

    requested: Action
    applied: Action
    reasons: tuple[str, ...] = ()
