"""Domain-limited LED contribution to the observed PAR channel.

This is a sensor-plane prediction adjustment only. It does not emit photon or
heat flux, update PhysicalState, or replace the physical LED action model.
Callers must provide a baseline PAR prediction that excludes the LED term.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping


_EVIDENCE_SOURCE = (
    "docs/results/agc_t7_led_par_blocked_prediction_20261020_r4.json"
    "#shared_slope_training_fold_summary_umol_m2_s_per_100pct"
)
_EVIDENCE_SOURCE_SHA256 = "EBAF4B8B21077DFEE02F87C5169F08DC5E5FBC2F04AC20B218734ECEFA6CEE74"


@dataclass(frozen=True)
class EffectiveLedParObservationParameters:
    """Fixed, explicitly non-calibrated sensitivity values from blocked folds."""

    slope_umol_m2_s_per_100pct: float = 193.68745258673368
    training_fold_slope_min: float = 192.86064108537406
    training_fold_slope_max: float = 194.2322951556783
    max_outdoor_global_radiation_w_m2: float = 5.0
    min_blackout_position_pct: float = 90.0
    parameter_source: str = _EVIDENCE_SOURCE
    parameter_source_sha256: str = _EVIDENCE_SOURCE_SHA256
    evidence_level: str = "retrospective_week_blocked_effective_sensor_relation_not_physical_efficiency"
    model_status: str = "experimental"
    promotion_status: str = "hold"

    def __post_init__(self) -> None:
        values = (
            self.slope_umol_m2_s_per_100pct,
            self.training_fold_slope_min,
            self.training_fold_slope_max,
            self.max_outdoor_global_radiation_w_m2,
            self.min_blackout_position_pct,
        )
        if any(not math.isfinite(value) for value in values):
            raise ValueError("LED→PAR candidate parameters must be finite")
        if self.slope_umol_m2_s_per_100pct < 0.0:
            raise ValueError("LED→PAR slope must be non-negative")
        if not 0.0 <= self.training_fold_slope_min <= self.training_fold_slope_max:
            raise ValueError("training-fold slope sensitivity bounds are invalid")
        if not self.training_fold_slope_min <= self.slope_umol_m2_s_per_100pct <= self.training_fold_slope_max:
            raise ValueError("central slope must lie within the recorded training-fold sensitivity range")
        if self.max_outdoor_global_radiation_w_m2 < 0.0:
            raise ValueError("outdoor radiation support limit must be non-negative")
        if not 0.0 <= self.min_blackout_position_pct <= 100.0:
            raise ValueError("minimum blackout position must be within [0, 100]")
        if not self.parameter_source or not self.parameter_source_sha256 or not self.evidence_level:
            raise ValueError("LED→PAR candidate requires explicit evidence provenance")
        if self.model_status != "experimental" or self.promotion_status != "hold":
            raise ValueError("this data-derived candidate cannot be promoted by configuration")

    def configuration_payload(self) -> Mapping[str, object]:
        return {
            "model": "effective_led_to_par_sensor_adjustment_v1",
            "scope": "observation_prediction_only; not a physical photon/heat flux",
            "baseline_contract": "input PAR prediction must exclude LED contribution and already represent other modeled conditions",
            "slope_umol_m2_s_per_100pct": self.slope_umol_m2_s_per_100pct,
            "training_fold_slope_sensitivity_range": [self.training_fold_slope_min, self.training_fold_slope_max],
            "domain": {
                "outdoor_global_radiation_w_m2_max_inclusive": self.max_outdoor_global_radiation_w_m2,
                "blackout_position_pct_min_inclusive": self.min_blackout_position_pct,
            },
            "parameter_source": self.parameter_source,
            "parameter_source_sha256": self.parameter_source_sha256,
            "evidence_level": self.evidence_level,
            "calibration_status": "not_AGC_calibrated; OOF training-fold median used only as a fixed candidate sensitivity value",
            "slope_range_interpretation": "overlapping training-fold coefficient sensitivity; not confidence interval",
            "model_status": self.model_status,
            "promotion_status": self.promotion_status,
            "physical_state_write": False,
            "flux_bundle_write": False,
        }


@dataclass(frozen=True)
class EffectiveLedParObservationPrediction:
    status: str
    predicted_par_umol_m2_s: float | None
    led_increment_umol_m2_s: float | None
    baseline_par_without_led_umol_m2_s: float
    reason: str | None
    parameter_source: str
    evidence_level: str


class EffectiveLedParObservationCandidate:
    """Apply a fixed observed-LED slope only inside its registered support domain."""

    model_id = "effective_led_to_par_sensor_adjustment_v1"

    def __init__(self, parameters: EffectiveLedParObservationParameters | None = None):
        self.parameters = parameters or EffectiveLedParObservationParameters()

    def predict(
        self,
        *,
        baseline_par_without_led_umol_m2_s: float,
        realized_led_output_pct: float,
        outdoor_global_radiation_w_m2: float,
        blackout_position_pct: float,
    ) -> EffectiveLedParObservationPrediction:
        values = {
            "baseline_par_without_led_umol_m2_s": baseline_par_without_led_umol_m2_s,
            "realized_led_output_pct": realized_led_output_pct,
            "outdoor_global_radiation_w_m2": outdoor_global_radiation_w_m2,
            "blackout_position_pct": blackout_position_pct,
        }
        for name, value in values.items():
            if not math.isfinite(value):
                raise ValueError(f"{name} must be finite")
        if baseline_par_without_led_umol_m2_s < 0.0:
            raise ValueError("baseline PAR prediction must be non-negative")
        if not 0.0 <= realized_led_output_pct <= 100.0:
            raise ValueError("realized LED output must be within [0, 100] percent")
        if outdoor_global_radiation_w_m2 < 0.0:
            raise ValueError("outdoor global radiation must be non-negative")
        if not 0.0 <= blackout_position_pct <= 100.0:
            raise ValueError("blackout position must be within [0, 100] percent")

        p = self.parameters
        if outdoor_global_radiation_w_m2 > p.max_outdoor_global_radiation_w_m2:
            status, reason = "unsupported_domain", "outdoor_global_radiation_above_registered_support"
        elif blackout_position_pct < p.min_blackout_position_pct:
            status, reason = "unsupported_domain", "blackout_screen_below_registered_support"
        else:
            status, reason = "candidate_prediction", None
        if reason is not None:
            return EffectiveLedParObservationPrediction(
                status, None, None, baseline_par_without_led_umol_m2_s, reason,
                p.parameter_source, p.evidence_level,
            )

        increment = p.slope_umol_m2_s_per_100pct * realized_led_output_pct / 100.0
        return EffectiveLedParObservationPrediction(
            status="candidate_prediction",
            predicted_par_umol_m2_s=baseline_par_without_led_umol_m2_s + increment,
            led_increment_umol_m2_s=increment,
            baseline_par_without_led_umol_m2_s=baseline_par_without_led_umol_m2_s,
            reason=None,
            parameter_source=p.parameter_source,
            evidence_level=p.evidence_level,
        )
