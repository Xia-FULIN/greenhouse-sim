from dataclasses import replace

from greenhouse_digital_twin.calibration.parameter_registry import default_registry
from greenhouse_digital_twin.calibration.runtime_parameters import simulator_parameters_from_registry


def test_registered_crop_process_parameters_reach_runtime_climate():
    registry = default_registry()
    transpiration = registry.get("crop_transpiration_coeff_kg_m2_s_pa").value * 1.1
    photosynthesis = registry.get("photosynthesis_scale_ppm_s").value * 0.9
    values = {item.name: item for item in registry.values()}
    from greenhouse_digital_twin.calibration.parameter_registry import ParameterRegistry

    altered = ParameterRegistry(
        replace(item, value=(transpiration if item.name == "crop_transpiration_coeff_kg_m2_s_pa" else photosynthesis if item.name == "photosynthesis_scale_ppm_s" else item.value))
        for item in registry.values()
    )
    runtime = simulator_parameters_from_registry(altered)
    assert runtime.climate.crop_transpiration_coeff_kg_m2_s_pa == transpiration
    assert runtime.climate.photosynthesis_scale_ppm_s == photosynthesis


def test_registered_co2_ventilation_gain_reaches_runtime_climate():
    registry = default_registry()
    from greenhouse_digital_twin.calibration.parameter_registry import ParameterRegistry

    altered = ParameterRegistry(
        replace(
            item,
            value=0.002 if item.name == "co2_ventilation_gain_s_inv" else item.value,
        )
        for item in registry.values()
    )
    runtime = simulator_parameters_from_registry(altered)
    assert runtime.climate.co2_ventilation_gain_s_inv == 0.002
