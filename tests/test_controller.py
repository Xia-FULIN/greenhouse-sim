from datetime import datetime, timedelta, timezone

from greenhouse_digital_twin.control.rule_based_controller import ControlTargets, RuleBasedController
from greenhouse_digital_twin.data.contracts import CONTROL_INTENT_FIELD_UNITS, ControlIntent
from greenhouse_digital_twin.data.schema import Disturbance, GreenhouseState


def test_rule_controller_maps_targets_to_physical_action():
    state = GreenhouseState(
        timestamp=datetime(2024, 9, 3, tzinfo=timezone.utc),
        air_temperature_c=17.0,
        humidity_ratio=0.012,
        co2_ppm=400.0,
        indoor_par_umol_m2_s=0.0,
        diagnostics={"relative_humidity_pct": 88.0},
    )
    weather = Disturbance(
        timestamp=state.timestamp,
        outdoor_temperature_c=10.0,
        outdoor_relative_humidity_pct=90.0,
        global_radiation_w_m2=0.0,
        wind_speed_m_s=2.0,
    )
    action = RuleBasedController(ControlTargets(led_activation_pct=40.0)).compute(state, weather)
    assert action.heating_request > 0.0
    assert action.ventilation_opening_pct >= 25.0
    assert action.led_activation_pct == 40.0
    assert action.co2_injection_request > 0.0


def test_irrigation_interval_requires_explicit_shot_duration():
    state = GreenhouseState(datetime(2024, 9, 3, tzinfo=timezone.utc), 20.0, 0.01, 500.0, 0.0)
    weather = Disturbance(state.timestamp, 15.0, 80.0, 0.0, 0.0)
    controller = RuleBasedController(ControlTargets(irrigation_interval_min=30.0))
    assert controller.compute(state, weather).irrigation_duration_s == 0.0
    controller = RuleBasedController(ControlTargets(irrigation_interval_min=30.0, irrigation_shot_duration_s=60.0))
    first = controller.compute(state, weather)
    later_weather = Disturbance(state.timestamp + timedelta(minutes=30), 15.0, 80.0, 0.0, 0.0)
    second = controller.compute(state, later_weather)
    assert first.irrigation_duration_s == 60.0
    assert second.irrigation_duration_s == 60.0


def test_rule_controller_never_promotes_vip_feedback_to_actuator_targets():
    timestamp = datetime(2024, 9, 3, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 500.0, 0.0)
    weather = Disturbance(timestamp, 15.0, 80.0, 0.0, 0.0)
    targets = ControlTargets(
        led_activation_pct=10.0,
        energy_screen_position_pct=20.0,
        blackout_screen_position_pct=30.0,
        irrigation_duration_s=0.0,
    )
    vip_values = {
        "led_activation_pct": 90.0,
        "energy_screen_position_pct": 80.0,
        "blackout_screen_position_pct": 70.0,
        "irrigation_duration_s": 120.0,
    }
    intent = ControlIntent(
        timestamp=timestamp,
        vip=vip_values,
        vip_units={name: CONTROL_INTENT_FIELD_UNITS[name] for name in vip_values},
        source="synthetic_read_only_vip_feedback",
    )

    action = RuleBasedController(targets).compute(state, weather, intent=intent)

    assert action.led_activation_pct == 10.0
    assert action.energy_screen_position_pct == 20.0
    assert action.blackout_screen_position_pct == 30.0
    assert action.irrigation_duration_s == 0.0
