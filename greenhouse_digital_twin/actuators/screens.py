"""Screen actuator dynamics and optical/thermal outputs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ScreenParameters:
    max_rate_pct_per_s: float = 0.25
    energy_screen_heat_loss_reduction: float = 0.35
    energy_screen_transmission_reduction: float = 0.55
    blackout_screen_transmission_reduction: float = 0.85
    efficiency: float = 1.0
    saturation_position_pct: float = 100.0


class ScreenActuator:
    def __init__(self, parameters: ScreenParameters = ScreenParameters()):
        self.parameters = parameters
        self.energy_position_pct = 0.0
        self.blackout_position_pct = 0.0

    def reset(self, energy_position_pct: float = 0.0, blackout_position_pct: float = 0.0) -> None:
        self.energy_position_pct = energy_position_pct
        self.blackout_position_pct = blackout_position_pct

    def _move(self, current: float, target: float, dt_s: float) -> float:
        saturation = max(0.0, min(100.0, self.parameters.saturation_position_pct))
        target = max(0.0, min(saturation, target))
        delta = self.parameters.max_rate_pct_per_s * max(0.0, min(1.0, self.parameters.efficiency)) * dt_s
        return current + max(-delta, min(delta, target - current))

    def step(self, energy_target_pct: float, blackout_target_pct: float, dt_s: float) -> dict[str, float]:
        self.energy_position_pct = self._move(self.energy_position_pct, energy_target_pct, dt_s)
        self.blackout_position_pct = self._move(self.blackout_position_pct, blackout_target_pct, dt_s)
        energy = self.energy_position_pct / 100.0
        blackout = self.blackout_position_pct / 100.0
        return {
            "energy_screen_position_pct": self.energy_position_pct,
            "blackout_screen_position_pct": self.blackout_position_pct,
            "transmission_fraction": max(
                0.0,
                1.0
                - self.parameters.energy_screen_transmission_reduction * energy
                - self.parameters.blackout_screen_transmission_reduction * blackout,
            ),
            "heat_loss_reduction_fraction": self.parameters.energy_screen_heat_loss_reduction * energy,
            "efficiency": max(0.0, min(1.0, self.parameters.efficiency)),
            "saturation_fraction": max(energy, blackout) / max(1e-12, self.parameters.saturation_position_pct / 100.0),
        }
