"""CO2 injection actuator with rate limiting."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CO2Parameters:
    max_request_rate_per_s: float = 1.0 / 600.0
    max_injection_request: float = 1.0
    efficiency: float = 1.0
    saturation_request: float = 1.0


class CO2Actuator:
    def __init__(self, parameters: CO2Parameters = CO2Parameters()):
        self.parameters = parameters
        self.applied_request = 0.0
        self.cumulative_request_seconds = 0.0

    def reset(self) -> None:
        self.applied_request = 0.0
        self.cumulative_request_seconds = 0.0

    def step(self, request: float, dt_s: float) -> dict[str, float]:
        target = max(0.0, min(self.parameters.max_injection_request, request))
        max_delta = self.parameters.max_request_rate_per_s * dt_s
        self.applied_request += max(-max_delta, min(max_delta, target - self.applied_request))
        self.cumulative_request_seconds += self.applied_request * dt_s
        physical_request = self.applied_request * max(0.0, min(1.0, self.parameters.efficiency))
        physical_request /= 1.0 + max(0.0, self.parameters.saturation_request - 1.0) * self.applied_request
        return {
            "applied_request": self.applied_request,
            "physical_output": physical_request,
            "cumulative_request_seconds": self.cumulative_request_seconds,
            "efficiency": max(0.0, min(1.0, self.parameters.efficiency)),
            "saturation_fraction": self.applied_request / max(1e-12, self.parameters.max_injection_request),
        }
