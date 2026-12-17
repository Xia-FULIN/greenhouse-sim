"""Shared action limits and diagnostics."""

from __future__ import annotations

from dataclasses import dataclass

from ..data.schema import Action, ClippedAction


@dataclass(frozen=True)
class ActuatorLimits:
    max_heating_request: float = 1.0
    max_ventilation_opening_pct: float = 100.0
    max_energy_screen_pct: float = 100.0
    max_blackout_screen_pct: float = 100.0
    max_led_activation_pct: float = 100.0
    max_co2_injection_request: float = 1.0
    max_irrigation_duration_s: float = 900.0


def _clip(value: float, low: float, high: float, label: str, reasons: list[str]) -> float:
    clipped = min(high, max(low, value))
    if clipped != value:
        reasons.append(f"{label}:clipped")
    return clipped


def clip_action(action: Action, limits: ActuatorLimits = ActuatorLimits()) -> ClippedAction:
    reasons: list[str] = []
    applied = Action(
        heating_request=_clip(action.heating_request, 0.0, limits.max_heating_request, "heating", reasons),
        ventilation_opening_pct=_clip(action.ventilation_opening_pct, 0.0, limits.max_ventilation_opening_pct, "ventilation", reasons),
        energy_screen_position_pct=_clip(action.energy_screen_position_pct, 0.0, limits.max_energy_screen_pct, "energy_screen", reasons),
        blackout_screen_position_pct=_clip(action.blackout_screen_position_pct, 0.0, limits.max_blackout_screen_pct, "blackout_screen", reasons),
        led_activation_pct=_clip(action.led_activation_pct, 0.0, limits.max_led_activation_pct, "led", reasons),
        co2_injection_request=_clip(action.co2_injection_request, 0.0, limits.max_co2_injection_request, "co2", reasons),
        irrigation_duration_s=_clip(action.irrigation_duration_s, 0.0, limits.max_irrigation_duration_s, "irrigation", reasons),
    )
    return ClippedAction(action, applied, tuple(reasons))
