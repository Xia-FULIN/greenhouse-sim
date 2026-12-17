"""Adapters from the V1 action/trace representation to V2-A command contracts."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Mapping

from ..actuators.base import ActuatorLimits, clip_action
from .contracts import CommandAfterConstraints, MeteredObservation, PhysicalCommand, RealizedActuatorState
from .schema import Action, ClippedAction, ObservedActuatorOutput


_ACTION_UNITS = {
    "heating_request": "1",
    "ventilation_opening_pct": "%",
    "energy_screen_position_pct": "%",
    "blackout_screen_position_pct": "%",
    "led_activation_pct": "%",
    "co2_injection_request": "1",
    "irrigation_duration_s": "s",
}


def _action_values(action: Action) -> dict[str, float]:
    return {
        "heating_request": float(action.heating_request),
        "ventilation_opening_pct": float(action.ventilation_opening_pct),
        "energy_screen_position_pct": float(action.energy_screen_position_pct),
        "blackout_screen_position_pct": float(action.blackout_screen_position_pct),
        "led_activation_pct": float(action.led_activation_pct),
        "co2_injection_request": float(action.co2_injection_request),
        "irrigation_duration_s": float(action.irrigation_duration_s),
    }


def action_to_physical_command(
    action: Action,
    timestamp: datetime,
    *,
    source: str = "controller",
) -> PhysicalCommand:
    return PhysicalCommand(timestamp, _action_values(action), dict(_ACTION_UNITS), source)


def action_to_command_after_constraints(
    action: Action,
    timestamp: datetime,
    *,
    limits: ActuatorLimits = ActuatorLimits(),
    source: str = "controller",
) -> CommandAfterConstraints:
    clipped: ClippedAction = clip_action(action, limits)
    return CommandAfterConstraints(
        timestamp,
        action_to_physical_command(action, timestamp, source=source),
        action_to_physical_command(clipped.applied, timestamp, source="constraint_layer"),
        clipped.reasons,
        (),
    )


_REALIZED_UNITS = {
    "heating": ("1", "heating_applied_request"),
    "ventilation": ("%", "ventilation_opening_pct"),
    "energy_screen": ("%", "energy_screen_position_pct"),
    "blackout_screen": ("%", "blackout_screen_position_pct"),
    "led": ("%", "led_activation_pct"),
    "co2": ("1", "co2_applied_request"),
    "irrigation": ("s", "irrigation_applied_duration_s"),
}


def actuator_trace_to_realized_states(
    trace: tuple[Mapping[str, Any], ...] | list[Mapping[str, Any]],
    timestamp: datetime,
    *,
    source: str = "simulator.actuator",
    evidence_level: str = "simulated",
) -> tuple[RealizedActuatorState, ...]:
    """Convert the last state of each actuator and accumulate resources."""

    if not trace:
        return ()
    last = trace[-1]
    actuator_payload = last.get("actuators", {})
    resource_totals: dict[str, dict[str, float]] = {}
    for item in trace:
        for name, payload in dict(item.get("actuators", {})).items():
            resource_totals.setdefault(name, {})
            key = name + "_resource"
            resource_totals[name][key] = resource_totals[name].get(key, 0.0) + float(payload.get("resource_increment", 0.0) or 0.0)

    result: list[RealizedActuatorState] = []
    for name, (unit, _state_key) in _REALIZED_UNITS.items():
        payload = dict(actuator_payload.get(name, {}))
        if "state_after" not in payload:
            continue
        value = float(payload["state_after"])
        result.append(
            RealizedActuatorState(
                name,
                timestamp,
                value,
                unit,
                source,
                evidence_level,
                "realized",
                saturated=False,
                rate_limited=bool(payload.get("internal_rate_limited", False)),
                interlocked=False,
                resource_delta=dict(resource_totals.get(name, {})),
                diagnostics={
                    "raw_request": payload.get("raw_request"),
                    "applied_command": payload.get("applied_command"),
                    "physical_output": payload.get("physical_output"),
                    "state_before": payload.get("state_before"),
                },
            )
        )
    return tuple(result)


def observed_output_to_realized_states(
    output: ObservedActuatorOutput,
    *,
    source: str = "agc.observed_output",
    include_directional_window_states: bool = False,
) -> tuple[RealizedActuatorState, ...]:
    """Represent measured outputs without treating them as commands.

    V1 callers retain one aggregate ventilation state by default. V2 audit and
    diagnostic callers may opt into separate leeward/windward states while
    retaining the aggregate compatibility state.
    """

    values: list[tuple[str, float | None, str, dict[str, Any], str]] = [
        ("heating_pipe", output.heating_pipe_temperature_c, "degC", {}, "realized_observation"),
        (
            "ventilation",
            None
            if output.ventilation_opening_lee_pct is None and output.ventilation_opening_wind_pct is None
            else (float(output.ventilation_opening_lee_pct or 0.0) + float(output.ventilation_opening_wind_pct or 0.0)) / (int(output.ventilation_opening_lee_pct is not None) + int(output.ventilation_opening_wind_pct is not None)),
            "%",
            {"lee_opening_pct": output.ventilation_opening_lee_pct, "wind_opening_pct": output.ventilation_opening_wind_pct, "aggregation": "mean_for_v1_compatibility"},
            "realized_observation",
        ),
        ("energy_screen", output.energy_screen_position_pct, "%", {}, "realized_observation"),
        ("blackout_screen", output.blackout_screen_position_pct, "%", {}, "realized_observation"),
        ("led", output.led_activation_pct, "%", {}, "realized_observation"),
        (
            "co2",
            output.co2_actuation_state,
            "1",
            {"semantic_kind": "physical_output", "source_channel": "co2_actuation_state"},
            "realized_observation",
        ),
        (
            "irrigation",
            output.irrigation_duration_s,
            "s",
            {
                "semantic_kind": "metered_interval",
                "source_channel": "water_flow_duration",
                "not_a_command": True,
            },
            "metered_observation",
        ),
    ]
    if include_directional_window_states:
        values[1:1] = [
            ("ventilation_lee", output.ventilation_opening_lee_pct, "%", {}, "realized_observation"),
            ("ventilation_wind", output.ventilation_opening_wind_pct, "%", {}, "realized_observation"),
        ]
    return tuple(
        RealizedActuatorState(
            name,
            output.timestamp,
            float(value),
            unit,
            source,
            "measured",
            state_kind,
            diagnostics=diagnostics,
        )
        for name, value, unit, diagnostics, state_kind in values
        if value is not None
    )


def observed_output_to_v2_physical_states(
    output: ObservedActuatorOutput,
    *,
    source: str = "agc.observed_output",
) -> tuple[RealizedActuatorState, ...]:
    """Map only instantaneous measured device outputs into V2 actuator states.

    Metered interval/cumulative channels (CO2 dose, irrigation duration, energy,
    drainage) are deliberately excluded. Pipe temperature remains a sensor
    observation rather than being mislabeled as an actuator position.
    """
    values = (
        ("roof_leeward_opening_pct", output.ventilation_opening_lee_pct, "%", "physical_output"),
        ("roof_windward_opening_pct", output.ventilation_opening_wind_pct, "%", "physical_output"),
        ("energy_screen_position_pct", output.energy_screen_position_pct, "%", "physical_output"),
        ("blackout_screen_position_pct", output.blackout_screen_position_pct, "%", "physical_output"),
        ("led_activation_pct", output.led_activation_pct, "%", "physical_output"),
        ("heating_pipe", output.heating_pipe_temperature_c, "degC", "realized_observation"),
    )
    return tuple(
        RealizedActuatorState(
            actuator=name,
            timestamp=output.timestamp,
            value=float(value),
            unit=unit,
            source=source,
            evidence_level="measured",
            state_kind=state_kind,
            available_time=output.available_time,
        )
        for name, value, unit, state_kind in values
        if value is not None
    )


def observed_output_to_metered_observations(
    output: ObservedActuatorOutput,
    *,
    interval_start: datetime | None = None,
    interval_end: datetime | None = None,
    physical_times_by_variable: Mapping[str, datetime | None] | None = None,
    sample_times_by_variable: Mapping[str, datetime | None] | None = None,
    available_times_by_variable: Mapping[str, datetime | None] | None = None,
    co2_dosage_semantic_kind: str | None = None,
    irrigation_duration_semantic_kind: str | None = None,
    drainage_semantic_kind: str | None = None,
    source: str = "agc.observed_output",
    evidence_level: str = "measured_semantics_pending",
) -> tuple[MeteredObservation, ...]:
    """Normalize published resource channels without inventing their grain.

    The AGC adapter exposes raw channels whose interval/cumulative meanings are
    not all settled.  For ambiguous channels the caller must provide the
    semantic kind explicitly; omission fails closed instead of silently
    treating a duration or dosage as a command or an interval meter.
    """

    result: list[MeteredObservation] = []
    physical_times_by_variable = physical_times_by_variable or {}
    sample_times_by_variable = sample_times_by_variable or {}
    available_times_by_variable = available_times_by_variable or {}

    def _time_metadata(variable: str) -> dict[str, datetime | None]:
        return {
            "physical_time": physical_times_by_variable.get(variable),
            # The published row timestamp is the sample-time fallback. It is
            # not interpreted as the physical or controller-availability time.
            "sample_time": sample_times_by_variable.get(variable, output.timestamp),
            "available_time": available_times_by_variable.get(variable),
        }

    if output.co2_dosage_minutes_cumulative is not None:
        result.append(
            MeteredObservation(
                variable="co2_dosing_minutes",
                value=float(output.co2_dosage_minutes_cumulative),
                unit="minute",
                timestamp=output.timestamp,
                semantic_kind="metered_cumulative",
                interval_start=interval_start,
                interval_end=interval_end,
                boundary_convention="source_timestamp_cumulative_reading",
                source=source,
                evidence_level=evidence_level,
                **_time_metadata("co2_dosing_minutes"),
            )
        )

    def _require_kind(value: str | None, field_name: str) -> str:
        if value not in {"metered_interval", "metered_cumulative"}:
            raise ValueError(
                f"{field_name} requires explicit metered_interval or metered_cumulative semantics"
            )
        return value

    if output.co2_dosage_kg_m2 is not None:
        kind = _require_kind(co2_dosage_semantic_kind, "co2_dosage_kg_m2")
        result.append(
            MeteredObservation(
                variable="co2_dosage_kg_m2",
                value=float(output.co2_dosage_kg_m2),
                unit="kg/m2",
                timestamp=output.timestamp,
                semantic_kind=kind,
                interval_start=interval_start,
                interval_end=interval_end,
                boundary_convention="caller_declared_source_boundary",
                source=source,
                evidence_level=evidence_level,
                **_time_metadata("co2_dosage_kg_m2"),
            )
        )

    if output.irrigation_duration_s is not None:
        kind = _require_kind(irrigation_duration_semantic_kind, "irrigation_duration_s")
        result.append(
            MeteredObservation(
                variable="irrigation_duration_observed",
                value=float(output.irrigation_duration_s),
                unit="s",
                timestamp=output.timestamp,
                semantic_kind=kind,
                interval_start=interval_start,
                interval_end=interval_end,
                boundary_convention="caller_declared_source_boundary",
                source=source,
                evidence_level=evidence_level,
                **_time_metadata("irrigation_duration_observed"),
            )
        )

    if output.drainage_volume_l_m2 is not None:
        kind = _require_kind(drainage_semantic_kind, "drainage_volume_l_m2")
        result.append(
            MeteredObservation(
                variable="drainage_volume_l_m2",
                value=float(output.drainage_volume_l_m2),
                unit="L/m2",
                timestamp=output.timestamp,
                semantic_kind=kind,
                interval_start=interval_start,
                interval_end=interval_end,
                boundary_convention="caller_declared_source_boundary",
                source=source,
                evidence_level=evidence_level,
                **_time_metadata("drainage_volume_l_m2"),
            )
        )

    return tuple(result)
