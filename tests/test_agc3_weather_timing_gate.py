from datetime import datetime
from pathlib import Path

import openpyxl
import pytest

from tools import agc3_weather_timing_gate as gate


def write_workbook(tmp_path: Path, records: list[tuple], header=gate.HEADER) -> Path:
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Sheet1"
    sheet.append(header)
    for record in records:
        sheet.append(record)
    path = tmp_path / "Weather.xlsx"
    workbook.save(path)
    workbook.close()
    return path


def row(day, t, *, minute=0, second=0, rad=200, wind=2.0, par=400, pyr=-60):
    return datetime(2022, 6, day, 17, minute, second), t, 72, rad, wind, 0, 64, 0, par, pyr, 14


@pytest.fixture
def weather(tmp_path):
    return write_workbook(tmp_path, [row(5, 12.7, rad=157, par=345),
                                     row(6, 18.0, rad=552, par=1186)])


def test_original_audits_without_granting_alignment(weather):
    src = gate.load_agc3_weather(weather, campaign=gate.SUMMER, release_doi=gate.RELEASE)
    assert src.policy == gate.ORIGINAL
    assert src.provenance()["known_release_fingerprint"] is False
    assert src.get("2022-06-06 17:00").fields()["rad"] == 552
    assert src.get("2022-06-06 17:00").target_slot == src.get("2022-06-06 17:00").source_slot
    with pytest.raises(gate.WeatherTimingError, match="operator.*SHA-256"):
        src.aligned()
    with pytest.raises(gate.WeatherTimingError, match="fingerprint"):
        src.aligned(expected_sha256=src.workbook_sha256)
    with pytest.raises(gate.WeatherTimingError, match="fingerprint"):
        src.aligned(expected_sha256=gate.SUMMER_V1_SHA256)


def test_approved_fixture_alignment_is_source_provenanced_and_not_repeatable(weather, monkeypatch):
    orig_bytes = weather.read_bytes()
    src = gate.load_agc3_weather(weather, campaign=gate.SUMMER, release_doi=gate.RELEASE)
    monkeypatch.setattr(gate, "SUMMER_V1_SHA256", src.workbook_sha256)
    aligned = src.aligned(expected_sha256=src.workbook_sha256.upper())
    packet = aligned.get("2022-06-06 17:00")
    assert packet.target_slot - packet.source_slot == 288
    assert packet.source_workbook_time == "2022-06-05 17:00:00"
    assert packet.fields()["t_out"] == 12.7
    assert packet.fields()["rad"] == 157
    assert tuple(packet.fields()) == gate.OUTSIDE
    # Intake doesn't create synthetic raw rows or borrow a future day.
    assert aligned.get("2022-06-05 17:00") is None
    assert aligned.get("2022-06-06 17:05") is None
    assert src.get("2022-06-06 17:00").fields()["rad"] == 552
    assert weather.read_bytes() == orig_bytes
    assert aligned.provenance()["raw_source_minus_target_slots"] == -288
    assert aligned.provenance()["source_sha256"] == src.workbook_sha256
    with pytest.raises(gate.WeatherTimingError, match="already-aligned"):
        aligned.aligned(expected_sha256=src.workbook_sha256)
    # Files with the same name but different bytes are not auto-upgraded.
    other = openpyxl.load_workbook(weather)
    other.active["D2"] = 159
    other.save(weather)
    other.close()
    new = gate.load_agc3_weather(weather, campaign=gate.SUMMER, release_doi=gate.RELEASE)
    assert new.workbook_sha256 != src.workbook_sha256
    with pytest.raises(gate.WeatherTimingError, match="fingerprint"):
        new.aligned(expected_sha256=src.workbook_sha256)


@pytest.mark.parametrize("campaign", [gate.WINTER, "agc1", "agc2", "agc4", "future"])
def test_cross_edition_alignment_denied_even_with_exact_digest(weather, campaign, monkeypatch):
    src = gate.load_agc3_weather(weather, campaign=campaign, release_doi=gate.RELEASE)
    monkeypatch.setattr(gate, "SUMMER_V1_SHA256", src.workbook_sha256)
    with pytest.raises(gate.WeatherTimingError, match="only for AGC3 summer"):
        src.aligned(expected_sha256=src.workbook_sha256)


@pytest.mark.parametrize("release", [None, "10.4121/21960932", "10.4121/21960932.v2"])
def test_missing_or_different_version_cannot_use_fingerprint(weather, release, monkeypatch):
    src = gate.load_agc3_weather(weather, campaign=gate.SUMMER, release_doi=release)
    monkeypatch.setattr(gate, "SUMMER_V1_SHA256", src.workbook_sha256)
    with pytest.raises(gate.WeatherTimingError, match="versioned release"):
        src.aligned(expected_sha256=src.workbook_sha256)


def test_strict_timestamps_advertise_jitter_nonraw_fields_and_conflicts(tmp_path):
    values = [row(5, 12., second=1, wind=None, par=None, pyr=-121),
              row(5, 13., minute=5), row(5, 14., minute=5),
              row(5, 15., minute=10, second=3), row(5, None, minute=15)]
    path = write_workbook(tmp_path, values)
    src = gate.load_agc3_weather(path, campaign=gate.SUMMER)
    assert src.audit_counts["snap_jitter"] == 1
    assert src.audit_counts["duplicates"] == 1
    assert src.audit_counts["conflicting_slots"] == 1
    assert src.audit_counts["off_grid_or_invalid_date"] == 1
    assert src.audit_counts["no_temperature_or_rh"] == 1
    assert src.audit_counts["available"] == 1
    assert src.get("2022-06-05 17:05") is None
    packet = src.get("2022-06-05 17:00")
    assert packet.source_workbook_time == "2022-06-05 17:00:01"
    assert packet.imputed_fields == ("par_out", "wind")
    assert packet.clamped_fields == ("heat_em",)
    assert packet.fields()["heat_em"] == -120
    with pytest.raises(gate.WeatherTimingError, match="local-naive"):
        src.get("2022-06-05 17:00+02:00")
    with pytest.raises(gate.WeatherTimingError, match="date-only"):
        src.get("2022-06-05")


def test_unrecognized_header_is_not_a_raw_weather_workbook(tmp_path):
    path = write_workbook(tmp_path, [row(5, 12)], ("timestamp", *gate.HEADER[1:]))
    with pytest.raises(gate.WeatherTimingError, match="Unrecognized raw weather header"):
        gate.load_agc3_weather(path, campaign=gate.SUMMER, release_doi=gate.RELEASE)

