"""Simple irrigation actuator boundary for the V1 root-zone model."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class IrrigationParameters:
    max_flow_kg_m2_s: float = 1.0e-5
    max_duration_s: float = 900.0
    response_time_constant_s: float = 0.0
    efficiency: float = 1.0
    saturation_flow_fraction: float = 1.0


class IrrigationActuator:
    def __init__(self, parameters: IrrigationParameters = IrrigationParameters()):
        self.parameters = parameters
        self.cumulative_water_kg_m2 = 0.0
        self.applied_duration_s = 0.0

    def reset(self) -> None:
        self.cumulative_water_kg_m2 = 0.0
        self.applied_duration_s = 0.0

    def step(self, duration_s: float, dt_s: float) -> dict[str, float]:
        target = max(0.0, min(self.parameters.max_duration_s, duration_s))
        if self.parameters.response_time_constant_s > 0.0:
            alpha = 1.0 - math.exp(-dt_s / self.parameters.response_time_constant_s)
            self.applied_duration_s += alpha * (target - self.applied_duration_s)
        else:
            self.applied_duration_s = target
        water = (
            self.parameters.max_flow_kg_m2_s
            * max(0.0, min(1.0, self.parameters.efficiency))
            * max(0.0, min(1.0, self.parameters.saturation_flow_fraction))
            * min(dt_s, self.applied_duration_s)
        )
        self.cumulative_water_kg_m2 += water
        return {
            "water_input_kg_m2": water,
            "applied_duration_s": self.applied_duration_s,
            "cumulative_water_kg_m2": self.cumulative_water_kg_m2,
            "efficiency": max(0.0, min(1.0, self.parameters.efficiency)),
            "saturation_fraction": min(1.0, self.applied_duration_s / max(1e-12, self.parameters.max_duration_s)),
        }
