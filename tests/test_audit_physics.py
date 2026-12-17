"""Regression tests for stepping, snapshot isolation, and observation routing."""

from dataclasses import replace
from datetime import datetime, timedelta, timezone
from types import MappingProxyType

import pytest

from greenhouse_digital_twin.control.iisi_climate_computer import HoogendoornIISIComputer, IISISetpoints
from greenhouse_digital_twin.core.fast_lean_kernel import FastLeanKernel
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator, SimulatorParameters
from greenhouse_digital_twin.core.snapshot import SimulationSnapshot
from greenhouse_digital_twin.core.unified import UnifiedGreenhouseModel
from greenhouse_digital_twin.crop.crop_models import create_crop_model
from greenhouse_digital_twin.data.contracts import ControlIntent, ObservationRecord
from greenhouse_digital_twin.data.schema import Action, Disturbance, GreenhouseState, ObservedActuatorOutput
from greenhouse_digital_twin.physics.universal_microclimate import EDITION_HARDWARE_SPECS, UniversalMicroclimateSimulator


T0 = datetime(2024, 11, 1, tzinfo=timezone.utc)
STATE = GreenhouseState(T0, 22.0, 0.01, 450.0, 0.0)
WEATHER = Disturbance(T0, 10.0, 70.0, 0.0, 1.0)
BAD_TIME = (0.0, -1.0, float("nan"), float("inf"), -float("inf"))


@pytest.mark.parametrize("bad", BAD_TIME)
def test_nonprogressing_substep_configuration_is_rejected(bad):
    with pytest.raises(ValueError, match="internal_substep_s"):
        SimulatorParameters(internal_substep_s=bad)


@pytest.mark.parametrize("bad", BAD_TIME)
def test_public_integrators_reject_invalid_duration_without_mutation(bad):
    sim = GreenhouseSimulator()
    observed = ObservedActuatorOutput(T0, 0.0, 0.0, 0.0, 0.0, 0.0)
    controller = HoogendoornIISIComputer()
    crop = create_crop_model("dwarf_tomato")
    universal = UniversalMicroclimateSimulator(EDITION_HARDWARE_SPECS["agc4_dwarf_tomato"], crop)
    fast = FastLeanKernel()
    forcing = dict(t_out=10.0, rh_out=70.0, rad_w_m2=0.0, wind_m_s=1.0, es_pct=0.0)
    with pytest.raises(ValueError, match="dt must be finite and positive"):
        sim.step(STATE, Action(heating_request=1.0), WEATHER, dt=bad)
    with pytest.raises(ValueError, match="dt must be finite and positive"):
        sim.step_observed_output(STATE, observed, WEATHER, dt=bad)
    with pytest.raises(ValueError, match="dt_s must be finite and positive"):
        controller.step(t_air_c=22, rh_pct=65, co2_ppm=400, t_out_c=10,
                        wind_m_s=1, is_raining=False, global_rad_w_m2=0,
                        setpoints=IISISetpoints(), dt_s=bad)
    with pytest.raises(ValueError, match="dt_s must be finite and positive"):
        universal.run([], dt_s=bad)
    with pytest.raises(ValueError, match="dt_s must be finite and positive"):
        fast.step_observed(22, 0.01, 0, **forcing, lee_pct=0.0, wind_pct=0.0,
                           bs_pct=0.0, led_pct=0.0, heating_energy_mj=1, pipe_temp_c=None, dt_s=bad)
    with pytest.raises(ValueError, match="dt_s must be finite and positive"):
        fast.step_control(22, 0.01, 0, 0, **forcing, heating_cmd=0.0, vent_pct=0.0, dt_s=bad)
    assert sim.heating.applied_request == 0.0
    assert controller.state.int_pipe == 0.0


def test_fast_kernel_does_not_silently_substitute_euler_for_unknown_mode():
    fast = FastLeanKernel()
    with pytest.raises(ValueError, match="unsupported integration mode"):
        fast.step_control(22, 0.01, 0, 0, t_out=10, rh_out=70, rad_w_m2=0,
                             wind_m_s=1, es_pct=0, heating_cmd=0, vent_pct=0, mode="exponentail_safe")


def test_snapshot_capture_and_export_are_detached_from_nested_mutable_inputs():
    diagnostics = {"probe": 22.0}
    ctrl = {"integrator": {"state": [1]}}
    observation_queue = [{"values": [10]}]
    events = [{"payload": {"values": [2]}}]
    random = {"generator": {"state": [9]}}
    runtime = {"schedule": {"times": [120]}}
    snap = SimulationSnapshot(replace(STATE, diagnostics=MappingProxyType(diagnostics)), {},
                              controller_state=ctrl, observation_queue=observation_queue,
                              event_queue=events, random_state=random, runtime_config=runtime)
    expected = snap.to_dict()

    diagnostics["probe"] = 0.0
    ctrl["integrator"]["state"][0] = 0
    observation_queue[0]["values"][0] = 0
    events[0]["payload"]["values"][0] = 0
    random["generator"]["state"][0] = 0
    runtime["schedule"]["times"][0] = 0
    assert snap.to_dict() == expected

    exported = snap.to_dict()
    copied = SimulationSnapshot.from_dict(exported)
    exported["state"]["diagnostics"]["probe"] = -1.0
    exported["controller_state"]["integrator"]["state"][0] = -1
    exported["observation_queue"][0]["values"][0] = -1
    exported["event_queue"][0]["payload"]["values"][0] = -1
    exported["random_state"]["generator"]["state"][0] = -1
    exported["runtime_config"]["schedule"]["times"][0] = -1
    assert copied.to_dict() == snap.to_dict() == expected


def test_unified_controller_uses_mapping_key_for_timely_unnamed_observation():
    available = ObservationRecord(30.0, "degC", T0, T0, T0, None, "probe", "observed")
    future = replace(available, value=10, available_time=T0 + timedelta(seconds=1))
    model = UnifiedGreenhouseModel()
    intent = ControlIntent(timestamp=T0, source="test")
    cold = model.step(STATE, WEATHER, intent, observations={"air_temperature_c": future})
    hot = model.step(STATE, WEATHER, intent, observations={"air_temperature_c": available})
    assert cold.audit["available_observation_count"] == 0
    assert hot.audit["available_observation_count"] == 1
    assert cold.simulation.requested_action.ventilation_opening_pct == 0.0
    assert hot.simulation.requested_action.ventilation_opening_pct > 0.0

