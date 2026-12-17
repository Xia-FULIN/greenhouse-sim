"""Natural ventilation actuator structure."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class VentilationParameters:
    max_air_changes_per_hour: float = 30.0
    wind_gain: float = 0.7
    buoyancy_gain: float = 0.15
    minimum_opening_pct: float = 0.0
    max_opening_rate_pct_per_s: float = 0.0
    response_time_constant_s: float = 0.0
    efficiency: float = 1.0
    saturation_gain: float = 0.0


class VentilationActuator:
    def __init__(self, parameters: VentilationParameters = VentilationParameters()):
        self.parameters = parameters
        self.opening_pct = parameters.minimum_opening_pct

    def reset(self, opening_pct: float | None = None) -> None:
        self.opening_pct = self.parameters.minimum_opening_pct if opening_pct is None else max(
            self.parameters.minimum_opening_pct, min(100.0, opening_pct)
        )

    def _resolve_opening(self, opening_pct: float, dt_s: float) -> float:
        p = self.parameters
        target = max(p.minimum_opening_pct, min(100.0, opening_pct))
        if p.max_opening_rate_pct_per_s > 0.0:
            max_delta = p.max_opening_rate_pct_per_s * dt_s
            target = self.opening_pct + max(-max_delta, min(max_delta, target - self.opening_pct))
        if p.response_time_constant_s > 0.0:
            alpha = 1.0 - math.exp(-dt_s / p.response_time_constant_s)
            self.opening_pct += alpha * (target - self.opening_pct)
        else:
            self.opening_pct = target
        return self.opening_pct

    def _outputs_for_opening(self, opening_pct: float, wind_speed_m_s: float, indoor_c: float, outdoor_c: float) -> dict[str, float]:
        p = self.parameters
        opening = max(p.minimum_opening_pct, min(100.0, opening_pct)) / 100.0
        buoyancy = p.buoyancy_gain * math.sqrt(abs(indoor_c - outdoor_c))
        wind = p.wind_gain * max(0.0, wind_speed_m_s)
        effective_flow = max(0.0, min(1.0, p.efficiency)) / (1.0 + max(0.0, p.saturation_gain) * opening)
        ach = p.max_air_changes_per_hour * opening * max(0.0, wind + buoyancy) * effective_flow
        return {
            "opening_pct": opening * 100.0,
            "opening_fraction": opening,
            "air_changes_per_hour": ach,
            "ventilation_fraction_per_s": ach / 3600.0,
            "efficiency": max(0.0, min(1.0, p.efficiency)),
            "saturation_factor": 1.0 / (1.0 + max(0.0, p.saturation_gain) * opening),
        }

    def step(self, opening_pct: float, wind_speed_m_s: float, indoor_c: float, outdoor_c: float) -> dict[str, float]:
        return self._outputs_for_opening(self._resolve_opening(opening_pct, 1.0), wind_speed_m_s, indoor_c, outdoor_c)

    def step_with_dt(self, opening_pct: float, dt_s: float, wind_speed_m_s: float, indoor_c: float, outdoor_c: float) -> dict[str, float]:
        return self._outputs_for_opening(self._resolve_opening(opening_pct, dt_s), wind_speed_m_s, indoor_c, outdoor_c)

    def observed_output(self, opening_pct: float, wind_speed_m_s: float, indoor_c: float, outdoor_c: float) -> dict[str, float]:
        """Map a measured physical opening without command-side dynamics."""
        return self._outputs_for_opening(opening_pct, wind_speed_m_s, indoor_c, outdoor_c)
