from datetime import datetime, timezone

from greenhouse_digital_twin.control.state_observer import LightweightStateCorrector
from greenhouse_digital_twin.data.schema import GreenhouseState


def make_state(temp):
    return GreenhouseState(datetime(2024, 1, 1, tzinfo=timezone.utc), temp, 0.01, 400, 100)


def test_state_correction_is_explicit_and_bounded():
    correction = LightweightStateCorrector(gain=0.25).correct(make_state(20), make_state(24))
    assert correction.after.air_temperature_c == 21.0
    assert correction.corrections["air_temperature_c"] == 1.0
    assert correction.before.air_temperature_c == 20.0


def test_state_correction_records_per_field_clipping():
    correction = LightweightStateCorrector(
        gain=1.0,
        max_correction_by_field={"air_temperature_c": 0.5},
    ).correct(make_state(20), make_state(24))
    assert correction.after.air_temperature_c == 20.5
    assert correction.corrections["air_temperature_c"] == 0.5
    assert correction.clipped_fields == ("air_temperature_c",)
