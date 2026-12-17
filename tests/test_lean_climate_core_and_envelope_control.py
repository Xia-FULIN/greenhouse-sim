"""Unit tests for the Lean V2 single-zone climate core and physical prior envelope robust control study."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import math
import pytest

from greenhouse_digital_twin.calibration.runtime_parameters import simulator_parameters_from_registry
from greenhouse_digital_twin.climate.action_effect_models import SHARED_AIRFLOW_CANDIDATE
from greenhouse_digital_twin.climate.psychrometrics import humidity_ratio_from_rh, relative_humidity_from_ratio
from greenhouse_digital_twin.climate.structure_models import STRUCTURE_DISABLED
from greenhouse_digital_twin.control.envelope_robust_control import (
    ClimateSafetySpec,
    MODEL_STATUS,
    PROMOTION_STATUS,
    RESEARCH_SCOPE,
    build_default_study_controllers,
    run_closed_loop_episode,
    summarize_strategy_across_envelope,
)
from greenhouse_digital_twin.core.lean_climate_core import (
    LeanClimateParameters,
    LeanPhysicalPriorEnvelope,
    build_lean_simulator_parameters,
    generate_prior_envelope_scenarios,
)
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator
from greenhouse_digital_twin.data.schema import Action, Disturbance, GreenhouseState


def _sample_state(ts: datetime, temp_c: float = 20.0, rh_pct: float = 75.0) -> GreenhouseState:
    return GreenhouseState(
        timestamp=ts,
        air_temperature_c=temp_c,
        humidity_ratio=humidity_ratio_from_rh(temp_c, rh_pct),
        co2_ppm=600.0,
        indoor_par_umol_m2_s=0.0,
        pipe_temperature_c=35.0,
        energy_screen_position_pct=0.0,
        blackout_screen_position_pct=0.0,
        canopy_lai=1.0,
        crop_biomass_kg_m2=0.05,
        root_zone_water_fraction=0.15,
        diagnostics={"relative_humidity_pct": rh_pct},
    )


def test_lean_parameters_enforce_bounds_and_experimental_hold() -> None:
    cfg = LeanClimateParameters()
    assert cfg.model_status == "experimental"
    assert cfg.promotion_status == "hold"
    assert 1.0e4 <= cfg.thermal_capacity_j_m2_k <= 5.0e6

    with pytest.raises(ValueError):
        LeanClimateParameters(thermal_capacity_j_m2_k=12_000_000.0)
    with pytest.raises(ValueError):
        LeanClimateParameters(model_status="validated")
    with pytest.raises(ValueError):
        LeanClimateParameters(promotion_status="promoted")


def test_lean_builder_preserves_v1_defaults_and_uses_shared_airflow() -> None:
    v1 = simulator_parameters_from_registry()
    lean = build_lean_simulator_parameters()

    # Frozen V1 defaults remain untouched
    assert v1.climate.thermal_capacity_j_m2_k == 12_000_000.0
    assert v1.climate.humidity_ventilation_gain_s_inv is not None

    # Lean V2 fixes capacity, unifies airflow, and disables complex unobserved modules
    assert lean.climate.thermal_capacity_j_m2_k == 450_000.0
    assert lean.climate.thermal_storage_capacity_j_m2_k == 0.0
    assert lean.structure.mode == STRUCTURE_DISABLED
    assert lean.climate.crop.maximum_biomass_growth_kg_m2_s == 0.0
    assert lean.action_effects.ventilation_model == SHARED_AIRFLOW_CANDIDATE
    assert lean.climate.humidity_ventilation_gain_s_inv is None
    assert lean.climate.thermal_ventilation_gain_w_m2_k is None
    assert lean.climate.co2_ventilation_gain_s_inv is None


def test_lean_simulator_is_numerically_stable_across_weather_regimes() -> None:
    params = build_lean_simulator_parameters()
    sim = GreenhouseSimulator(params)
    t0 = datetime(2024, 10, 1, 8, 0, tzinfo=timezone.utc)
    state = _sample_state(t0, temp_c=20.0, rh_pct=75.0)
    sim.reset(state)

    for k in range(24):
        wth = Disturbance(
            timestamp=t0 + timedelta(minutes=5 * k),
            outdoor_temperature_c=10.0 + 0.5 * k,
            outdoor_relative_humidity_pct=65.0,
            global_radiation_w_m2=400.0 if k < 12 else 50.0,
            wind_speed_m_s=3.5,
        )
        action = Action(heating_request=0.3 if k >= 12 else 0.0, ventilation_opening_pct=40.0 if k < 12 else 5.0)
        res = sim.step(state, action, wth, dt=300.0)
        state = res.next_state
        rh = relative_humidity_from_ratio(state.air_temperature_c, state.humidity_ratio)
        assert math.isfinite(state.air_temperature_c)
        assert math.isfinite(state.humidity_ratio) and state.humidity_ratio >= 0.0
        assert 0.0 <= rh <= 100.0
        assert math.isfinite(state.indoor_par_umol_m2_s) and state.indoor_par_umol_m2_s >= 0.0


def test_prior_envelope_scenarios_and_robust_control_study_run() -> None:
    envelope = LeanPhysicalPriorEnvelope()
    scenarios = generate_prior_envelope_scenarios(envelope)
    assert len(scenarios) == 9
    assert scenarios[0].scenario_id == "nominal"
    assert any(sc.control_delay_steps == 2 for sc in scenarios)

    t0 = datetime(2024, 9, 10, 10, 0, tzinfo=timezone.utc)
    weather_seq = [
        Disturbance(
            timestamp=t0 + timedelta(minutes=5 * k),
            outdoor_temperature_c=22.0,
            outdoor_relative_humidity_pct=60.0,
            global_radiation_w_m2=650.0,
            wind_speed_m_s=2.0,
        )
        for k in range(6)
    ]
    spec = ClimateSafetySpec()
    controllers = build_default_study_controllers(envelope=envelope, spec=spec, horizon_steps=2)
    state0 = _sample_state(t0, temp_c=24.0, rh_pct=70.0)

    for name, ctrl in controllers.items():
        metrics = [
            run_closed_loop_episode(
                initial_state=state0,
                weather_sequence=weather_seq,
                true_scenario=sc,
                strategy_name=name,
                controller=ctrl,
                spec=spec,
                dt_s=300.0,
            )
            for sc in scenarios[:3]
        ]
        summary = summarize_strategy_across_envelope(metrics)
        assert summary["research_scope"] == RESEARCH_SCOPE
        assert summary["model_status"] == MODEL_STATUS
        assert summary["promotion_status"] == PROMOTION_STATUS
        assert summary["scenarios_evaluated"] == 3
        assert 0.0 <= float(summary["worst_case_any_violation_rate_pct"]) <= 100.0
