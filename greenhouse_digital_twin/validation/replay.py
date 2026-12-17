"""Small deterministic replay runners for model/interface verification."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from ..control.rule_based_controller import RuleBasedController
from ..control.state_observer import LightweightStateCorrector, StateCorrection
from ..core.simulator import GreenhouseSimulator, SimulationResult
from ..data.schema import Disturbance, GreenhouseState


@dataclass(frozen=True)
class ReplayRecord:
    state: GreenhouseState
    result: SimulationResult


@dataclass(frozen=True)
class AssimilatedReplayRecord(ReplayRecord):
    correction: StateCorrection | None = None


def run_rule_closed_loop(
    initial_state: GreenhouseState,
    disturbances: Iterable[Disturbance],
    simulator: GreenhouseSimulator,
    controller: RuleBasedController,
    dt_s: float = 300.0,
) -> list[ReplayRecord]:
    """Run a bounded rule-controller loop with deterministic state chaining."""

    state = initial_state
    records: list[ReplayRecord] = []
    for disturbance in disturbances:
        action = controller.compute(state, disturbance)
        result = simulator.step(state, action, disturbance, dt=dt_s)
        records.append(ReplayRecord(state, result))
        state = result.next_state
    return records


def run_assimilated_rule_closed_loop(
    initial_state: GreenhouseState,
    disturbances: Iterable[Disturbance],
    observations: Iterable[GreenhouseState],
    simulator: GreenhouseSimulator,
    controller: RuleBasedController,
    corrector: LightweightStateCorrector,
    dt_s: float = 300.0,
) -> list[AssimilatedReplayRecord]:
    """Run closed loop and apply explicitly logged observation corrections."""

    state = initial_state
    records: list[AssimilatedReplayRecord] = []
    for disturbance, observation in zip(disturbances, observations):
        action = controller.compute(state, disturbance)
        result = simulator.step(state, action, disturbance, dt=dt_s)
        correction = corrector.correct(result.next_state, observation)
        records.append(AssimilatedReplayRecord(state, result, correction))
        state = correction.after
    return records
