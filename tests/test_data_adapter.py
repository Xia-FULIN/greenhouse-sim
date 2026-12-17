from pathlib import Path

import pytest

from greenhouse_digital_twin.data.agc_adapter import load_team_measurements_xlsx

DATA = Path(__file__).resolve().parents[1] / "autonomous_greenhouse_challenge4_timeseries" / "timeseries"
WORKBOOK = DATA / "all_teams_measurements.xlsx"
pytestmark = pytest.mark.skipif(not WORKBOOK.is_file(), reason="local AGC4 workbook unavailable")


def test_measurements_workbook_adapter_preserves_raw_mass_field():
    observations = []
    for observation in load_team_measurements_xlsx(WORKBOOK, "agrifusion"):
        observations.append(observation)
        if observation.values.get("compartment/mass.plant") is not None:
            break
    assert observations
    assert "compartment/mass.plant" in observations[0].values
    assert observations[-1].values["compartment/mass.plant"] is not None
    assert observations[-1].source_file.endswith("all_teams_measurements.xlsx")


def test_measurements_workbook_adapter_keeps_team_specific_units_out_of_mapping():
    observation = next(load_team_measurements_xlsx(WORKBOOK, "trigger"))
    assert "compartment/mass.plant" in observation.values
