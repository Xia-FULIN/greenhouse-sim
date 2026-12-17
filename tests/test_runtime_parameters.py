from greenhouse_digital_twin.calibration.runtime_parameters import simulator_parameters_from_registry


def test_runtime_parameters_are_built_from_registry_values():
    parameters = simulator_parameters_from_registry()
    assert parameters.climate.par_from_global_radiation == 0.85
    assert parameters.led.max_ppfd_umol_m2_s == 180.0
    assert parameters.co2_dosage_to_ppm_m2_kg == 200_000.0
    assert parameters.co2_injection_retention_efficiency == 0.36
