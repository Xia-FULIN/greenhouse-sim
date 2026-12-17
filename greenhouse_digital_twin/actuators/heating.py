"""First-order heating actuator model.

This is a transparent V1 structure, not a calibrated AGC parameter set yet.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HeatingParameters:
    max_heat_w_m2: float = 250.0
    efficiency: float = 0.95
    time_constant_s: float = 900.0
    max_request_rate_per_s: float = 1.0 / 600.0


class HeatingActuator:
    def __init__(self, parameters: HeatingParameters = HeatingParameters()):
        self.parameters = parameters
        self.pipe_temperature_c = 0.0
        self.applied_request = 0.0

    def reset(self, pipe_temperature_c: float = 0.0) -> None:
        self.pipe_temperature_c = pipe_temperature_c
        self.applied_request = 0.0

    def step(self, request: float, dt_s: float, ambient_c: float) -> dict[str, float]:
        p = self.parameters
        bounded = max(0.0, min(1.0, request))
        max_delta = p.max_request_rate_per_s * dt_s
        delta = max(-max_delta, min(max_delta, bounded - self.applied_request))
        self.applied_request += delta
        alpha = 1.0 - pow(2.718281828, -dt_s / max(1.0, p.time_constant_s))
        target_pipe = ambient_c + 45.0 * self.applied_request
        self.pipe_temperature_c += alpha * (target_pipe - self.pipe_temperature_c)
        heat = p.max_heat_w_m2 * self.applied_request * p.efficiency
        return {
            "applied_request": self.applied_request,
            "pipe_temperature_c": self.pipe_temperature_c,
            "heat_flux_w_m2": heat,
            "energy_j_m2": p.max_heat_w_m2 * self.applied_request * dt_s,
        }
