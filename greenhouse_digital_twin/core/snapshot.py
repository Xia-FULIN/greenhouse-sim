"""Serializable simulator snapshots for deterministic episode recovery."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import fields, replace
from datetime import datetime
from typing import Any, Mapping

from ..data.schema import GreenhouseState


SNAPSHOT_SCHEMA = "agc-greenhouse-simulation-snapshot-v1"


def _state_to_dict(state: GreenhouseState) -> dict[str, Any]:
    values = {field.name: getattr(state, field.name) for field in fields(state)}
    values["timestamp"] = state.timestamp.isoformat()
    values["diagnostics"] = deepcopy(dict(state.diagnostics))
    return values


def _state_from_dict(values: dict[str, Any]) -> GreenhouseState:
    payload = dict(values)
    payload["timestamp"] = datetime.fromisoformat(str(payload["timestamp"]))
    payload["diagnostics"] = dict(payload.get("diagnostics") or {})
    return GreenhouseState(**payload)


class SimulationSnapshot:
    """Complete state needed to resume a command-driven simulation.

    The climate/crop/root-zone state is kept separately from actuator
    internals.  This makes the snapshot auditable and prevents hidden
    simulator-object history from affecting a resumed episode.
    """

    schema = SNAPSHOT_SCHEMA

    def __init__(
        self,
        state: GreenhouseState,
        actuator_state: dict[str, float],
        controller_state: Mapping[str, Any] | None = None,
        observation_queue: list[Mapping[str, Any]] | None = None,
        simulation_time: datetime | None = None,
        event_queue: list[Mapping[str, Any]] | None = None,
        random_state: Mapping[str, Any] | None = None,
        runtime_config: Mapping[str, Any] | None = None,
    ):
        self.state = replace(state, diagnostics=deepcopy(dict(state.diagnostics)))
        self.actuator_state = {key: float(value) for key, value in actuator_state.items()}
        self.controller_state = deepcopy(dict(controller_state or {}))
        self.observation_queue = deepcopy([dict(item) for item in (observation_queue or [])])
        self.simulation_time = simulation_time or state.timestamp
        self.event_queue = deepcopy([dict(item) for item in (event_queue or [])])
        self.random_state = deepcopy(dict(random_state or {}))
        self.runtime_config = deepcopy(dict(runtime_config or {}))

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": self.schema,
            "state": _state_to_dict(self.state),
            "actuator_state": dict(self.actuator_state),
            "controller_state": deepcopy(self.controller_state),
            "observation_queue": deepcopy(self.observation_queue),
            "simulation_time": self.simulation_time.isoformat(),
            "event_queue": deepcopy(self.event_queue),
            "random_state": deepcopy(self.random_state),
            "runtime_config": deepcopy(self.runtime_config),
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "SimulationSnapshot":
        if payload.get("schema") != SNAPSHOT_SCHEMA:
            raise ValueError(f"unsupported snapshot schema: {payload.get('schema')!r}")
        return cls(
            _state_from_dict(dict(payload["state"])),
            dict(payload.get("actuator_state") or {}),
            controller_state=dict(payload.get("controller_state") or {}),
            observation_queue=list(payload.get("observation_queue") or []),
            simulation_time=datetime.fromisoformat(str(payload.get("simulation_time", payload["state"]["timestamp"]))),
            event_queue=list(payload.get("event_queue") or []),
            random_state=dict(payload.get("random_state") or {}),
            runtime_config=dict(payload.get("runtime_config") or {}),
        )
