from datetime import datetime, timezone, timedelta

from greenhouse_digital_twin.data.agc_adapter import state_transition_quality_error
from greenhouse_digital_twin.data.schema import Observation


def test_transition_quality_rejects_large_temperature_jump():
    t = datetime(2024, 1, 1, tzinfo=timezone.utc)
    values = {
        "compartment/air_temperature": 20.0,
        "compartment/relative_humidity": 70.0,
        "compartment/co2_concentration": 500.0,
        "compartment/par": 100.0,
    }
    current = Observation(t, "reference", values, "reference.csv", 2)
    following = Observation(t + timedelta(seconds=300), "reference", {**values, "compartment/air_temperature": 26.0}, "reference.csv", 3)
    assert state_transition_quality_error(current, following) is not None
