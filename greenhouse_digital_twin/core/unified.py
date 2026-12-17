"""V1 compatibility facade for the legacy physical kernel.

This module owns composition and provenance, not physical-state mutation.  It
is intentionally thin so V1 remains a runnable frozen comparison path.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Mapping

from ..control.rule_based_controller import RuleBasedController
from ..data.contracts import ClimateComputerFeedback, ControlIntent, ObservationQueue, ObservationRecord
from ..data.schema import Disturbance, GreenhouseState
from .simulator import GreenhouseSimulator, SimulationResult, SimulatorParameters


SUPPORTED_DELAY_MINUTES = (0, 5, 10, 20, 30)


@dataclass(frozen=True)
class DelayScenario:
    """A declared timing assumption, never a claimed measured delay."""

    name: str
    delay_minutes: float | None
    source: str = "scenario_assumption"

    def available_time(self, physical_time: datetime) -> datetime | None:
        if self.delay_minutes is None:
            return None
        return physical_time + timedelta(minutes=self.delay_minutes)


@dataclass(frozen=True)
class UnifiedStepResult:
    intent: ControlIntent
    feedback: ClimateComputerFeedback
    simulation: SimulationResult
    audit: Mapping[str, object] = field(default_factory=dict)


class UnifiedGreenhouseModel:
    """Legacy unified facade backed by the V1 physical kernel.

    Kept for compatibility and frozen comparison. New typed V2 runs should use
    :class:`V2UnifiedGreenhouseModel`, which delegates to the existing V2 mode
    runners and central conservation solver.
    """

    model_status = "experimental"
    promotion_status = "hold"

    def __init__(
        self,
        parameters: SimulatorParameters = SimulatorParameters(),
        controller: RuleBasedController | None = None,
        *,
        delay_scenario: DelayScenario | None = None,
    ) -> None:
        self.simulator = GreenhouseSimulator(parameters)
        self.controller = controller or RuleBasedController()
        self.delay_scenario = delay_scenario or DelayScenario("unknown", None)

    def reset(self, state: GreenhouseState) -> GreenhouseState:
        self.controller.reset()
        return self.simulator.reset(state)

    def step(
        self,
        state: GreenhouseState,
        weather: Disturbance,
        intent: ControlIntent,
        *,
        observations: Mapping[str, ObservationRecord] | None = None,
        dt: float = 300.0,
    ) -> UnifiedStepResult:
        """Run one auditable control step through the existing V1 kernel."""

        available = self._available_observations(observations, intent.timestamp)
        action = self.controller.compute(state, weather, intent=intent, observations=available)
        simulation = self.simulator.step(state, action, weather, dt=dt)
        feedback = ClimateComputerFeedback(
            timestamp=weather.timestamp,
            values={key: value for key, value in simulation.actuator_outputs.items()},
            source="v1_kernel.realized_outputs",
            evidence_level="simulated",
        )
        return UnifiedStepResult(
            intent=intent,
            feedback=feedback,
            simulation=simulation,
            audit={
                "model_status": self.model_status,
                "promotion_status": self.promotion_status,
                "controller_role": "ClimateComputerSurrogate",
                "delay_scenario": self.delay_scenario.name,
                "available_observation_count": len(available),
                "observed_output_is_command": False,
            },
        )

    def _available_observations(
        self,
        observations: Mapping[str, ObservationRecord] | None,
        controller_time: datetime,
    ) -> dict[str, ObservationRecord]:
        if not observations:
            return {}
        queue = ObservationQueue(tuple(observations.values()))
        available = {id(record) for record in queue.available_at(controller_time)}
        return {record.variable or key: record for key, record in observations.items()
                if id(record) in available}


def delay_scenarios() -> tuple[DelayScenario, ...]:
    return tuple(DelayScenario(f"{minutes}min", minutes) for minutes in SUPPORTED_DELAY_MINUTES) + (
        DelayScenario("probabilistic", None, source="declared_distribution_required"),
    )


# Explicit name for new callers; preserve the historical public symbol above.
V1CompatibilityFacade = UnifiedGreenhouseModel
