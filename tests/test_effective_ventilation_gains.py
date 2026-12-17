from datetime import datetime, timezone
from dataclasses import replace

from greenhouse_digital_twin.climate.physics import ClimateParameters, update_climate_state
from greenhouse_digital_twin.data.schema import Disturbance, GreenhouseState


def test_effective_moisture_and_co2_gains_are_explicit_and_diagnostic():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 25.0, 0.012, 900.0, 300.0, canopy_lai=1.0)
    weather = Disturbance(timestamp, 15.0, 60.0, 0.0, 2.0)
    parameters = replace(ClimateParameters(), humidity_ventilation_gain_s_inv=0.001, co2_ventilation_gain_s_inv=0.002)
    _, diagnostics = update_climate_state(
        state,
        weather,
        {"opening_fraction": 0.5, "ventilation_fraction_per_s": 0.02, "indoor_par_umol_m2_s": 0.0},
        30.0,
        parameters,
    )
    assert diagnostics["humidity_ventilation_fraction_per_s"] == 0.0005
    assert diagnostics["co2_ventilation_fraction_per_s"] == 0.001


def test_co2_ventilation_multiplier_scales_physical_exchange():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 25.0, 0.012, 900.0, 300.0, canopy_lai=1.0)
    weather = Disturbance(timestamp, 15.0, 60.0, 0.0, 2.0)
    parameters = replace(ClimateParameters(), co2_ventilation_multiplier=0.5)
    _, diagnostics = update_climate_state(
        state,
        weather,
        {"opening_fraction": 0.5, "ventilation_fraction_per_s": 0.02, "indoor_par_umol_m2_s": 0.0},
        30.0,
        parameters,
    )
    assert diagnostics["co2_ventilation_fraction_per_s"] == 0.01


def test_effective_thermal_ventilation_gain_is_explicit():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 25.0, 0.012, 900.0, 300.0, canopy_lai=1.0)
    weather = Disturbance(timestamp, 15.0, 60.0, 0.0, 2.0)
    parameters = replace(ClimateParameters(), thermal_ventilation_gain_w_m2_k=10.0)
    _, diagnostics = update_climate_state(
        state,
        weather,
        {"opening_fraction": 0.5, "ventilation_fraction_per_s": 0.02, "indoor_par_umol_m2_s": 0.0},
        30.0,
        parameters,
    )
    assert diagnostics["ventilation_heat_loss_w_m2"] == 150.0
