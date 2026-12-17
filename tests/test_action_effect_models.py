from datetime import datetime, timezone
from math import isclose

from greenhouse_digital_twin.actuators.ventilation import VentilationActuator
from greenhouse_digital_twin.climate.action_effect_models import (
    ActionEffectModelParameters,
    NATURAL_VENTILATION_CANDIDATE,
    PIPE_HEAT_TRANSFER_CANDIDATE,
    SHARED_AIRFLOW_CANDIDATE,
    NaturalVentilationParameters,
    PipeHeatTransferParameters,
    natural_ventilation_output,
    pipe_heat_transfer_output,
    screen_optical_components,
)
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator, SimulatorParameters
from greenhouse_digital_twin.data.schema import Action, Disturbance, GreenhouseState


def test_natural_ventilation_candidate_has_explicit_geometry_and_units():
    legacy = VentilationActuator().observed_output(50.0, 2.0, 25.0, 15.0)
    parameters = NaturalVentilationParameters(
        floor_area_m2=96.0,
        roof_vent_area_m2=12.0,
        side_vent_area_m2=8.0,
        vent_height_m=0.68,
        effective_air_volume_m3_m2=3.0,
        leakage_velocity_factor=1.5e-4,
    )
    result = natural_ventilation_output(
        legacy,
        opening_fraction=0.5,
        wind_speed_m_s=2.0,
        indoor_temperature_c=25.0,
        outdoor_temperature_c=15.0,
        parameters=parameters,
    )
    assert result["natural_ventilation_opening_flow_m3_m2_s"] > 0.0
    assert result["natural_ventilation_leakage_flow_m3_m2_s"] == 2.0 * 1.5e-4
    assert isclose(
        result["air_changes_per_hour"],
        result["natural_ventilation_flow_m3_m2_s"] / 3.0 * 3600.0,
    )
    assert result["action_effect_model_code"] == 1.0


def test_natural_ventilation_incomplete_geometry_falls_back_to_legacy():
    legacy = VentilationActuator().observed_output(50.0, 2.0, 25.0, 15.0)
    result = natural_ventilation_output(
        legacy,
        opening_fraction=0.5,
        wind_speed_m_s=2.0,
        indoor_temperature_c=25.0,
        outdoor_temperature_c=15.0,
        parameters=NaturalVentilationParameters(),
    )
    assert result["air_changes_per_hour"] == legacy["air_changes_per_hour"]
    assert result["action_effect_model_code"] == 0.0
    assert result["action_effect_model_fallback"] == 1.0
    assert result["action_effect_model_fallback_reason_code"] == 1.0


def test_natural_ventilation_missing_dimensionless_leakage_factor_falls_back():
    legacy = VentilationActuator().observed_output(50.0, 2.0, 25.0, 15.0)
    parameters = NaturalVentilationParameters(
        floor_area_m2=96.0,
        roof_vent_area_m2=12.0,
        side_vent_area_m2=8.0,
        vent_height_m=0.68,
        effective_air_volume_m3_m2=3.0,
        leakage_coefficient_m_s=1.5e-4,
        leakage_velocity_factor=None,
    )
    result = natural_ventilation_output(
        legacy,
        opening_fraction=0.5,
        wind_speed_m_s=2.0,
        indoor_temperature_c=25.0,
        outdoor_temperature_c=15.0,
        parameters=parameters,
    )
    assert result["air_changes_per_hour"] == legacy["air_changes_per_hour"]
    assert result["action_effect_model_code"] == 0.0
    assert result["action_effect_model_fallback"] == 1.0
    assert result["action_effect_model_fallback_reason_code"] == 2.0


def test_pipe_heat_transfer_candidate_matches_free_convection_form():
    parameters = PipeHeatTransferParameters(pipe_length_m_per_m2=0.5, pipe_diameter_m=0.05)
    result = pipe_heat_transfer_output(
        {"heat_flux_w_m2": 250.0},
        pipe_temperature_c=40.0,
        air_temperature_c=20.0,
        parameters=parameters,
    )
    expected = 1.99 * 3.141592653589793 * 0.05 * 0.5 * (20.0**0.32) * 20.0
    assert isclose(result["heat_flux_w_m2"], expected)
    assert result["heating_action_effect_model_code"] == 1.0


def test_pipe_heat_transfer_does_not_create_cooling_from_a_cold_pipe():
    result = pipe_heat_transfer_output(
        {"heat_flux_w_m2": 250.0},
        pipe_temperature_c=15.0,
        air_temperature_c=20.0,
        parameters=PipeHeatTransferParameters(pipe_length_m_per_m2=0.5, pipe_diameter_m=0.05),
    )
    assert result["heat_flux_w_m2"] == 0.0


def test_screen_optical_components_are_behavior_preserving_and_auditable():
    result = screen_optical_components(
        50.0,
        20.0,
        energy_transmission_reduction=0.55,
        blackout_transmission_reduction=0.85,
    )
    assert isclose(result["screen_optical_transmission_fraction"], 1.0 - 0.55 * 0.5 - 0.85 * 0.2)


def test_candidate_selection_is_downstream_and_explicit():
    action_effects = ActionEffectModelParameters(
        ventilation_model=NATURAL_VENTILATION_CANDIDATE,
        heating_model=PIPE_HEAT_TRANSFER_CANDIDATE,
        natural_ventilation=NaturalVentilationParameters(
            floor_area_m2=96.0,
            roof_vent_area_m2=12.0,
            side_vent_area_m2=8.0,
            vent_height_m=0.68,
            effective_air_volume_m3_m2=3.0,
            leakage_velocity_factor=1.5e-4,
        ),
        pipe_heat_transfer=PipeHeatTransferParameters(
            pipe_length_m_per_m2=0.5,
            pipe_diameter_m=0.05,
        ),
    )
    simulator = GreenhouseSimulator(SimulatorParameters(action_effects=action_effects))
    state = GreenhouseState(
        timestamp=datetime(2024, 9, 3, tzinfo=timezone.utc),
        air_temperature_c=20.0,
        humidity_ratio=0.010,
        co2_ppm=500.0,
        indoor_par_umol_m2_s=0.0,
        pipe_temperature_c=20.0,
        root_zone_water_fraction=0.15,
        canopy_lai=1.0,
        crop_biomass_kg_m2=0.1,
    )
    weather = Disturbance(
        timestamp=state.timestamp,
        outdoor_temperature_c=15.0,
        outdoor_relative_humidity_pct=80.0,
        global_radiation_w_m2=300.0,
        wind_speed_m_s=2.0,
    )
    result = simulator.step(
        state,
        Action(heating_request=0.8, ventilation_opening_pct=50.0),
        weather,
        dt=30.0,
    )
    assert result.actuator_outputs["action_effect_model_code"] == 1.0
    assert result.actuator_outputs["heating_action_effect_model_code"] == 1.0


def test_shared_airflow_candidate_reports_missing_leakage_parameter_and_keeps_legacy_output():
    action_effects = ActionEffectModelParameters(
        ventilation_model=SHARED_AIRFLOW_CANDIDATE,
        natural_ventilation=NaturalVentilationParameters(
            floor_area_m2=96.0,
            roof_vent_area_m2=12.0,
            side_vent_area_m2=8.0,
            vent_height_m=0.68,
            effective_air_volume_m3_m2=3.0,
            leakage_velocity_factor=None,
        ),
    )
    simulator = GreenhouseSimulator(SimulatorParameters(action_effects=action_effects))
    state = GreenhouseState(
        timestamp=datetime(2024, 9, 3, tzinfo=timezone.utc),
        air_temperature_c=20.0,
        humidity_ratio=0.010,
        co2_ppm=500.0,
        indoor_par_umol_m2_s=0.0,
        pipe_temperature_c=20.0,
        root_zone_water_fraction=0.15,
        canopy_lai=1.0,
        crop_biomass_kg_m2=0.1,
    )
    weather = Disturbance(
        timestamp=state.timestamp,
        outdoor_temperature_c=15.0,
        outdoor_relative_humidity_pct=80.0,
        global_radiation_w_m2=300.0,
        wind_speed_m_s=2.0,
    )

    result = simulator.step(
        state,
        Action(ventilation_opening_pct=50.0),
        weather,
        dt=30.0,
    )

    assert result.actuator_outputs["shared_airflow_candidate_status_code"] == 2.0
    assert "shared_air_mass_flow_kg_m2_s" not in result.actuator_outputs
    assert result.actuator_outputs["air_changes_per_hour"] > 0.0
