from pathlib import Path

import pytest

from greenhouse_digital_twin.control.rule_based_controller import RuleBasedController
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator
from greenhouse_digital_twin.data.agc_adapter import load_team_csv, load_weather_csv, observation_to_state
from greenhouse_digital_twin.validation.replay import run_rule_closed_loop


ROOT = Path(__file__).parents[1]
DATA = ROOT / "autonomous_greenhouse_challenge4_timeseries" / "timeseries"


@pytest.mark.skipif(
    not all((DATA / filename).is_file() for filename in ("ideas.csv", "weather.csv")),
    reason="local AGC4 CSV files unavailable",
)
def test_agc_rule_closed_loop_smoke():
    first = next(row for row in load_team_csv(DATA / "ideas.csv") if row.values.get("compartment/air_temperature") is not None)
    disturbances = list(load_weather_csv(DATA / "weather.csv"))[:5]
    records = run_rule_closed_loop(
        observation_to_state(first),
        disturbances,
        GreenhouseSimulator(),
        RuleBasedController(),
    )
    assert len(records) == 5
    assert all(record.result.next_state.air_temperature_c == record.result.next_state.air_temperature_c for record in records)
    assert records[-1].result.diagnostics["substeps"] == 10.0
