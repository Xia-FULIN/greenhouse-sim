"""Small deterministic validation metrics with no plotting side effects."""

from __future__ import annotations

import math
from typing import Iterable


def _paired(actual: Iterable[float], predicted: Iterable[float]) -> list[tuple[float, float]]:
    pairs = [(float(a), float(p)) for a, p in zip(actual, predicted)]
    if not pairs:
        raise ValueError("at least one paired observation is required")
    return pairs


def error_metrics(actual: Iterable[float], predicted: Iterable[float]) -> dict[str, float]:
    pairs = _paired(actual, predicted)
    errors = [p - a for a, p in pairs]
    return {
        "mae": sum(abs(error) for error in errors) / len(errors),
        "rmse": math.sqrt(sum(error * error for error in errors) / len(errors)),
        "bias": sum(errors) / len(errors),
        "max_absolute_error": max(abs(error) for error in errors),
    }


def max_absolute_drift(actual: Iterable[float], predicted: Iterable[float]) -> float:
    pairs = _paired(actual, predicted)
    baseline = pairs[0][1] - pairs[0][0]
    return max(abs((predicted_value - actual_value) - baseline) for actual_value, predicted_value in pairs)
