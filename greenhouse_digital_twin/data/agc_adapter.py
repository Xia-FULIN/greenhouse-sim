"""Read-only adapter for the AGC Challenge CSV exports."""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, Iterator, Mapping

from ..climate.psychrometrics import humidity_ratio_from_rh, relative_humidity_from_ratio, vpd_pa
from .schema import Disturbance, GreenhouseState, Observation, ObservedActuatorOutput


@dataclass(frozen=True)
class AGCTeam:
    slug: str
    compartment: str
    display_name: str


AGC_TEAMS: Mapping[str, AGCTeam] = {
    "tomatonuts": AGCTeam("tomatonuts", "3.01", "Tomatonuts"),
    "mugrow": AGCTeam("mugrow", "3.02", "MuGrow"),
    "agrifusion": AGCTeam("agrifusion", "3.03", "Agrifusion"),
    "reference": AGCTeam("reference", "3.06", "Reference"),
    "ideas": AGCTeam("ideas", "3.07", "IDEAS"),
    "trigger": AGCTeam("trigger", "3.08", "Trigger"),
}


def parse_timestamp(value: str) -> datetime:
    """Parse AGC ISO timestamps and normalize them to UTC."""

    parsed = datetime.fromisoformat(value.strip())
    if parsed.tzinfo is None:
        raise ValueError(f"timestamp has no timezone: {value!r}")
    return parsed.astimezone(timezone.utc)


def _float_or_none(value: str) -> float | None:
    value = value.strip()
    return None if value == "" else float(value)


def _checked_csv_rows(reader: csv.DictReader, path: Path) -> Iterator[tuple[int, dict[str, str]]]:
    """Do not silently accept overwritten columns or ragged AGC rows."""

    names = reader.fieldnames or []
    if any(not name.strip() for name in names) or len(names) != len(set(names)):
        raise ValueError(f"blank or duplicate CSV column in {path}")
    for row in reader:
        # DictReader uses None as the key for surplus cells and the value for
        # omitted trailing cells; a deliberately blank cell is still "".
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f"wrong number of CSV cells at {path} row {reader.line_num}")
        yield reader.line_num, row


def _csv_timestamp(row: dict[str, str], path: Path, row_number: int) -> datetime:
    try:
        return parse_timestamp(row["time"])
    except ValueError as error:
        raise ValueError(f"invalid timestamp at {path} row {row_number}: {row['time']!r}") from error


def load_team_csv(path: Path, team_slug: str | None = None) -> Iterator[Observation]:
    """Yield observations without changing the source file or column names."""

    path = Path(path)
    slug = team_slug or path.stem
    if slug not in AGC_TEAMS:
        raise ValueError(f"unknown AGC team slug: {slug}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "time" not in reader.fieldnames:
            raise ValueError(f"missing time column in {path}")
        for row_number, row in _checked_csv_rows(reader, path):
            timestamp = _csv_timestamp(row, path, row_number)
            values: Dict[str, float | None] = {}
            for key, value in row.items():
                if key == "time":
                    continue
                try:
                    values[key] = _float_or_none(value)
                except ValueError as error:
                    raise ValueError(f"non-numeric value at {path} row {row_number} column {key!r}: {value!r}") from error
            yield Observation(timestamp, slug, values, str(path), row_number)


def load_team_measurements_xlsx(path: Path, team_slug: str) -> Iterator[Observation]:
    """Yield raw measurement observations from one sheet of the AGC workbook.

    The workbook is read in values-only, read-only mode.  Column names are
    preserved exactly as published by AGC; this adapter performs no unit
    conversion and does not promote measured actuator outputs to commands.
    """

    from openpyxl import load_workbook

    path = Path(path)
    if team_slug not in AGC_TEAMS:
        raise ValueError(f"unknown AGC team slug: {team_slug}")
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        if team_slug not in workbook.sheetnames:
            raise ValueError(f"missing AGC team sheet {team_slug!r} in {path}")
        rows = workbook[team_slug].iter_rows(values_only=True)
        try:
            header = tuple(next(rows))
        except StopIteration as error:
            raise ValueError(f"empty AGC team sheet {team_slug!r} in {path}") from error
        if not header or header[0] != "time":
            raise ValueError(f"missing time column in {path} sheet {team_slug}")
        for row_number, row in enumerate(rows, start=2):
            timestamp_value = row[0] if row else None
            if timestamp_value is None:
                raise ValueError(f"missing timestamp at {path} sheet {team_slug} row {row_number}")
            timestamp = parse_timestamp(str(timestamp_value))
            values: Dict[str, float | None] = {}
            for column, value in zip(header[1:], row[1:]):
                if column is None:
                    continue
                if value is None or value == "":
                    values[str(column)] = None
                else:
                    try:
                        values[str(column)] = float(value)
                    except (TypeError, ValueError) as error:
                        raise ValueError(
                            f"non-numeric value at {path} sheet {team_slug} row {row_number} column {column!r}: {value!r}"
                        ) from error
            yield Observation(timestamp, team_slug, values, str(path), row_number)
    finally:
        workbook.close()


def load_weather_csv(path: Path) -> Iterator[Disturbance]:
    """Yield canonical outdoor disturbances from AGC weather.csv."""

    path = Path(path)
    required = {
        "time",
        "weather/air_temperature.outside",
        "weather/relative_humidity.outside",
        "weather/radiation_global",
        "weather/wind_speed",
    }
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or ())
        missing = required - fields
        if missing:
            raise ValueError(f"missing weather columns in {path}: {sorted(missing)}")
        for row_number, row in _checked_csv_rows(reader, path):
            def number(column: str, *, optional: bool = False) -> float | None:
                value = row.get(column, "")
                try:
                    parsed = _float_or_none(value)
                except ValueError:
                    parsed = None
                if parsed is not None and math.isfinite(parsed):
                    return parsed
                if optional and not value.strip():
                    return None
                raise ValueError(f"invalid weather value at {path} row {row_number} column {column!r}: {value!r}")

            yield Disturbance(
                timestamp=_csv_timestamp(row, path, row_number),
                outdoor_temperature_c=number("weather/air_temperature.outside"),
                outdoor_relative_humidity_pct=number("weather/relative_humidity.outside"),
                global_radiation_w_m2=number("weather/radiation_global"),
                wind_speed_m_s=number("weather/wind_speed"),
                wind_direction_deg=number("weather/wind_direction.registration", optional=True),
                rain_state=number("weather/rain_state", optional=True),
                heat_emission_w_m2=number("weather/heat_emission", optional=True),
                outdoor_co2_ppm=420.0,
                outdoor_co2_provenance=(
                    "fixed_420ppm_scenario; outdoor_CO2_channel_absent_from_AGC_weather"
                ),
            )


def observation_to_state(observation: Observation) -> GreenhouseState:
    """Map a sufficiently complete AGC observation to canonical state."""

    values = observation.values
    quality_error = state_quality_error(observation)
    if quality_error is not None:
        raise ValueError(quality_error)
    temperature = float(values["compartment/air_temperature"])
    relative_humidity = float(values["compartment/relative_humidity"])
    co2 = float(values["compartment/co2_concentration"])
    par = float(values["compartment/par"])
    humidity_ratio = humidity_ratio_from_rh(temperature, relative_humidity)
    pipe_temperature = values.get("compartment/heating_lower_circuit/pipe_temperature")
    pipe_temperature_available = (
        pipe_temperature is not None and math.isfinite(float(pipe_temperature))
    )
    # ``compartment/mass.plant`` is a total plant-mass measurement in the
    # source metadata, not kg m-2.  Its unit also differs across teams (for
    # example, Trigger reports grams).  Without a documented compartment area
    # and a unit-normalized mapping, it must not enter the canonical crop
    # biomass state or be used as a canopy proxy.
    return GreenhouseState(
        timestamp=observation.timestamp,
        air_temperature_c=temperature,
        humidity_ratio=humidity_ratio,
        co2_ppm=co2,
        indoor_par_umol_m2_s=par,
        # Preserve the V1 numeric fallback for exact compatibility, but make
        # missingness explicit so V2 never promotes this placeholder to a
        # measured pipe state. A measured 0 C remains distinguishable.
        pipe_temperature_c=float(pipe_temperature) if pipe_temperature_available else 0.0,
        energy_screen_position_pct=float(values.get("compartment/screen_energy/screen_position") or 0.0),
        blackout_screen_position_pct=float(values.get("compartment/screen_blackout/screen_position") or 0.0),
        crop_biomass_kg_m2=None,
        diagnostics={
            "relative_humidity_pct": relative_humidity,
            "vpd_pa": vpd_pa(temperature, humidity_ratio),
            "pipe_temperature_observed": float(pipe_temperature_available),
            "pipe_temperature_missing_legacy_fallback": float(not pipe_temperature_available),
            "pipe_temperature_nonfinite_source": float(
                pipe_temperature is not None and not math.isfinite(float(pipe_temperature))
            ),
        },
    )


def state_quality_error(observation: Observation) -> str | None:
    """Return a reproducible canonical-state quality error, or ``None``."""

    values = observation.values
    required = {
        "compartment/air_temperature",
        "compartment/relative_humidity",
        "compartment/co2_concentration",
        "compartment/par",
    }
    missing = sorted(key for key in required if values.get(key) is None)
    if missing:
        return f"observation row {observation.row_number} missing state fields: {missing}"
    numeric = {
        "compartment/air_temperature": (float(values["compartment/air_temperature"]), 0.0, 50.0),
        "compartment/relative_humidity": (float(values["compartment/relative_humidity"]), 0.0, 100.0),
        "compartment/co2_concentration": (float(values["compartment/co2_concentration"]), 0.0, 5_000.0),
        "compartment/par": (float(values["compartment/par"]), 0.0, 5_000.0),
    }
    invalid = [
        key
        for key, (value, lower, upper) in numeric.items()
        if not math.isfinite(value) or not lower <= value <= upper
    ]
    if invalid:
        return f"observation row {observation.row_number} outside canonical state bounds: {invalid}"
    return None


def state_transition_quality_error(current: Observation, following: Observation, dt_s: float = 300.0) -> str | None:
    """Reject physically implausible canonical temperature jumps."""

    if dt_s <= 0:
        raise ValueError("dt_s must be positive")
    if state_quality_error(current) is not None or state_quality_error(following) is not None:
        return "transition includes a row outside canonical state bounds"
    current_temperature = float(current.values["compartment/air_temperature"])
    following_temperature = float(following.values["compartment/air_temperature"])
    max_temperature_change = 5.0 * dt_s / 300.0
    if abs(following_temperature - current_temperature) > max_temperature_change:
        return (
            f"temperature transition exceeds quality limit: {current_temperature} -> "
            f"{following_temperature} over {dt_s} seconds"
        )
    return None


def observation_to_actuator_output(
    observation: Observation,
    *,
    available_time: datetime | None = None,
) -> ObservedActuatorOutput:
    """Map measured actuator results without promoting them to commands."""

    values = observation.values
    return ObservedActuatorOutput(
        timestamp=observation.timestamp,
        available_time=available_time,
        heating_pipe_temperature_c=values.get("compartment/heating_lower_circuit/pipe_temperature"),
        ventilation_opening_lee_pct=values.get("compartment/window_position_lee_side"),
        ventilation_opening_wind_pct=values.get("compartment/window_position_wind_side"),
        energy_screen_position_pct=values.get("compartment/screen_energy/screen_position"),
        blackout_screen_position_pct=values.get("compartment/screen_blackout/screen_position"),
        led_activation_pct=values.get("compartment/lamps_activation_percentage"),
        co2_actuation_state=values.get("compartment/co2_actuation_state"),
        irrigation_duration_s=(None if values.get("compartment/water_supply/water_flow_duration") is None else values["compartment/water_supply/water_flow_duration"] * 60.0),
        drainage_volume_l_m2=values.get("compartment/water_drain/water_volume"),
        co2_dosage_minutes_cumulative=values.get("compartment/co2_dosage_minutes_cumulative"),
        co2_dosage_kg_m2=values.get("energy/co2_dosage"),
        heating_energy_mj=values.get("energy/energy_use.heating"),
        lighting_electricity_kwh=values.get("energy/electricity_use.lighting"),
    )
