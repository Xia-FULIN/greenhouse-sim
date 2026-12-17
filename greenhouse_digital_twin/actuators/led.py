"""LED actuator mapping electrical command to light and heat."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class LEDParameters:
    max_electrical_w_m2: float = 200.0
    # Shared initial estimate from the AGC measured PAR/activation audit.
    # Final LED calibration must still account for sensor placement and
    # daylight interaction.
    max_ppfd_umol_m2_s: float = 180.0
    heat_fraction: float = 0.35
    response_time_constant_s: float = 0.0
    efficiency: float = 1.0
    saturation_activation_pct: float = 100.0


class LEDActuator:
    def __init__(self, parameters: LEDParameters = LEDParameters()):
        self.parameters = parameters
        self.activation_pct = 0.0

    def reset(self, activation_pct: float = 0.0) -> None:
        self.activation_pct = max(0.0, min(100.0, activation_pct))

    def _resolve_activation(self, activation_pct: float, dt_s: float) -> float:
        target = max(0.0, min(self.parameters.saturation_activation_pct, activation_pct))
        if self.parameters.response_time_constant_s > 0.0:
            alpha = 1.0 - math.exp(-dt_s / self.parameters.response_time_constant_s)
            self.activation_pct += alpha * (target - self.activation_pct)
        else:
            self.activation_pct = target
        return self.activation_pct

    def outputs_from_activation(self, activation_pct: float, dt_s: float) -> dict[str, float]:
        activation = max(0.0, min(self.parameters.saturation_activation_pct, activation_pct)) / 100.0
        efficiency = max(0.0, min(1.0, self.parameters.efficiency))
        electrical = self.parameters.max_electrical_w_m2 * activation
        heat = electrical * self.parameters.heat_fraction
        non_heat = electrical - heat
        return {
            "activation_pct": activation * 100.0,
            "ppfd_umol_m2_s": self.parameters.max_ppfd_umol_m2_s * activation * efficiency,
            "heat_flux_w_m2": heat,
            # Do not call this photon energy: AGC has no spectral evidence to
            # identify that conversion. Keep the non-heat channel explicit in
            # the V2-A energy ledger instead of silently discarding it.
            "non_heat_power_w_m2": non_heat,
            "electrical_power_w_m2": electrical,
            "energy_partition_residual_w_m2": electrical - heat - non_heat,
            "electricity_j_m2": electrical * dt_s,
            "efficiency": efficiency,
            "saturation_fraction": activation / max(1e-12, self.parameters.saturation_activation_pct / 100.0),
        }

    def step(self, activation_pct: float, dt_s: float) -> dict[str, float]:
        return self.outputs_from_activation(self._resolve_activation(activation_pct, dt_s), dt_s)
