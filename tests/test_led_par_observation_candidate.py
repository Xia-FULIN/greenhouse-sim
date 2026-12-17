import pytest

from greenhouse_digital_twin.validation.led_par_observation_candidate import (
    EffectiveLedParObservationCandidate,
    EffectiveLedParObservationParameters,
)


def test_led_par_candidate_predicts_sensor_reading_increment_only_inside_support():
    model = EffectiveLedParObservationCandidate()
    result = model.predict(
        baseline_par_without_led_umol_m2_s=12.0,
        realized_led_output_pct=50.0,
        outdoor_global_radiation_w_m2=5.0,
        blackout_position_pct=90.0,
    )
    assert result.status == "candidate_prediction"
    assert result.led_increment_umol_m2_s == pytest.approx(96.84372629336684)
    assert result.predicted_par_umol_m2_s == pytest.approx(108.84372629336684)
    assert result.parameter_source.endswith("agc_t7_led_par_blocked_prediction_20261020_r4.json#shared_slope_training_fold_summary_umol_m2_s_per_100pct")
    assert model.parameters.parameter_source_sha256 == "EBAF4B8B21077DFEE02F87C5169F08DC5E5FBC2F04AC20B218734ECEFA6CEE74"


@pytest.mark.parametrize(
    "kwargs,reason",
    [
        ({"outdoor_global_radiation_w_m2": 5.0001, "blackout_position_pct": 95.0}, "outdoor_global_radiation_above_registered_support"),
        ({"outdoor_global_radiation_w_m2": 2.0, "blackout_position_pct": 89.999}, "blackout_screen_below_registered_support"),
    ],
)
def test_led_par_candidate_fails_closed_outside_registered_support(kwargs, reason):
    model = EffectiveLedParObservationCandidate()
    result = model.predict(
        baseline_par_without_led_umol_m2_s=20.0,
        realized_led_output_pct=100.0,
        **kwargs,
    )
    assert result.status == "unsupported_domain"
    assert result.reason == reason
    assert result.predicted_par_umol_m2_s is None
    assert result.led_increment_umol_m2_s is None


def test_led_par_candidate_payload_declares_observation_only_and_no_state_or_flux_write():
    payload = EffectiveLedParObservationCandidate().parameters.configuration_payload()
    assert payload["scope"] == "observation_prediction_only; not a physical photon/heat flux"
    assert payload["physical_state_write"] is False
    assert payload["flux_bundle_write"] is False
    assert payload["promotion_status"] == "hold"
    assert "not confidence interval" in payload["slope_range_interpretation"]


def test_led_par_candidate_rejects_invalid_percentages_and_negative_baseline():
    model = EffectiveLedParObservationCandidate()
    with pytest.raises(ValueError, match="realized LED output"):
        model.predict(
            baseline_par_without_led_umol_m2_s=0.0,
            realized_led_output_pct=101.0,
            outdoor_global_radiation_w_m2=0.0,
            blackout_position_pct=100.0,
        )
    with pytest.raises(ValueError, match="baseline PAR"):
        model.predict(
            baseline_par_without_led_umol_m2_s=-0.1,
            realized_led_output_pct=0.0,
            outdoor_global_radiation_w_m2=0.0,
            blackout_position_pct=100.0,
        )


def test_led_par_candidate_cannot_be_reconfigured_as_promoted():
    with pytest.raises(ValueError, match="cannot be promoted"):
        EffectiveLedParObservationParameters(model_status="validated")
