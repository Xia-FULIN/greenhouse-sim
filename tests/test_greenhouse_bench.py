"""Automated regression & Gymnasium compliance tests for GreenhouseBench."""
from __future__ import annotations

import numpy as np
import pytest
from gymnasium.utils.env_checker import check_env

from greenhouse_digital_twin.benchmark import TASKS, list_tasks, make_env
from greenhouse_digital_twin.benchmark.baselines import IDEASChampionController, RuleBasedController


@pytest.mark.parametrize("control_mode", ["setpoint", "actuator"])
def test_gymnasium_env_checker_passes(control_mode):
    env = make_env("L1-agc4-dwarf", control_mode=control_mode, episode_days=2)
    check_env(env, skip_render_check=True)


def test_all_12_standard_tasks_step_cleanly():
    tasks = list_tasks()
    assert len(tasks) == 12
    for tid in tasks:
        env = make_env(tid, episode_days=1)
        obs, info = env.reset(seed=0)
        assert obs.shape == (16,)
        assert np.all(np.isfinite(obs))
        ctrl = RuleBasedController()
        ctrl.reset(env.task_spec)
        done = False
        while not done:
            obs, r, term, trunc, info = env.step(ctrl.act(obs, env))
            assert np.isfinite(r)
            assert np.all(np.isfinite(obs))
            done = term or trunc
        assert "kpis" in info
        assert info["kpis"]["energy_closure_err_pct"] < 0.25
        assert info["kpis"]["moisture_closure_err_pct"] < 1.00


def test_beijing_winter_double_glass_retrofit_saves_heating_energy():
    def run_heat(task_id: str) -> float:
        env = make_env(task_id, episode_days=10)
        ctrl = IDEASChampionController()
        ctrl.reset(env.task_spec)
        obs, _ = env.reset(seed=7)
        done = False
        while not done:
            obs, _, term, trunc, info = env.step(ctrl.act(obs, env))
            done = term or trunc
        return info["kpis"]["heat_kwh_m2"]

    heat_base = run_heat("L2-beijing-winter-base")
    heat_ret = run_heat("L2-beijing-winter-retrofit")
    assert heat_ret < heat_base * 0.85, f"Double-glass retrofit should cut Beijing heating: {heat_base} vs {heat_ret}"


def test_riyadh_hot_pad_fan_retrofit_cuts_heat_stress():
    def run_stress(task_id: str) -> float:
        env = make_env(task_id, episode_days=10)
        ctrl = RuleBasedController()
        ctrl.reset(env.task_spec)
        obs, _ = env.reset(seed=7)
        done = False
        while not done:
            obs, _, term, trunc, info = env.step(ctrl.act(obs, env))
            done = term or trunc
        return info["kpis"]["heat_stress_h"]

    stress_base = run_stress("L2-riyadh-hot-base")
    stress_ret = run_stress("L2-riyadh-hot-retrofit")
    assert stress_ret < stress_base * 0.70, f"Pad&Fan+ExtShade should cut Riyadh heat stress: {stress_base} vs {stress_ret}"
