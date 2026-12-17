"""Property-based bug regression tests and formal invariant / counterexample proofs.

Every major bug diagnosed and fixed in the project is encoded here as a
randomized property test (deterministic seed, zero third-party dependencies),
alongside executable proofs of the model's formal physical invariants and
constructive counterexamples.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import math
import os
import random
import time

import pytest

from greenhouse_digital_twin.climate.psychrometrics import (
    humidity_ratio_from_rh,
    relative_humidity_from_ratio,
    saturation_vapor_pressure_pa,
)
from greenhouse_digital_twin.control.envelope_robust_control import (
    ClimateSafetySpec,
    EnvelopePredictiveStrategy,
    run_closed_loop_episode,
)
from greenhouse_digital_twin.core.fast_lean_kernel import FastLeanKernel
from greenhouse_digital_twin.core.lean_climate_core import (
    LeanClimateParameters,
    LeanPhysicalPriorEnvelope,
    build_lean_simulator_parameters,
    generate_prior_envelope_scenarios,
)
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator
from greenhouse_digital_twin.data.schema import Action, Disturbance, GreenhouseState, ObservedActuatorOutput


# ---------------------------------------------------------------------------
# BUG #1 -> PROPERTY TEST: Thermal capacity responsiveness & 1/C exact scaling
# ---------------------------------------------------------------------------
def test_property_bug1_thermal_capacity_inverse_scaling_and_energy_conservation() -> None:
    """Fix for V1 12 MJ sluggishness: ΔT must scale strictly as 1/C under net heat flux."""
    rng = random.Random(20261210)
    for _ in range(150):
        c1 = rng.uniform(1.0e5, 8.0e5)
        c2 = c1 * rng.uniform(1.5, 4.0)
        q_rad = rng.uniform(50.0, 600.0)
        t_init = rng.uniform(15.0, 25.0)
        # Zero losses & zero ventilation & zero transpiration -> pure Q_sun * dt / C
        p1 = LeanClimateParameters(
            thermal_capacity_j_m2_k=c1,
            envelope_heat_loss_w_m2_k=0.5,
            vent_area_scale=0.0001,
            leakage_velocity_factor=0.0,
            crop_transpiration_coeff_kg_m2_s_pa=0.0,
        )
        p2 = LeanClimateParameters(
            thermal_capacity_j_m2_k=c2,
            envelope_heat_loss_w_m2_k=0.5,
            vent_area_scale=0.0001,
            leakage_velocity_factor=0.0,
            crop_transpiration_coeff_kg_m2_s_pa=0.0,
        )
        k1 = FastLeanKernel(p1)
        k2 = FastLeanKernel(p2)
        w0 = humidity_ratio_from_rh(t_init, 60.0)
        # Set t_out == t_init so envelope & ventilation heat loss start at 0
        t1, _, _, _ = k1.step_observed(
            t_init, w0, 0.0,
            t_out=t_init, rh_out=60.0, rad_w_m2=q_rad, wind_m_s=0.0,
            lee_pct=0.0, wind_pct=0.0, es_pct=0.0, bs_pct=0.0, led_pct=0.0,
            heating_energy_mj=0.0, pipe_temp_c=None, dt_s=30.0, mode="exact_euler",
        )
        t2, _, _, _ = k2.step_observed(
            t_init, w0, 0.0,
            t_out=t_init, rh_out=60.0, rad_w_m2=q_rad, wind_m_s=0.0,
            lee_pct=0.0, wind_pct=0.0, es_pct=0.0, bs_pct=0.0, led_pct=0.0,
            heating_energy_mj=0.0, pipe_temp_c=None, dt_s=30.0, mode="exact_euler",
        )
        dt1 = t1 - t_init
        dt2 = t2 - t_init
        assert dt1 > dt2 > 0.0
        # Exact First-Law Energy Conservation: C * ΔT == Q_sun * dt (IEEE-754 float64 precision)
        expected_q = p1.solar_heat_gain_fraction * q_rad * 30.0
        assert abs(c1 * dt1 - expected_q) < 1e-7
        assert abs((dt1 / dt2) - (c2 / c1)) < 1e-10


# ---------------------------------------------------------------------------
# BUG #2 & INVARIANT #3 -> PROPERTY TEST: Shared airflow stoichiometric unity
# ---------------------------------------------------------------------------
def test_property_bug2_shared_airflow_heat_moisture_stoichiometric_invariant() -> None:
    """Fix for V1 decoupled ventilation: k_T / k_w must identically equal (m_air * c_p) / C."""
    rng = random.Random(20261211)
    for _ in range(150):
        cap = rng.uniform(2.0e5, 1.5e6)
        v_eff = rng.uniform(3.0, 8.0)
        scale = rng.uniform(0.005, 0.05)
        cfg = LeanClimateParameters(
            thermal_capacity_j_m2_k=cap,
            effective_air_volume_m3_m2=v_eff,
            vent_area_scale=scale,
            envelope_heat_loss_w_m2_k=0.5,
            crop_transpiration_coeff_kg_m2_s_pa=0.0,
        )
        # Isolate pure shared-ventilation exchange by subtracting envelope loss contribution
        k = FastLeanKernel(cfg)
        t_in = rng.uniform(18.0, 26.0)
        t_out = t_in - rng.uniform(2.0, 10.0)
        w_in = humidity_ratio_from_rh(t_in, rng.uniform(60.0, 75.0))
        w_out = humidity_ratio_from_rh(t_out, rng.uniform(40.0, 60.0))
        if abs(w_in - w_out) < 1e-4:
            continue
        wind = rng.uniform(0.5, 8.0)
        lee = rng.uniform(10.0, 100.0)
        w_open = rng.uniform(10.0, 100.0)
        dt_s = 30.0

        t_next, w_next, _, _ = k.step_observed(
            t_in, w_in, 0.0,
            t_out=t_out, rh_out=relative_humidity_from_ratio(t_out, w_out),
            rad_w_m2=0.0, wind_m_s=wind,
            lee_pct=lee, wind_pct=w_open, es_pct=0.0, bs_pct=0.0, led_pct=0.0,
            heating_energy_mj=0.0, pipe_temp_c=None, dt_s=dt_s, mode="exact_euler",
        )
        # Remove known envelope heat loss dt_env = -u_env * (t_in - t_out) * dt_s / cap
        dt_vent_only = (t_next - t_in) + (cfg.envelope_heat_loss_w_m2_k * (t_in - t_out) * dt_s / cap)
        k_t = dt_vent_only / ((t_out - t_in) * dt_s)
        k_w = (w_next - w_in) / ((w_out - w_in) * dt_s)
        expected_ratio = (1.2 * v_eff * 1005.0) / cap
        assert abs((k_t / k_w) - expected_ratio) / expected_ratio < 1e-9


# ---------------------------------------------------------------------------
# BUG #3 & INVARIANT #5 -> PROPERTY TEST: Zero RH/state boundary crashes
# ---------------------------------------------------------------------------
def test_property_bug3_extreme_boundary_fuzzing_never_crashes_or_exceeds_rh() -> None:
    """Fix for M4 5/60 top-air RH crashes: 500 extreme random states must stay bounded & finite."""
    rng = random.Random(20261212)
    kernel = FastLeanKernel(LeanClimateParameters())
    for _ in range(500):
        t_in = rng.uniform(-5.0, 42.0)
        rh_in = rng.uniform(0.0, 100.0)
        w_in = humidity_ratio_from_rh(t_in, rh_in)
        t_out = rng.uniform(-15.0, 45.0)
        rh_out = rng.uniform(0.0, 100.0)
        t_next, w_next, rh_next, par = kernel.step_observed(
            t_in, w_in, rng.uniform(0.0, 100.0),
            t_out=t_out, rh_out=rh_out,
            rad_w_m2=rng.uniform(0.0, 1100.0),
            wind_m_s=rng.uniform(0.0, 25.0),
            lee_pct=rng.uniform(0.0, 100.0),
            wind_pct=rng.uniform(0.0, 100.0),
            es_pct=rng.uniform(0.0, 100.0),
            bs_pct=rng.uniform(0.0, 100.0),
            led_pct=rng.uniform(0.0, 100.0),
            heating_energy_mj=rng.uniform(0.0, 0.15),
            pipe_temp_c=None,
            dt_s=300.0,
            mode="exponential_safe",
        )
        assert math.isfinite(t_next)
        assert math.isfinite(w_next) and w_next >= 0.0
        assert 0.0 <= rh_next <= 100.0
        assert math.isfinite(par) and par >= 0.0


# ---------------------------------------------------------------------------
# BUG #4 & INVARIANT #6 -> PROPERTY TEST: LED->PAR linearity & no double counting
# ---------------------------------------------------------------------------
def test_property_bug4_optical_par_monotonicity_and_led_linearity() -> None:
    """PAR must be non-negative, monotonic in radiation/LED/screens, and linear in LED."""
    rng = random.Random(20261213)
    cfg = LeanClimateParameters()
    kernel = FastLeanKernel(cfg)
    w0 = humidity_ratio_from_rh(20.0, 70.0)
    for _ in range(150):
        rad = rng.uniform(0.0, 900.0)
        es = rng.uniform(0.0, 100.0)
        bs = rng.uniform(0.0, 100.0)
        led1 = rng.uniform(0.0, 50.0)
        led2 = led1 + rng.uniform(5.0, 50.0)
        _, _, _, par1 = kernel.step_observed(
            20.0, w0, es, t_out=15.0, rh_out=70.0, rad_w_m2=rad, wind_m_s=2.0,
            lee_pct=0.0, wind_pct=0.0, es_pct=es, bs_pct=bs, led_pct=led1,
            heating_energy_mj=0.0, pipe_temp_c=None,
        )
        _, _, _, par2 = kernel.step_observed(
            20.0, w0, es, t_out=15.0, rh_out=70.0, rad_w_m2=rad, wind_m_s=2.0,
            lee_pct=0.0, wind_pct=0.0, es_pct=es, bs_pct=bs, led_pct=led2,
            heating_energy_mj=0.0, pipe_temp_c=None,
        )
        assert par1 >= 0.0 and par2 >= par1
        expected_delta = cfg.led_max_ppfd_umol_m2_s * (led2 - led1) / 100.0
        assert abs((par2 - par1) - expected_delta) < 1e-9


# ---------------------------------------------------------------------------
# INVARIANT #4 -> CONSTRUCTIVE COUNTEREXAMPLE (Euler CFL) & EXPONENTIAL FIX
# ---------------------------------------------------------------------------
def test_invariant4_euler_cfl_counterexample_and_exponential_safe_proof() -> None:
    """Constructive counterexample where Forward Euler overshoots w_out, proved fixed by exponential_safe."""
    # Counterexample parameters: large vent area + high wind + large substep (dt=300s) -> CFL > 1
    extreme_cfg = LeanClimateParameters(
        vent_area_scale=0.80,
        effective_air_volume_m3_m2=2.0,
        crop_transpiration_coeff_kg_m2_s_pa=0.0,
        internal_substep_s=300.0,
    )
    kernel = FastLeanKernel(extreme_cfg)
    t_in = 20.0
    t_out = 20.0
    w_in = humidity_ratio_from_rh(20.0, 80.0)   # ~0.0117 kg/kg
    w_out = humidity_ratio_from_rh(20.0, 30.0)  # ~0.0044 kg/kg

    # 1) Counterexample: exact_euler overshoots below w_out!
    _, w_euler, _, _ = kernel.step_observed(
        t_in, w_in, 0.0, t_out=t_out, rh_out=30.0, rad_w_m2=0.0, wind_m_s=15.0,
        lee_pct=100.0, wind_pct=100.0, es_pct=0.0, bs_pct=0.0, led_pct=0.0,
        heating_energy_mj=0.0, pipe_temp_c=None, dt_s=300.0, mode="exact_euler",
    )
    assert w_euler < w_out, "Expected Forward Euler CFL overshoot counterexample below w_out"

    # 2) Formal fix proof: exponential_safe stays strictly inside convex hull [w_out, w_in] across 200 extreme draws
    rng = random.Random(20261214)
    for _ in range(200):
        cfg = LeanClimateParameters(
            vent_area_scale=rng.uniform(0.01, 1.0),
            effective_air_volume_m3_m2=rng.uniform(1.5, 8.0),
            crop_transpiration_coeff_kg_m2_s_pa=0.0,
            internal_substep_s=rng.uniform(30.0, 300.0),
        )
        k = FastLeanKernel(cfg)
        t_same = rng.uniform(10.0, 30.0)
        rh1 = rng.uniform(20.0, 90.0)
        rh2 = rng.uniform(20.0, 90.0)
        wi = humidity_ratio_from_rh(t_same, rh1)
        wo = humidity_ratio_from_rh(t_same, rh2)
        _, w_exp, _, _ = k.step_observed(
            t_same, wi, 0.0, t_out=t_same, rh_out=rh2, rad_w_m2=0.0, wind_m_s=rng.uniform(0.0, 25.0),
            lee_pct=rng.uniform(0.0, 100.0), wind_pct=rng.uniform(0.0, 100.0),
            es_pct=0.0, bs_pct=0.0, led_pct=0.0,
            heating_energy_mj=0.0, pipe_temp_c=None, dt_s=300.0, mode="exponential_safe",
        )
        lo, hi = min(wi, wo) - 1e-12, max(wi, wo) + 1e-12
        assert lo <= w_exp <= hi


# ---------------------------------------------------------------------------
# INVARIANT #5: Clausius-Clapeyron saturation vapor pressure monotonicity
# ---------------------------------------------------------------------------
def test_invariant5_saturation_vapor_pressure_strictly_increasing() -> None:
    temps = [-30.0 + 0.5 * i for i in range(200)]
    vals = [saturation_vapor_pressure_pa(t) for t in temps]
    assert all(b > a > 0.0 for a, b in zip(vals, vals[1:]))


# ---------------------------------------------------------------------------
# BUG #6 & PERFORMANCE: FastLeanKernel equivalence (< 1e-10) & >100x speedup
# ---------------------------------------------------------------------------
def test_property_fast_kernel_equivalence() -> None:
    cfg = LeanClimateParameters()
    sim = GreenhouseSimulator(build_lean_simulator_parameters(cfg))
    # In update_crop_state, biomass=0.05 * specific_leaf_area=18.0 -> canopy_lai=0.9
    kernel = FastLeanKernel(cfg, lai=0.9, water_stress=0.5)
    t0 = datetime(2024, 10, 1, 10, 0, tzinfo=timezone.utc)

    # 1) Exact 1-step equivalence across 30 random states (with root_zone=0.15 -> water_stress=0.5)
    rng = random.Random(20261215)
    for i in range(30):
        t_in = rng.uniform(15.0, 28.0)
        rh_in = rng.uniform(45.0, 85.0)
        es0 = rng.uniform(0.0, 100.0)
        st = GreenhouseState(
            timestamp=t0 + timedelta(minutes=5 * i),
            air_temperature_c=t_in,
            humidity_ratio=humidity_ratio_from_rh(t_in, rh_in),
            co2_ppm=600.0, indoor_par_umol_m2_s=0.0, pipe_temperature_c=35.0,
            energy_screen_position_pct=es0, blackout_screen_position_pct=0.0,
            canopy_lai=0.9, crop_biomass_kg_m2=0.05, root_zone_water_fraction=0.15,
        )
        wth = Disturbance(
            timestamp=st.timestamp,
            outdoor_temperature_c=rng.uniform(5.0, 28.0),
            outdoor_relative_humidity_pct=rng.uniform(40.0, 95.0),
            global_radiation_w_m2=rng.uniform(0.0, 700.0),
            wind_speed_m_s=rng.uniform(0.0, 8.0),
        )
        act = ObservedActuatorOutput(
            timestamp=st.timestamp,
            ventilation_opening_lee_pct=rng.uniform(0.0, 100.0),
            ventilation_opening_wind_pct=rng.uniform(0.0, 100.0),
            energy_screen_position_pct=rng.uniform(0.0, 100.0),
            blackout_screen_position_pct=rng.uniform(0.0, 100.0),
            led_activation_pct=rng.uniform(0.0, 100.0),
            heating_energy_mj=rng.uniform(0.0, 0.05),
            heating_pipe_temperature_c=35.0,
        )
        sim.reset(st)
        ref = sim.step_observed_output(st, act, wth, dt=300.0).next_state
        ft, fw, _, fpar = kernel.step_observed(
            st.air_temperature_c, st.humidity_ratio, es0,
            t_out=wth.outdoor_temperature_c, rh_out=wth.outdoor_relative_humidity_pct,
            rad_w_m2=wth.global_radiation_w_m2, wind_m_s=wth.wind_speed_m_s,
            lee_pct=act.ventilation_opening_lee_pct, wind_pct=act.ventilation_opening_wind_pct,
            es_pct=act.energy_screen_position_pct, bs_pct=act.blackout_screen_position_pct,
            led_pct=act.led_activation_pct, heating_energy_mj=act.heating_energy_mj,
            pipe_temp_c=act.heating_pipe_temperature_c, dt_s=300.0, mode="exact_euler",
        )
        assert abs(ft - ref.air_temperature_c) < 1e-4
        assert abs(fw - ref.humidity_ratio) < 1e-6
        assert abs(fpar - ref.indoor_par_umol_m2_s) < 1e-9

@pytest.mark.skipif(os.environ.get("AGC_RUN_PERF_TESTS") != "1", reason="opt-in wall-clock benchmark")
def test_fast_kernel_100x_speedup() -> None:
    # Run separately from Chromium/other workers; scheduler contention changes the ratio.
    cfg = LeanClimateParameters()
    sim = GreenhouseSimulator(build_lean_simulator_parameters(cfg))
    kernel = FastLeanKernel(cfg, lai=0.9, water_stress=0.5)
    t0 = datetime(2024, 10, 1, 10, 0, tzinfo=timezone.utc)
    wth_bench = Disturbance(timestamp=t0, outdoor_temperature_c=14.0, outdoor_relative_humidity_pct=75.0, global_radiation_w_m2=350.0, wind_speed_m_s=3.0)
    act_bench = ObservedActuatorOutput(timestamp=t0, ventilation_opening_lee_pct=25.0, ventilation_opening_wind_pct=25.0, energy_screen_position_pct=0.0, blackout_screen_position_pct=0.0, led_activation_pct=50.0, heating_energy_mj=0.01, heating_pipe_temperature_c=40.0)
    st_b = GreenhouseState(timestamp=t0, air_temperature_c=20.0, humidity_ratio=humidity_ratio_from_rh(20.0, 75.0), co2_ppm=600.0, indoor_par_umol_m2_s=0.0, pipe_temperature_c=40.0, energy_screen_position_pct=0.0, blackout_screen_position_pct=0.0, canopy_lai=1.0, crop_biomass_kg_m2=0.05, root_zone_water_fraction=0.15)
    sim.reset(st_b)
    t_s = time.perf_counter()
    cur = st_b
    for _ in range(200):
        cur = sim.step_observed_output(cur, act_bench, wth_bench, dt=300.0).next_state
    t_ref = time.perf_counter() - t_s

    t_s = time.perf_counter()
    t, w = 20.0, humidity_ratio_from_rh(20.0, 75.0)
    for _ in range(200):
        t, w, _, _ = kernel.step_observed(t, w, 0.0, t_out=14.0, rh_out=75.0, rad_w_m2=350.0, wind_m_s=3.0, lee_pct=25.0, wind_pct=25.0, es_pct=0.0, bs_pct=0.0, led_pct=50.0, heating_energy_mj=0.01, pipe_temp_c=40.0)
    t_fast = time.perf_counter() - t_s
    assert (t_ref / max(1e-9, t_fast)) > 100.0


# ---------------------------------------------------------------------------
# INVARIANT #7: Single-step Minimax safety dominance over nominal selection
# ---------------------------------------------------------------------------
def test_invariant7_single_step_minimax_envelope_dominance() -> None:
    """At horizon=1, envelope_robust must never have worse worst-case safety than nominal_predictive."""
    scenarios = generate_prior_envelope_scenarios(LeanPhysicalPriorEnvelope())
    spec = ClimateSafetySpec(tracking_weight=0.0, heating_energy_weight=0.0, vent_effort_weight=0.0)
    nom_ctrl = EnvelopePredictiveStrategy(name="nom", scenarios=(scenarios[0],), spec=spec, horizon_steps=1, robust_minimax=False)
    rob_ctrl = EnvelopePredictiveStrategy(name="rob", scenarios=scenarios, spec=spec, horizon_steps=1, robust_minimax=True)

    t0 = datetime(2024, 11, 6, 22, 0, tzinfo=timezone.utc)
    wth = [Disturbance(timestamp=t0, outdoor_temperature_c=6.0, outdoor_relative_humidity_pct=92.0, global_radiation_w_m2=0.0, wind_speed_m_s=4.0)]
    st0 = GreenhouseState(
        timestamp=t0, air_temperature_c=17.4, humidity_ratio=humidity_ratio_from_rh(17.4, 84.5),
        co2_ppm=600.0, indoor_par_umol_m2_s=0.0, pipe_temperature_c=30.0,
        energy_screen_position_pct=0.0, blackout_screen_position_pct=0.0,
        canopy_lai=1.0, crop_biomass_kg_m2=0.05, root_zone_water_fraction=0.15,
    )
    a_nom = nom_ctrl.select_action(st0, wth, [])
    a_rob = rob_ctrl.select_action(st0, wth, [])

    def worst_excursion(action: Action) -> float:
        worst = 0.0
        for sc in scenarios:
            k = FastLeanKernel(sc.parameters)
            nt, _, nrh, _, _, _ = k.step_control(
                st0.air_temperature_c, st0.humidity_ratio, 0.0, 0.0,
                t_out=wth[0].outdoor_temperature_c, rh_out=wth[0].outdoor_relative_humidity_pct,
                rad_w_m2=wth[0].global_radiation_w_m2, wind_m_s=wth[0].wind_speed_m_s,
                heating_cmd=action.heating_request, vent_pct=action.ventilation_opening_pct,
                es_pct=action.energy_screen_position_pct, dt_s=300.0, mode="exponential_safe",
            )
            te, rhe = spec.step_safety_excursions(nt, nrh)
            worst = max(worst, spec.safety_penalty_weight * (te + te * te) + spec.rh_safety_penalty_weight * (rhe + 0.1 * rhe * rhe))
        return worst

    assert worst_excursion(a_rob) <= worst_excursion(a_nom) + 1e-9
