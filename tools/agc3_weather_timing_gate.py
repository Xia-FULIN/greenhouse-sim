"""Read-only, fail-closed calendar acceptance gate for the AGC3 weather workbook.

The approved summer interpretation is for conditional historical replay only.
No file is rewritten, no forecast issue-time is inferred and no model parameter
is touched. In original mode this tool merely fingerprints and audits the raw
weather workbook. A new export, even with similar values, has to be reviewed.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
import hashlib
from io import BytesIO
import json
import math
from pathlib import Path
from types import MappingProxyType
from typing import Mapping
from zipfile import BadZipFile

import openpyxl

SUMMER = "agc3_exp2"
WINTER = "agc3_exp1"
RELEASE = "10.4121/21960932.v1"
SUMMER_V1_SHA256 = "7ee41e0f492ad7c5bc1d478e6015db44864a40dd25c37c4c4f0c8dca188b7451"
WINTER_V1_SHA256 = "e1af3c0572c90a57edd8021e53afb377193b6ba3bfa0a5fbed08a74ca15a48f8"
ORIGINAL = "as-exported"
ALIGNED = "wur-v1-summer-plus-one-day"
SLOTS_DAY = 288
EPOCH = datetime(1899, 12, 30)
HEADER = ("Date", "Tout", "Rhout", "Iglob", "Windsp", "RadSum", "Winddir",
          "Rain", "PARout", "Pyrgeo", "AbsHumOut")
OUTSIDE = ("t_out", "rh_out", "rad", "par_out", "wind", "rain", "heat_em")
SUPPORT = (
    ("WUR 4TU release (v1)", "https://data.4tu.nl/articles/_/21960932/1"),
    ("4TU public version listing", "https://api.figshare.com/v2/articles/21960932/versions"),
    ("Koidra team rich export (pinned)",
     "https://github.com/CEAOD/Data/blob/181aed2a0969d0d6e7a5574efe07ae676f87e998/GH_Lettuce/Koidra.AGC2022.2/Koala/climate_data.csv"),
    ("Team weather-only export (pinned)",
     "https://github.com/CEAOD/Data/blob/181aed2a0969d0d6e7a5574efe07ae676f87e998/GH_Lettuce/Koidra.AGC2022.2/weather.csv"),
    ("Independent Rotterdam station 344 (KNMI)", "https://www.knmi.nl/nederland-nu/klimatologie/uurgegevens"),
)
EVIDENCE = (
    "12,874 unique paired five-minute slots. Team embedded weather at t matches WUR t-24h "
    "within 0.01 at 12,871 slots for temperature, RH, global radiation and PAR, "
    "and at all 12,874 for wind and rain. 4,182 of 4,185 strong-sun slots likewise agree. "
    "On 456 matched Rotterdam station hours, WUR t-24h agreed better under UTC+0, +1 and "
    "+2 timestamp assumptions. These are data acceptance checks, not fitted climate errors."
)


class WeatherTimingError(ValueError):
    """Source provenance or the requested alignment is not accepted."""


def _clock(value: datetime | str | int) -> tuple[int, bool]:
    if type(value) is int:
        return value, False
    if isinstance(value, str):
        if " " not in value and "T" not in value:
            raise WeatherTimingError("Expected an ISO date-time, not a date-only value")
        try:
            value = datetime.fromisoformat(value.strip())
        except ValueError as exc:
            raise WeatherTimingError("Weather times must be ISO local-naive date-times") from exc
    if not isinstance(value, datetime) or value.tzinfo is not None:
        raise WeatherTimingError("Expected an Excel local-naive time or integer grid slot")
    elapsed = (value - EPOCH).total_seconds()
    nearest = round(elapsed / 300)
    offset = abs(elapsed - nearest * 300)
    if offset > 2:
        raise WeatherTimingError("Weather timestamp is more than 2 seconds off the 5-minute grid")
    return nearest, offset > 0


def wall(slot: int) -> str:
    return (EPOCH + timedelta(minutes=slot * 5)).isoformat(sep=" ", timespec="minutes")


def _number(value):
    try:
        x = float(value)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


@dataclass(frozen=True)
class _Record:
    raw_time: str
    values: tuple[float, ...]
    imputed_fields: tuple[str, ...]
    clamped_fields: tuple[str, ...]


@dataclass(frozen=True)
class WeatherAt:
    """One normalized, source-provenanced outdoor driver packet."""
    target_slot: int
    source_slot: int
    source_workbook_time: str
    values: tuple[float, ...]
    imputed_fields: tuple[str, ...]
    clamped_fields: tuple[str, ...]

    def fields(self) -> dict[str, float]:
        """Return only the seven outdoor inputs, never indoor observations."""
        return dict(zip(OUTSIDE, self.values))


@dataclass(frozen=True)
class WeatherSeries:
    campaign: str
    release_doi: str | None
    workbook_sha256: str
    workbook_bytes: int
    raw_records: Mapping[int, _Record]
    audit_counts: Mapping[str, int]
    policy: str = ORIGINAL

    @property
    def shift_slots(self) -> int:
        if self.policy not in (ORIGINAL, ALIGNED):
            raise WeatherTimingError("Invalid weather policy")
        # Interpret the previous raw day's row as this target's weather.
        return -SLOTS_DAY if self.policy == ALIGNED else 0

    def aligned(self, *, expected_sha256: str | None = None) -> WeatherSeries:
        if self.policy != ORIGINAL:
            raise WeatherTimingError("Cannot align an already-aligned weather source")
        if self.campaign != SUMMER:
            raise WeatherTimingError("Calendar alignment is approved only for AGC3 summer agc3_exp2")
        if self.release_doi != RELEASE:
            raise WeatherTimingError(f"A versioned release DOI is required: {RELEASE}")
        if not expected_sha256:
            raise WeatherTimingError("Alignment requires the operator's expected SHA-256 fingerprint")
        actual = self.workbook_sha256
        if expected_sha256.strip().lower() != SUMMER_V1_SHA256 or actual != SUMMER_V1_SHA256:
            raise WeatherTimingError("Weather workbook fingerprint is not the reviewed summer-v1 artifact")
        return replace(self, policy=ALIGNED)

    def get(self, target_time: datetime | str | int) -> WeatherAt | None:
        target, _ = _clock(target_time)
        src = target + self.shift_slots
        raw = self.raw_records.get(src)
        if raw is None:
            return None
        return WeatherAt(target, src, raw.raw_time, raw.values, raw.imputed_fields, raw.clamped_fields)

    def provenance(self) -> dict:
        first, last = min(self.raw_records), max(self.raw_records)
        reviewed = self.release_doi == RELEASE and (
            (self.campaign == SUMMER and self.workbook_sha256 == SUMMER_V1_SHA256)
            or (self.campaign == WINTER and self.workbook_sha256 == WINTER_V1_SHA256)
        )
        return {
            "campaign": self.campaign,
            "release_doi_asserted": self.release_doi,
            "known_release_fingerprint": reviewed,
            "policy": self.policy,
            "raw_source_minus_target_slots": self.shift_slots,
            "source_sha256": self.workbook_sha256,
            "fingerprint_scope": "Reviewed local inner Weather.xlsx bytes; 4TU publishes archive MD5, not an inner-workbook SHA.",
            "source_workbook_bytes": self.workbook_bytes,
            "raw_first_slot": first,
            "raw_last_slot": last,
            "raw_first_time": wall(first),
            "raw_last_time": wall(last),
            "target_first_time": wall(first - self.shift_slots),
            "target_last_time": wall(last - self.shift_slots),
            "counts": dict(self.audit_counts),
            "clock": "Excel local-naive five-minute grid; snap export jitter up to 2 seconds; preserve original time string",
            "evidence": EVIDENCE if self.campaign == SUMMER and reviewed else None,
            "references": dict(SUPPORT) if self.campaign == SUMMER and reviewed else {},
            "scope": "Conditional historical replay only (not an as-issued forecast).",
        }


def _weather_row(values: tuple) -> _Record | None:
    date, t, rh, solar, wind, _sum, _wind_direction, rain, par, pyr, _ah = values
    t, rh = _number(t), _number(rh)
    if t is None or rh is None:
        return None   # Consistent with the frozen research loader.
    filled = []
    clipped = []

    def default(x, fallback, name):
        physical = _number(x)
        if physical is None:
            filled.append(name)
            return fallback
        return physical

    def clamp(x, lo, hi, name):
        bounded = max(lo, min(x, hi))
        if bounded != x:
            clipped.append(name)
        return bounded

    solar = default(solar, 0., "rad")
    par = default(par, solar * 2.05, "par_out")
    wind = default(wind, 2., "wind")
    rain = default(rain, 0., "rain")
    pyr = default(pyr, -25., "heat_em")
    outdoor = (t, clamp(rh, 10., 100., "rh_out"),
               clamp(solar, 0., math.inf, "rad"), clamp(par, 0., math.inf, "par_out"),
               clamp(wind, .1, math.inf, "wind"), 1. if rain > .1 else 0.,
               clamp(pyr, -120., 10., "heat_em"))
    time = date.isoformat(sep=" ") if isinstance(date, datetime) else str(date)
    return _Record(time, outdoor, tuple(filled), tuple(clipped))


def load_agc3_weather(path: str | Path, *, campaign: str,
                      release_doi: str | None = None) -> WeatherSeries:
    """Read, hash and parse the same byte payload, without a hash/read race."""
    path = Path(path)
    try:
        content = path.read_bytes()
        workbook = openpyxl.load_workbook(BytesIO(content), read_only=True, data_only=True)
    except (OSError, ValueError, BadZipFile, openpyxl.utils.exceptions.InvalidFileException) as exc:
        raise WeatherTimingError(f"Cannot read raw weather workbook: {path.name}") from exc
    records = {}
    seen = {}
    conflicts = set()
    counts = {"timestamped_valid": 0, "off_grid_or_invalid_date": 0, "snap_jitter": 0,
              "duplicates": 0, "conflicting_slots": 0, "no_temperature_or_rh": 0}
    try:
        if workbook.sheetnames != ["Sheet1"]:
            raise WeatherTimingError("Unrecognized raw weather workbook sheet inventory")
        iterator = workbook["Sheet1"].iter_rows(values_only=True)
        header = tuple(str(x).strip() for x in next(iterator, ()))
        if header != HEADER:
            raise WeatherTimingError("Unrecognized raw weather header; do not align a processed export")
        for raw in iterator:
            if raw[0] is None:
                continue
            try:
                n, jitter = _clock(raw[0])
            except WeatherTimingError:
                counts["off_grid_or_invalid_date"] += 1
                continue
            counts["timestamped_valid"] += 1
            counts["snap_jitter"] += int(jitter)
            # Compare original values, not values hidden by clipping/defaults.
            if n in seen:
                counts["duplicates"] += 1
                if raw[1:] != seen[n]:
                    conflicts.add(n)
                continue
            seen[n] = raw[1:]
            packet = _weather_row(raw)
            if packet is None:
                counts["no_temperature_or_rh"] += 1
                continue
            records[n] = packet
    finally:
        workbook.close()
    for n in conflicts:
        records.pop(n, None)
    if not records:
        raise WeatherTimingError("No valid weather slots remain")
    counts["conflicting_slots"] = len(conflicts)
    counts["available"] = len(records)
    counts["packets_with_defaulted_fields"] = sum(bool(record.imputed_fields) for record in records.values())
    counts["packets_with_clamped_fields"] = sum(bool(record.clamped_fields) for record in records.values())
    return WeatherSeries(campaign, release_doi, hashlib.sha256(content).hexdigest(),
                         len(content), MappingProxyType(records), MappingProxyType(counts))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--weather", type=Path, required=True)
    cli.add_argument("--campaign", required=True)
    cli.add_argument("--release-doi")
    cli.add_argument("--weather-policy", choices=(ORIGINAL, ALIGNED), default=ORIGINAL)
    cli.add_argument("--expected-weather-sha256")
    cli.add_argument("--show-time", help="Return one source/target weather witness (ISO local-naive time)")
    args = cli.parse_args()
    try:
        case = load_agc3_weather(args.weather, campaign=args.campaign, release_doi=args.release_doi)
        if args.weather_policy == ALIGNED:
            case = case.aligned(expected_sha256=args.expected_weather_sha256)
        elif args.expected_weather_sha256:
            cli.error("--expected-weather-sha256 is only used with an explicit alignment policy")
        info = case.provenance()
        if args.show_time:
            packet = case.get(args.show_time)
            if packet is None:
                cli.error("No weather at the requested time under this policy")
            info["example"] = {
                "target_time": wall(packet.target_slot),
                "source_time_on_grid": wall(packet.source_slot),
                "source_workbook_time": packet.source_workbook_time,
                "outdoor_values": packet.fields(),
                "defaulted_fields": packet.imputed_fields,
                "clamped_fields": packet.clamped_fields,
            }
    except WeatherTimingError as exc:
        cli.error(str(exc))
    print(json.dumps(info, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()

