from dataclasses import replace

from greenhouse_digital_twin.actuators.co2 import CO2Actuator
from greenhouse_digital_twin.actuators.irrigation import IrrigationActuator
from greenhouse_digital_twin.actuators.led import LEDActuator
from greenhouse_digital_twin.actuators.screens import ScreenActuator
from greenhouse_digital_twin.actuators.ventilation import VentilationActuator


def test_screen_rate_limit_and_transmission():
    screen = ScreenActuator()
    result = screen.step(100.0, 0.0, 30.0)
    assert 0.0 < result["energy_screen_position_pct"] < 100.0
    assert 0.0 < result["transmission_fraction"] < 1.0


def test_co2_rate_limit_is_stateful():
    actuator = CO2Actuator()
    first = actuator.step(1.0, 30.0)
    second = actuator.step(1.0, 30.0)
    assert second["applied_request"] > first["applied_request"]
    assert second["cumulative_request_seconds"] > 0.0


def test_irrigation_has_explicit_water_output():
    irrigation = IrrigationActuator()
    result = irrigation.step(60.0, 30.0)
    assert result["water_input_kg_m2"] > 0.0


def test_efficiency_and_saturation_parameters_affect_physical_outputs():
    led = LEDActuator(replace(LEDActuator().parameters, efficiency=0.5, saturation_activation_pct=50.0))
    assert led.step(100.0, 30.0)["activation_pct"] == 50.0
    assert led.step(100.0, 30.0)["ppfd_umol_m2_s"] == 45.0

    ventilation = VentilationActuator(replace(VentilationActuator().parameters, efficiency=0.5))
    base = VentilationActuator().step_with_dt(100.0, 30.0, 2.0, 25.0, 15.0)
    reduced = ventilation.step_with_dt(100.0, 30.0, 2.0, 25.0, 15.0)
    assert reduced["air_changes_per_hour"] < base["air_changes_per_hour"]

    co2 = CO2Actuator(replace(CO2Actuator().parameters, efficiency=0.5))
    assert co2.step(1.0, 30.0)["physical_output"] < co2.step(1.0, 30.0)["applied_request"]

    irrigation = IrrigationActuator(replace(IrrigationActuator().parameters, efficiency=0.5))
    assert irrigation.step(60.0, 30.0)["water_input_kg_m2"] < IrrigationActuator().step(60.0, 30.0)["water_input_kg_m2"]
