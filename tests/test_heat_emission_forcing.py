from dataclasses import replace

from greenhouse_digital_twin.climate.physics import ClimateParameters, update_climate_state
from greenhouse_digital_twin.data.schema import Disturbance, GreenhouseState


def _state() -> GreenhouseState:
    return GreenhouseState(
        timestamp=__import__("datetime").datetime(2024, 1, 1),
        air_temperature_c=20.0,
        humidity_ratio=0.008,
        co2_ppm=500.0,
        indoor_par_umol_m2_s=0.0,
    )


def _weather(heat_emission_w_m2: float | None) -> Disturbance:
    return Disturbance(
        timestamp=_state().timestamp,
        outdoor_temperature_c=20.0,
        outdoor_relative_humidity_pct=50.0,
        global_radiation_w_m2=0.0,
        wind_speed_m_s=0.0,
        heat_emission_w_m2=heat_emission_w_m2,
    )


def test_signed_heat_emission_is_explicit_balance_input() -> None:
    parameters = replace(
        ClimateParameters(
            thermal_capacity_j_m2_k=1_000_000.0,
            envelope_heat_loss_w_m2_k=0.0,
            crop_transpiration_coeff_kg_m2_s_pa=0.0,
            heat_emission_gain=1.0,
        ),
    )
    no_flux, _ = update_climate_state(_state(), _weather(None), {}, 300.0, parameters)
    sky_loss, diagnostics = update_climate_state(_state(), _weather(-100.0), {}, 300.0, parameters)
    assert sky_loss.air_temperature_c < no_flux.air_temperature_c
    assert diagnostics["heat_emission_w_m2"] == -100.0


def test_heat_emission_gain_zero_preserves_legacy_balance() -> None:
    parameters = replace(
        ClimateParameters(
            thermal_capacity_j_m2_k=1_000_000.0,
            envelope_heat_loss_w_m2_k=0.0,
            crop_transpiration_coeff_kg_m2_s_pa=0.0,
            heat_emission_gain=0.0,
        ),
    )
    legacy, _ = update_climate_state(_state(), _weather(None), {}, 300.0, parameters)
    ignored, diagnostics = update_climate_state(_state(), _weather(-100.0), {}, 300.0, parameters)
    assert ignored.air_temperature_c == legacy.air_temperature_c
    assert diagnostics["heat_emission_w_m2"] == 0.0
