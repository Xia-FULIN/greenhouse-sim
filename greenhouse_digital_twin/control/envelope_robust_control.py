"""Simulation strategy study for robust climate control under a physical prior envelope.

IMPORTANT SCOPE BOUNDARY:
This module is a simulation-based strategy study under explicit physical prior
uncertainty bounds (``LeanPhysicalPriorEnvelope``). It does NOT claim field-
validated control, does NOT bypass the B8 production readiness gate, and keeps
``model_status="experimental"`` and ``promotion_status="hold"``.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, replace
import math
from typing import Mapping, Sequence

from ..climate.psychrometrics import relative_humidity_from_ratio
from ..core.fast_lean_kernel import FastLeanKernel
from ..core.lean_climate_core import (
    EnvelopeScenario,
    LeanPhysicalPriorEnvelope,
    generate_prior_envelope_scenarios,
)
from ..core.simulator import GreenhouseSimulator
from ..data.schema import Action, Disturbance, GreenhouseState
from .rule_based_controller import ControlTargets, RuleBasedController


RESEARCH_SCOPE = "simulation_strategy_study_under_physical_prior_envelope_not_field_validated_control"
MODEL_STATUS = "experimental"
PROMOTION_STATUS = "hold"


@dataclass(frozen=True)
class ClimateSafetySpec:
    """Comfort and safety constraints evaluated in the envelope simulation study."""

    min_temperature_c: float = 17.0
    max_temperature_c: float = 26.0
    target_temperature_c: float = 20.5
    min_relative_humidity_pct: float = 45.0
    max_relative_humidity_pct: float = 85.0
    safety_penalty_weight: float = 200.0
    rh_safety_penalty_weight: float = 12.0
    tracking_weight: float = 1.0
    heating_energy_weight: float = 0.35
    vent_effort_weight: float = 0.02

    def __post_init__(self) -> None:
        if self.min_temperature_c >= self.max_temperature_c:
            raise ValueError("min_temperature_c must be below max_temperature_c")
        if not (self.min_temperature_c <= self.target_temperature_c <= self.max_temperature_c):
            raise ValueError("target_temperature_c must lie within [min_temperature_c, max_temperature_c]")
        if self.min_relative_humidity_pct >= self.max_relative_humidity_pct:
            raise ValueError("min_relative_humidity_pct must be below max_relative_humidity_pct")

    def step_safety_excursions(self, temperature_c: float, rh_pct: float) -> tuple[float, float]:
        temp_exc = max(0.0, self.min_temperature_c - temperature_c) + max(0.0, temperature_c - self.max_temperature_c)
        rh_exc = max(0.0, self.min_relative_humidity_pct - rh_pct) + max(0.0, rh_pct - self.max_relative_humidity_pct)
        return temp_exc, rh_exc


@dataclass(frozen=True)
class EpisodeMetrics:
    strategy: str
    scenario_id: str
    steps: int
    temp_violation_rate_pct: float
    rh_violation_rate_pct: float
    any_safety_violation_rate_pct: float
    max_temp_excursion_c: float
    max_rh_excursion_pp: float
    mean_abs_temp_error_c: float
    heating_energy_mj_m2: float

    def to_dict(self) -> dict[str, object]:
        return {
            "strategy": self.strategy,
            "scenario_id": self.scenario_id,
            "steps": self.steps,
            "temp_violation_rate_pct": round(self.temp_violation_rate_pct, 2),
            "rh_violation_rate_pct": round(self.rh_violation_rate_pct, 2),
            "any_safety_violation_rate_pct": round(self.any_safety_violation_rate_pct, 2),
            "max_temp_excursion_c": round(self.max_temp_excursion_c, 3),
            "max_rh_excursion_pp": round(self.max_rh_excursion_pp, 2),
            "mean_abs_temp_error_c": round(self.mean_abs_temp_error_c, 3),
            "heating_energy_mj_m2": round(self.heating_energy_mj_m2, 4),
        }


def _default_candidate_actions() -> tuple[Action, ...]:
    """Compact physical action grid covering heating, venting, and energy-screen saving."""
    actions: list[Action] = []
    # Heating modes (windows closed; screen open or closed for heat retention)
    for heat in (0.0, 0.35, 0.70, 1.0):
        for screen in (0.0, 80.0):
            actions.append(Action(heating_request=heat, ventilation_opening_pct=0.0, energy_screen_position_pct=screen))
    # Pure ventilation modes (no heating)
    for vent in (15.0, 35.0, 65.0, 100.0):
        actions.append(Action(heating_request=0.0, ventilation_opening_pct=vent, energy_screen_position_pct=0.0))
    # Combined dehumidification modes (moderate heat + ventilation to avoid cold drop while drying)
    for heat, vent in ((0.40, 25.0), (0.75, 45.0), (1.0, 60.0)):
        actions.append(Action(heating_request=heat, ventilation_opening_pct=vent, energy_screen_position_pct=0.0))
    return tuple(actions)


def _rollout_score(
    state: GreenhouseState,
    weather_window: Sequence[Disturbance],
    action: Action,
    scenario: EnvelopeScenario,
    pending_actions: Sequence[Action],
    spec: ClimateSafetySpec,
    dt_s: float = 300.0,
    kernel: FastLeanKernel | None = None,
) -> tuple[float, float, float]:
    """Ultra-fast exact single-zone rollout using ``FastLeanKernel`` (>200x faster).

    Returns ``(safety_cost, tracking_cost, energy_cost)``.
    """
    k = kernel or FastLeanKernel(replace(scenario.parameters, internal_substep_s=100.0))
    t = state.air_temperature_c
    w = max(0.0, state.humidity_ratio)
    heat_req = state.heating_applied_request or 0.0
    old_es = state.energy_screen_position_pct
    queue: deque[Action] = deque(pending_actions)

    safety_cost = 0.0
    tracking_cost = 0.0
    energy_cost = 0.0

    for wth in weather_window:
        if scenario.control_delay_steps > 0:
            queue.append(action)
            applied = queue.popleft()
        else:
            applied = action
        t, w, rh, _, heat_req, _ = k.step_control(
            t,
            w,
            heat_req,
            old_es,
            t_out=wth.outdoor_temperature_c,
            rh_out=wth.outdoor_relative_humidity_pct,
            rad_w_m2=wth.global_radiation_w_m2,
            wind_m_s=wth.wind_speed_m_s,
            heating_cmd=applied.heating_request,
            vent_pct=applied.ventilation_opening_pct,
            es_pct=applied.energy_screen_position_pct,
            bs_pct=applied.blackout_screen_position_pct,
            led_pct=applied.led_activation_pct,
            dt_s=dt_s,
            mode="exponential_safe",
        )
        old_es = applied.energy_screen_position_pct
        t_exc, rh_exc = spec.step_safety_excursions(t, rh)
        safety_cost += spec.safety_penalty_weight * (t_exc + t_exc * t_exc) + spec.rh_safety_penalty_weight * (
            rh_exc + 0.1 * rh_exc * rh_exc
        )
        tracking_cost += spec.tracking_weight * abs(t - spec.target_temperature_c)
        energy_cost += (
            spec.heating_energy_weight * applied.heating_request
            + spec.vent_effort_weight * (applied.ventilation_opening_pct / 100.0)
        )
    return safety_cost, tracking_cost, energy_cost


class EnvelopePredictiveStrategy:
    """Receding-horizon action selector over either nominal or full prior envelope."""

    def __init__(
        self,
        *,
        name: str,
        scenarios: Sequence[EnvelopeScenario],
        spec: ClimateSafetySpec = ClimateSafetySpec(),
        horizon_steps: int = 4,
        robust_minimax: bool = True,
        candidate_actions: Sequence[Action] | None = None,
    ) -> None:
        if not scenarios:
            raise ValueError("scenarios must be non-empty")
        if horizon_steps <= 0:
            raise ValueError("horizon_steps must be positive")
        self.name = name
        self.scenarios = tuple(scenarios)
        self.spec = spec
        self.horizon_steps = horizon_steps
        self.robust_minimax = robust_minimax
        self.candidate_actions = tuple(candidate_actions) if candidate_actions else _default_candidate_actions()

    def select_action(
        self,
        state: GreenhouseState,
        weather_window: Sequence[Disturbance],
        action_history: Sequence[Action],
        dt_s: float = 300.0,
    ) -> Action:
        window = weather_window[: self.horizon_steps]
        best_action = self.candidate_actions[0]
        best_score = math.inf

        for candidate in self.candidate_actions:
            safety_costs: list[float] = []
            tracking_costs: list[float] = []
            energy_costs: list[float] = []
            for sc in self.scenarios:
                if sc.control_delay_steps > 0:
                    if len(action_history) >= sc.control_delay_steps:
                        pending = action_history[-sc.control_delay_steps :]
                    else:
                        pad = [Action()] * (sc.control_delay_steps - len(action_history))
                        pending = [*pad, *action_history]
                else:
                    pending = ()
                s_c, t_c, e_c = _rollout_score(state, window, candidate, sc, pending, self.spec, dt_s=dt_s)
                safety_costs.append(s_c)
                tracking_costs.append(t_c)
                energy_costs.append(e_c)

            mean_track = sum(tracking_costs) / len(tracking_costs)
            mean_energy = sum(energy_costs) / len(energy_costs)
            if self.robust_minimax:
                # Minimize worst-case safety violation across the entire physical prior envelope first.
                score = max(safety_costs) + 0.25 * (sum(safety_costs) / len(safety_costs)) + mean_track + mean_energy
            else:
                score = (sum(safety_costs) / len(safety_costs)) + mean_track + mean_energy

            if score < best_score:
                best_score = score
                best_action = candidate

        return best_action


def run_closed_loop_episode(
    *,
    initial_state: GreenhouseState,
    weather_sequence: Sequence[Disturbance],
    true_scenario: EnvelopeScenario,
    strategy_name: str,
    controller: RuleBasedController | EnvelopePredictiveStrategy,
    spec: ClimateSafetySpec = ClimateSafetySpec(),
    dt_s: float = 300.0,
) -> EpisodeMetrics:
    """Simulate one closed-loop episode against one true physical+delay realization."""

    sim = GreenhouseSimulator(true_scenario.simulator_parameters())
    state = replace(initial_state, canopy_lai=1.0, crop_biomass_kg_m2=0.05, root_zone_water_fraction=0.15)
    sim.reset(state)
    if isinstance(controller, RuleBasedController):
        controller.reset()

    delay = true_scenario.control_delay_steps
    queue: deque[Action] = deque(Action() for _ in range(delay))
    history: list[Action] = []
    pressure = sim.parameters.climate.outdoor_pressure_pa

    steps = len(weather_sequence)
    temp_viols = 0
    rh_viols = 0
    any_viols = 0
    max_t_exc = 0.0
    max_rh_exc = 0.0
    sum_abs_t_err = 0.0
    total_heat_j_m2 = 0.0

    for idx, wth in enumerate(weather_sequence):
        if isinstance(controller, RuleBasedController):
            commanded = controller.compute(state, wth)
        else:
            commanded = controller.select_action(state, weather_sequence[idx:], history, dt_s=dt_s)
        history.append(commanded)
        if delay > 0:
            queue.append(commanded)
            applied = queue.popleft()
        else:
            applied = commanded

        res = sim.step(state, applied, wth, dt=dt_s)
        state = res.next_state
        rh = relative_humidity_from_ratio(state.air_temperature_c, state.humidity_ratio, pressure)
        t_exc, rh_exc = spec.step_safety_excursions(state.air_temperature_c, rh)
        if t_exc > 0.0:
            temp_viols += 1
        if rh_exc > 0.0:
            rh_viols += 1
        if t_exc > 0.0 or rh_exc > 0.0:
            any_viols += 1
        max_t_exc = max(max_t_exc, t_exc)
        max_rh_exc = max(max_rh_exc, rh_exc)
        sum_abs_t_err += abs(state.air_temperature_c - spec.target_temperature_c)
        total_heat_j_m2 += float(res.diagnostics.get("heating_energy_j_m2", 0.0))

    denom = max(1, steps)
    return EpisodeMetrics(
        strategy=strategy_name,
        scenario_id=true_scenario.scenario_id,
        steps=steps,
        temp_violation_rate_pct=100.0 * temp_viols / denom,
        rh_violation_rate_pct=100.0 * rh_viols / denom,
        any_safety_violation_rate_pct=100.0 * any_viols / denom,
        max_temp_excursion_c=max_t_exc,
        max_rh_excursion_pp=max_rh_exc,
        mean_abs_temp_error_c=sum_abs_t_err / denom,
        heating_energy_mj_m2=total_heat_j_m2 / 1_000_000.0,
    )


def summarize_strategy_across_envelope(metrics: Sequence[EpisodeMetrics]) -> dict[str, object]:
    """Aggregate mean and worst-case risk across all envelope realizations."""

    if not metrics:
        raise ValueError("metrics must be non-empty")
    n = len(metrics)
    return {
        "strategy": metrics[0].strategy,
        "scenarios_evaluated": n,
        "worst_case_any_violation_rate_pct": round(max(m.any_safety_violation_rate_pct for m in metrics), 2),
        "mean_any_violation_rate_pct": round(sum(m.any_safety_violation_rate_pct for m in metrics) / n, 2),
        "worst_case_temp_violation_rate_pct": round(max(m.temp_violation_rate_pct for m in metrics), 2),
        "worst_case_rh_violation_rate_pct": round(max(m.rh_violation_rate_pct for m in metrics), 2),
        "worst_case_temp_excursion_c": round(max(m.max_temp_excursion_c for m in metrics), 3),
        "worst_case_rh_excursion_pp": round(max(m.max_rh_excursion_pp for m in metrics), 2),
        "mean_abs_temp_error_c": round(sum(m.mean_abs_temp_error_c for m in metrics) / n, 3),
        "mean_heating_energy_mj_m2": round(sum(m.heating_energy_mj_m2 for m in metrics) / n, 4),
        "research_scope": RESEARCH_SCOPE,
        "model_status": MODEL_STATUS,
        "promotion_status": PROMOTION_STATUS,
    }


def build_default_study_controllers(
    envelope: LeanPhysicalPriorEnvelope | None = None,
    spec: ClimateSafetySpec = ClimateSafetySpec(),
    horizon_steps: int = 4,
) -> Mapping[str, RuleBasedController | EnvelopePredictiveStrategy]:
    """Construct the three comparison controllers for the envelope strategy study."""

    scenarios = generate_prior_envelope_scenarios(envelope)
    nominal_only = (scenarios[0],)
    return {
        "baseline_rule": RuleBasedController(
            ControlTargets(
                heating_temperature_c=19.0,
                ventilation_temperature_c=22.5,
                max_humidity_pct=spec.max_relative_humidity_pct,
            )
        ),
        "nominal_predictive": EnvelopePredictiveStrategy(
            name="nominal_predictive",
            scenarios=nominal_only,
            spec=spec,
            horizon_steps=horizon_steps,
            robust_minimax=False,
        ),
        "envelope_robust": EnvelopePredictiveStrategy(
            name="envelope_robust",
            scenarios=scenarios,
            spec=spec,
            horizon_steps=horizon_steps,
            robust_minimax=True,
        ),
    }
