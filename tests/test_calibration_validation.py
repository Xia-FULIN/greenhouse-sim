from greenhouse_digital_twin.calibration.parameter_registry import default_registry
from greenhouse_digital_twin.validation.metrics import error_metrics, max_absolute_drift


def test_default_registry_separates_shared_and_crop_parameters():
    registry = default_registry()
    scopes = {item.name: item.scope for item in registry.values()}
    assert scopes["thermal_capacity_j_m2_k"] == "shared"
    assert scopes["crop_transpiration_coeff_kg_m2_s_pa"] == "crop_by_compartment"


def test_validation_metrics_are_deterministic():
    metrics = error_metrics([1, 2, 3], [1, 3, 2])
    assert metrics["mae"] == 2 / 3
    assert round(metrics["rmse"], 6) == round((2 / 3) ** 0.5, 6)
    assert max_absolute_drift([1, 2, 3], [1, 3, 2]) == 1.0
