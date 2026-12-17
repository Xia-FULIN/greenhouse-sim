from datetime import datetime, timezone

from greenhouse_digital_twin.control.rule_based_controller import RuleBasedController
from greenhouse_digital_twin.control.state_observer import LightweightStateCorrector
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator
from greenhouse_digital_twin.data.schema import Disturbance, GreenhouseState
from greenhouse_digital_twin.validation.replay import run_assimilated_rule_closed_loop


def test_assimilated_replay_records_correction():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    initial = GreenhouseState(timestamp, 20, 0.01, 400, 100)
    weather = Disturbance(timestamp, 15, 80, 100, 1)
    observed = GreenhouseState(timestamp, 21, 0.011, 450, 120)
    records = run_assimilated_rule_closed_loop(
        initial,
        [weather],
        [observed],
        GreenhouseSimulator(),
        RuleBasedController(),
        LightweightStateCorrector(0.5),
    )
    assert records[0].correction is not None
    assert records[0].correction.after.air_temperature_c != records[0].result.next_state.air_temperature_c
