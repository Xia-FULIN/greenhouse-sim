from greenhouse_digital_twin.actuators.led import LEDActuator, LEDParameters
from greenhouse_digital_twin.actuators.ventilation import VentilationActuator, VentilationParameters


def test_ventilation_nonzero_response_has_internal_state_and_lag():
    actuator = VentilationActuator(
        VentilationParameters(response_time_constant_s=300.0)
    )
    first = actuator.step_with_dt(100.0, 30.0, 2.0, 25.0, 20.0)
    second = actuator.step_with_dt(100.0, 300.0, 2.0, 25.0, 20.0)
    assert 0.0 < first["opening_pct"] < 100.0
    assert first["opening_pct"] < second["opening_pct"] <= 100.0


def test_led_nonzero_response_has_internal_state_and_lag():
    actuator = LEDActuator(LEDParameters(response_time_constant_s=300.0))
    first = actuator.step(100.0, 30.0)
    second = actuator.step(100.0, 300.0)
    assert 0.0 < first["activation_pct"] < 100.0
    assert first["activation_pct"] < second["activation_pct"] <= 100.0


def test_led_energy_partition_is_explicit_and_closed():
    output = LEDActuator(LEDParameters(heat_fraction=0.35)).outputs_from_activation(50.0, 30.0)
    assert output["electrical_power_w_m2"] == output["heat_flux_w_m2"] + output["non_heat_power_w_m2"]
    assert output["energy_partition_residual_w_m2"] == 0.0
