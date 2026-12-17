from datetime import datetime, timezone

from greenhouse_digital_twin.data.agc_adapter import observation_to_state
from greenhouse_digital_twin.data.schema import Observation


def test_state_mapping_rejects_implausible_indoor_temperature():
    row = Observation(
        datetime(2024, 1, 1, tzinfo=timezone.utc),
        "reference",
        {
            "compartment/air_temperature": -10.0,
            "compartment/relative_humidity": 80.0,
            "compartment/co2_concentration": 500.0,
            "compartment/par": 0.0,
        },
        "reference.csv",
        2,
    )
    try:
        observation_to_state(row)
    except ValueError as error:
        assert "outside canonical state bounds" in str(error)
    else:
        raise AssertionError("invalid indoor temperature was accepted")
