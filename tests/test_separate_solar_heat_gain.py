from dataclasses import replace

from greenhouse_digital_twin.climate.physics import ClimateParameters, update_climate_state
from greenhouse_digital_twin.data.schema import Disturbance, GreenhouseState


def test_solar_heat_gain_can_differ_from_optical_transmission():
    state = GreenhouseState(__import__("datetime").datetime(2024, 1, 1), 20.0, 0.01, 500.0, 100.0)
    weather = Disturbance(state.timestamp, 10.0, 70.0, 500.0, 1.0)
    parameters = replace(ClimateParameters(), cover_transmission=0.72, solar_heat_gain_fraction=0.35)
    next_state, _ = update_climate_state(state, weather, {}, 30.0, parameters)
    optical_only, _ = update_climate_state(state, weather, {}, 30.0, replace(parameters, solar_heat_gain_fraction=None))
    assert next_state.air_temperature_c < optical_only.air_temperature_c
