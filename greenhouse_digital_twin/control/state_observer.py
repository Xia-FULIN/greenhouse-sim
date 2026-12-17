"""Lightweight, auditable state correction layer."""

from __future__ import annotations

from dataclasses import dataclass, replace
from math import isfinite
from typing import Mapping

from ..data.schema import GreenhouseState


@dataclass(frozen=True)
class StateCorrection:
    before: GreenhouseState
    after: GreenhouseState
    corrections: dict[str, float]
    clipped_fields: tuple[str, ...] = ()


DEFAULT_MAX_CORRECTION: dict[str, float] = {
    "air_temperature_c": 2.0,
    "humidity_ratio": 0.005,
    "co2_ppm": 300.0,
    "indoor_par_umol_m2_s": 300.0,
}


class LightweightStateCorrector:
    """Blend selected predicted states toward trusted observations.

    This is intentionally not a full observer or Kalman filter.  The correction
    gain is explicit, bounded, and returned as audit data.
    """

    def __init__(
        self,
        gain: float = 0.25,
        max_correction_by_field: Mapping[str, float] | None = None,
    ):
        if not 0.0 <= gain <= 1.0:
            raise ValueError("gain must be in [0, 1]")
        limits = dict(DEFAULT_MAX_CORRECTION)
        if max_correction_by_field is not None:
            limits.update(max_correction_by_field)
        if any(not isfinite(float(limit)) or float(limit) <= 0.0 for limit in limits.values()):
            raise ValueError("maximum corrections must be finite and positive")
        self.gain = gain
        self.max_correction_by_field = limits

    def correct(
        self,
        predicted: GreenhouseState,
        observed: GreenhouseState,
        fields: tuple[str, ...] = ("air_temperature_c", "humidity_ratio", "co2_ppm", "indoor_par_umol_m2_s"),
    ) -> StateCorrection:
        values = {}
        corrections: dict[str, float] = {}
        clipped_fields: list[str] = []
        for field_name in fields:
            predicted_value = float(getattr(predicted, field_name))
            observed_value = float(getattr(observed, field_name))
            innovation = self.gain * (observed_value - predicted_value)
            limit = self.max_correction_by_field.get(field_name)
            if limit is not None:
                bounded_innovation = max(-limit, min(limit, innovation))
                if bounded_innovation != innovation:
                    clipped_fields.append(field_name)
                innovation = bounded_innovation
            corrected_value = predicted_value + innovation
            values[field_name] = corrected_value
            corrections[field_name] = innovation
        after = replace(predicted, **values)
        return StateCorrection(predicted, after, corrections, tuple(clipped_fields))
