"""Explicit V1 supervisory controller.

This controller is a transparent baseline, not a reconstruction of any AGC
team's private algorithm.  It converts climate targets into physical actuator
commands; the simulator remains responsible for actuator dynamics and limits.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime
from typing import Mapping

from ..data.schema import Action, Disturbance, GreenhouseState
from ..data.contracts import CONTROL_INTENT_FIELD_UNITS, ControlIntent, ObservationRecord
from ..climate.psychrometrics import humidity_deficit_g_m3


@dataclass(frozen=True)
class ControlTargets:
    heating_temperature_c: float = 19.0
    minimum_pipe_temperature_c: float | None = None
    ventilation_temperature_c: float = 22.0
    minimum_ventilation_opening_pct: float | None = None
    minimum_leeward_window_position_pct: float | None = None
    co2_target_ppm: float = 800.0
    co2_deadband_ppm: float = 50.0
    max_humidity_pct: float = 85.0
    humidity_deficit_target_g_m3: float | None = None
    led_activation_pct: float = 0.0
    energy_screen_position_pct: float = 0.0
    blackout_screen_position_pct: float = 0.0
    irrigation_duration_s: float = 0.0
    irrigation_interval_min: float | None = None
    irrigation_shot_duration_s: float = 0.0


class RuleBasedController:
    def __init__(self, targets: ControlTargets = ControlTargets()):
        self.targets = targets
        self._last_irrigation_timestamp = None

    def reset(self) -> None:
        self._last_irrigation_timestamp = None

    def snapshot_state(self) -> dict[str, str | None]:
        """Return controller memory for a composite V2-A snapshot."""
        return {
            "last_irrigation_timestamp": (
                self._last_irrigation_timestamp.isoformat()
                if self._last_irrigation_timestamp is not None
                else None
            )
        }

    def restore_state(self, payload: dict[str, str | None]) -> None:
        """Restore controller memory without changing target configuration."""
        value = payload.get("last_irrigation_timestamp")
        self._last_irrigation_timestamp = datetime.fromisoformat(value) if value else None

    def build_intent(self, timestamp: datetime, *, source: str = "rule_based_controller") -> ControlIntent:
        """Expose controller targets as an auditable high-level intent."""

        targets = self.targets
        return ControlIntent(
            timestamp=timestamp,
            # Team-written targets belong to setpoints. VIP is read-only
            # climate-computer feedback and must never become an actuator
            # target, including through legacy serialized intents.
            setpoints={
                "heating_temperature_c": targets.heating_temperature_c,
                "ventilation_temperature_c": targets.ventilation_temperature_c,
                "co2_target_ppm": targets.co2_target_ppm,
                "co2_deadband_ppm": targets.co2_deadband_ppm,
                "max_humidity_pct": targets.max_humidity_pct,
                "humidity_deficit_target_g_m3": targets.humidity_deficit_target_g_m3,
                "led_activation_pct": targets.led_activation_pct,
                "energy_screen_position_pct": targets.energy_screen_position_pct,
                "blackout_screen_position_pct": targets.blackout_screen_position_pct,
                "irrigation_duration_s": targets.irrigation_duration_s,
            },
            setpoint_units={
                "heating_temperature_c": CONTROL_INTENT_FIELD_UNITS["heating_temperature_c"],
                "ventilation_temperature_c": CONTROL_INTENT_FIELD_UNITS["ventilation_temperature_c"],
                "co2_target_ppm": CONTROL_INTENT_FIELD_UNITS["co2_target_ppm"],
                "co2_deadband_ppm": CONTROL_INTENT_FIELD_UNITS["co2_deadband_ppm"],
                "max_humidity_pct": CONTROL_INTENT_FIELD_UNITS["max_humidity_pct"],
                "humidity_deficit_target_g_m3": CONTROL_INTENT_FIELD_UNITS["humidity_deficit_target_g_m3"],
                "led_activation_pct": CONTROL_INTENT_FIELD_UNITS["led_activation_pct"],
                "energy_screen_position_pct": CONTROL_INTENT_FIELD_UNITS["energy_screen_position_pct"],
                "blackout_screen_position_pct": CONTROL_INTENT_FIELD_UNITS["blackout_screen_position_pct"],
                "irrigation_duration_s": CONTROL_INTENT_FIELD_UNITS["irrigation_duration_s"],
            },
            strategy={"controller": "rule_based", "version": "v1"},
            source=source,
        )

    def compute(
        self,
        state: GreenhouseState,
        weather: Disturbance,
        targets: ControlTargets | None = None,
        observations: Mapping[str, ObservationRecord] | None = None,
        intent: ControlIntent | None = None,
        *,
        control_time: datetime | None = None,
    ) -> Action:
        active_targets = self._targets_from_intent(intent) if intent is not None else (targets or self.targets)
        control_state = self._state_with_observations(state, observations)
        scheduler_time = control_time if control_time is not None else weather.timestamp
        if scheduler_time.tzinfo is None or scheduler_time.utcoffset() is None:
            raise ValueError("irrigation scheduler time must be timezone-aware")
        heating_request = 0.0
        ventilation_opening = 0.0
        if control_state.air_temperature_c < active_targets.heating_temperature_c:
            heating_request = min(1.0, (active_targets.heating_temperature_c - control_state.air_temperature_c) / 5.0)
        if (
            active_targets.minimum_pipe_temperature_c is not None
            and control_state.pipe_temperature_c < active_targets.minimum_pipe_temperature_c
        ):
            heating_request = max(
                heating_request,
                min(1.0, (active_targets.minimum_pipe_temperature_c - state.pipe_temperature_c) / 45.0),
            )
        if control_state.air_temperature_c > active_targets.ventilation_temperature_c:
            ventilation_opening = min(100.0, (control_state.air_temperature_c - active_targets.ventilation_temperature_c) * 25.0)
        if active_targets.minimum_ventilation_opening_pct is not None:
            ventilation_opening = max(ventilation_opening, active_targets.minimum_ventilation_opening_pct)

        co2_request = 0.0
        if control_state.co2_ppm < active_targets.co2_target_ppm - active_targets.co2_deadband_ppm:
            co2_request = min(1.0, (active_targets.co2_target_ppm - control_state.co2_ppm) / 500.0)
        humidity_too_high = control_state.diagnostics.get("relative_humidity_pct", 0.0) > active_targets.max_humidity_pct
        if active_targets.humidity_deficit_target_g_m3 is not None:
            current_deficit = humidity_deficit_g_m3(control_state.air_temperature_c, control_state.humidity_ratio)
            humidity_too_high = current_deficit < active_targets.humidity_deficit_target_g_m3
        if humidity_too_high:
            ventilation_opening = max(ventilation_opening, 25.0)

        irrigation_duration_s = max(0.0, active_targets.irrigation_duration_s)
        if (
            irrigation_duration_s <= 0.0
            and active_targets.irrigation_interval_min is not None
            and active_targets.irrigation_interval_min > 0.0
            and active_targets.irrigation_shot_duration_s > 0.0
        ):
            due = self._last_irrigation_timestamp is None or (
                scheduler_time - self._last_irrigation_timestamp
            ).total_seconds() >= active_targets.irrigation_interval_min * 60.0
            if due:
                irrigation_duration_s = active_targets.irrigation_shot_duration_s
                self._last_irrigation_timestamp = scheduler_time

        return Action(
            heating_request=heating_request,
            ventilation_opening_pct=ventilation_opening,
            energy_screen_position_pct=active_targets.energy_screen_position_pct,
            blackout_screen_position_pct=active_targets.blackout_screen_position_pct,
            led_activation_pct=active_targets.led_activation_pct,
            co2_injection_request=co2_request,
            irrigation_duration_s=irrigation_duration_s,
        )

    def _targets_from_intent(self, intent: ControlIntent) -> ControlTargets:
        """Overlay only recognized intent fields onto the configured defaults."""

        values: dict[str, object] = {}
        for key in (
            "heating_temperature_c",
            "ventilation_temperature_c",
            "co2_target_ppm",
            "co2_deadband_ppm",
            "max_humidity_pct",
            "humidity_deficit_target_g_m3",
            "led_activation_pct",
            "energy_screen_position_pct",
            "blackout_screen_position_pct",
            "irrigation_duration_s",
        ):
            if key in intent.setpoints and intent.setpoints[key] is not None:
                values[key] = intent.setpoints[key]
        return replace(self.targets, **values) if values else self.targets

    @staticmethod
    def _state_with_observations(
        state: GreenhouseState,
        observations: Mapping[str, ObservationRecord] | None,
    ) -> GreenhouseState:
        """Build a temporary controller view from explicitly available data.

        This does not write observations into physical state.  Only fields with
        a recognized variable/unit pair are admitted; all other records remain
        available for audit and future controller adapters.
        """

        if not observations:
            return state
        updates: dict[str, object] = {}
        diagnostics = dict(state.diagnostics)
        for name, record in observations.items():
            if record.value is None:
                continue
            variable = (record.variable or name).lower()
            unit = record.unit.lower()
            if variable in {"temperature", "air_temperature", "air_temperature_c"} and unit in {"degc", "°c", "c"}:
                updates["air_temperature_c"] = float(record.value)
            elif variable in {"co2", "co2_ppm", "carbon_dioxide"} and unit == "ppm":
                updates["co2_ppm"] = max(0.0, float(record.value))
            elif variable in {"humidity_ratio", "air_humidity_ratio"} and unit in {"kg/kg", "kg water/kg dry air"}:
                updates["humidity_ratio"] = max(0.0, float(record.value))
            elif variable in {"relative_humidity", "relative_humidity_pct", "rh"} and unit in {"%", "percent", "pct"}:
                diagnostics["relative_humidity_pct"] = float(record.value)
            elif variable in {"vpd", "vpd_pa"} and unit in {"pa", "pascal", "pascals"}:
                diagnostics["vpd_pa"] = max(0.0, float(record.value))
        if diagnostics != dict(state.diagnostics):
            updates["diagnostics"] = diagnostics
        return replace(state, **updates) if updates else state
