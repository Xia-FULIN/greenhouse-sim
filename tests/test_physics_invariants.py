from datetime import datetime, timezone
from dataclasses import replace

from greenhouse_digital_twin.climate.physics import ClimateParameters, update_climate_state
from greenhouse_digital_twin.data.schema import Disturbance, GreenhouseState


def test_balance_residuals_are_near_zero():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 500.0, 100.0, canopy_lai=1.0, root_zone_water_fraction=0.15)
    weather = Disturbance(timestamp, 15.0, 80.0, 100.0, 1.0)
    next_state, _ = update_climate_state(
        state,
        weather,
        {
            "solar_gain_w_m2": 50.0,
            "led_heat_flux_w_m2": 20.0,
            "heat_flux_w_m2": 30.0,
            "ventilation_fraction_per_s": 0.001,
            "indoor_par_umol_m2_s": 200.0,
            "co2_injection_request": 0.2,
        },
        30.0,
        __import__("greenhouse_digital_twin.climate.physics", fromlist=["ClimateParameters"]).ClimateParameters(),
    )
    assert abs(next_state.diagnostics["energy_balance_residual_w_m2"]) < 1e-9
    assert abs(next_state.diagnostics["water_balance_residual_kg_m2_s"]) < 1e-12
    assert abs(next_state.diagnostics["co2_balance_residual_ppm_s"]) < 1e-9
    assert next_state.humidity_ratio >= 0
    assert next_state.co2_ppm >= 0


def test_zero_radiation_and_nonnegative_state_bounds():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.0, 0.0, 0.0)
    weather = Disturbance(timestamp, -20.0, 100.0, 0.0, 0.0)
    next_state, _ = update_climate_state(state, weather, {}, 30.0, __import__("greenhouse_digital_twin.climate.physics", fromlist=["ClimateParameters"]).ClimateParameters())
    assert next_state.humidity_ratio >= 0.0
    assert next_state.co2_ppm >= 0.0


def test_two_node_thermal_balance_and_storage_state():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 500.0, 100.0, thermal_storage_temperature_c=18.0)
    weather = Disturbance(timestamp, 10.0, 70.0, 300.0, 1.0)
    parameters = ClimateParameters(
        thermal_capacity_j_m2_k=1_000_000.0,
        thermal_storage_capacity_j_m2_k=8_000_000.0,
        air_structure_coupling_w_m2_k=40.0,
        thermal_input_to_air_fraction=0.8,
    )
    next_state, _ = update_climate_state(
        state,
        weather,
        {"heat_flux_w_m2": 100.0, "indoor_par_umol_m2_s": 200.0},
        30.0,
        parameters,
    )
    assert next_state.thermal_storage_temperature_c is not None
    assert next_state.diagnostics["thermal_two_node_enabled"] == 1.0
    assert abs(next_state.diagnostics["energy_balance_residual_w_m2"]) < 1e-9


def test_condensation_releases_latent_heat_and_preserves_energy_balance():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.014, 500.0, 100.0)
    weather = Disturbance(timestamp, 20.0, 90.0, 0.0, 0.0)
    parameters = replace(
        ClimateParameters(thermal_capacity_j_m2_k=1_000_000.0),
        unresolved_moisture_flux_kg_m2_s=1.0e-5,
    )

    next_state, diagnostics = update_climate_state(state, weather, {}, 300.0, parameters)

    assert diagnostics["condensation_heat_release_w_m2"] > 0.0
    assert diagnostics["condensation_kg_m2_s"] == next_state.diagnostics["condensation_kg_m2_s"]
    assert next_state.diagnostics["condensation_kg_m2_s"] > 0.0
    assert next_state.air_temperature_c > 20.0
    assert abs(next_state.diagnostics["energy_balance_residual_w_m2"]) < 1e-9
    assert abs(next_state.diagnostics["water_balance_residual_kg_m2_s"]) < 1e-12


def test_no_condensation_has_no_latent_heat_release():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.005, 500.0, 100.0)
    weather = Disturbance(timestamp, 20.0, 50.0, 0.0, 0.0)

    next_state, diagnostics = update_climate_state(
        state, weather, {}, 300.0, ClimateParameters(thermal_capacity_j_m2_k=1_000_000.0)
    )

    assert diagnostics["condensation_heat_release_w_m2"] == 0.0
    assert diagnostics["condensation_kg_m2_s"] == 0.0
    assert next_state.diagnostics["condensation_kg_m2_s"] == 0.0


def test_two_node_co2_mixing_is_bounded_and_conservative():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 800.0, 200.0, canopy_lai=2.0)
    weather = Disturbance(timestamp, 20.0, 50.0, 300.0, 2.0)
    parameters = ClimateParameters(co2_canopy_exchange_s_inv=1.0 / 600.0)
    next_state, diagnostics = update_climate_state(
        state,
        weather,
        {
            "co2_injection_ppm_s": 0.2,
            "ventilation_fraction_per_s": 0.001,
            "indoor_par_umol_m2_s": 200.0,
        },
        30.0,
        parameters,
    )
    assert next_state.co2_canopy_ppm is not None
    assert next_state.co2_ppm >= 0.0
    assert next_state.co2_canopy_ppm >= 0.0
    assert diagnostics["co2_canopy_balance_residual_ppm_s"] < 1e-9


def test_single_node_co2_retains_photosynthesis_sink():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 800.0, 200.0, canopy_lai=2.0)
    weather = Disturbance(timestamp, 20.0, 50.0, 300.0, 0.0)
    next_state, diagnostics = update_climate_state(
        state,
        weather,
        {"indoor_par_umol_m2_s": 200.0},
        30.0,
        ClimateParameters(co2_canopy_exchange_s_inv=0.0),
    )
    assert diagnostics["co2_two_node_enabled"] == 0.0
    assert diagnostics["co2_photosynthesis_ppm_s"] > 0.0
    assert next_state.co2_ppm < state.co2_ppm


def test_co2_mass_flux_path_matches_explicit_ppm_flux_path():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 800.0, 200.0)
    weather = Disturbance(timestamp, 20.0, 50.0, 0.0, 0.0)
    parameters = ClimateParameters(co2_air_capacity_kg_m2_ppm=1.8e-6)
    mass_flux = 1.8e-6 * 0.2
    mass_state, mass_diagnostics = update_climate_state(
        state, weather, {"co2_injection_kg_m2_s": mass_flux}, 30.0, parameters
    )
    ppm_state, ppm_diagnostics = update_climate_state(
        state, weather, {"co2_injection_ppm_s": 0.2}, 30.0, parameters
    )
    assert mass_state.co2_ppm == ppm_state.co2_ppm
    assert mass_diagnostics["co2_injection_ppm_s"] == 0.2
    assert mass_diagnostics["co2_injection_kg_m2_s"] == mass_flux
