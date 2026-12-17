"""Build runtime simulator parameters from the versioned parameter registry."""

from __future__ import annotations

from dataclasses import replace

from .parameter_registry import ParameterRegistry, default_registry
from ..actuators.led import LEDParameters
from ..actuators.base import ActuatorLimits
from ..actuators.heating import HeatingParameters
from ..actuators.ventilation import VentilationParameters
from ..actuators.screens import ScreenParameters
from ..actuators.co2 import CO2Parameters
from ..actuators.irrigation import IrrigationParameters
from ..crop.growth_state import CropGrowthParameters
from ..climate.physics import ClimateParameters
from ..core.simulator import SimulatorParameters


def simulator_parameters_from_registry(
    registry: ParameterRegistry | None = None,
) -> SimulatorParameters:
    """Construct a runtime profile without silently using diagnostic fits."""

    active = registry or default_registry()
    values = {item.name: item.value for item in active.values()}
    crop = replace(
        CropGrowthParameters(),
        maximum_biomass_growth_kg_m2_s=values["crop_maximum_biomass_growth_kg_m2_s"],
        reference_ppfd_umol_m2_s=values["crop_reference_ppfd_umol_m2_s"],
        co2_half_saturation_ppm=values["crop_co2_half_saturation_ppm"],
        specific_leaf_area_m2_kg=values["crop_specific_leaf_area_m2_kg"],
        max_lai=values["crop_max_lai"],
        maintenance_fraction_per_day=values["crop_maintenance_fraction_per_day"],
    )
    climate = replace(
        ClimateParameters(),
        thermal_capacity_j_m2_k=values["thermal_capacity_j_m2_k"],
        thermal_storage_capacity_j_m2_k=values["thermal_storage_capacity_j_m2_k"],
        air_structure_coupling_w_m2_k=values["air_structure_coupling_w_m2_k"],
        thermal_input_to_air_fraction=values["thermal_input_to_air_fraction"],
        air_density_kg_m3=values["air_density_kg_m3"],
        air_heat_capacity_j_kg_k=values["air_heat_capacity_j_kg_k"],
        latent_heat_vaporization_j_kg=values["latent_heat_vaporization_j_kg"],
        effective_air_volume_m3_m2=values["effective_air_volume_m3_m2"],
        envelope_heat_loss_w_m2_k=values["envelope_heat_loss_w_m2_k"],
        heat_emission_gain=values["heat_emission_gain"],
        cover_transmission=values["cover_transmission"],
        solar_heat_gain_fraction=values["solar_heat_gain_fraction"],
        par_from_global_radiation=values["par_from_global_radiation"],
        humidity_ventilation_gain_s_inv=values["humidity_ventilation_gain_s_inv"],
        thermal_ventilation_multiplier=values["thermal_ventilation_multiplier"],
        thermal_ventilation_gain_w_m2_k=(None if values["thermal_ventilation_gain_w_m2_k"] <= 0.0 else values["thermal_ventilation_gain_w_m2_k"]),
        crop_transpiration_coeff_kg_m2_s_pa=values["crop_transpiration_coeff_kg_m2_s_pa"],
        photosynthesis_scale_ppm_s=values["photosynthesis_scale_ppm_s"],
        canopy_extinction_coefficient=values["canopy_extinction_coefficient"],
        outdoor_pressure_pa=values["outdoor_pressure_pa"],
        screen_heat_loss_reduction=values["screen_heat_loss_reduction"],
        co2_air_capacity_kg_m2_ppm=values["co2_air_capacity_kg_m2_ppm"],
        co2_injection_scale_ppm_s=values["co2_injection_scale_ppm_s"],
        co2_ventilation_multiplier=values["co2_ventilation_multiplier"],
        co2_ventilation_gain_s_inv=(None if values["co2_ventilation_gain_s_inv"] <= 0.0 else values["co2_ventilation_gain_s_inv"]),
        co2_ventilation_opening_saturation=values["co2_ventilation_opening_saturation"],
        co2_canopy_exchange_s_inv=values["co2_canopy_exchange_s_inv"],
        unresolved_heat_flux_w_m2=values["unresolved_heat_flux_w_m2"],
        unresolved_moisture_flux_kg_m2_s=values["unresolved_moisture_flux_kg_m2_s"],
        unresolved_co2_flux_ppm_s=values["unresolved_co2_flux_ppm_s"],
        unresolved_co2_flux_par_gain_ppm_s_per_umol=values["unresolved_co2_flux_par_gain_ppm_s_per_umol"],
        unresolved_co2_flux_opening_gain_ppm_s_per_fraction=values["unresolved_co2_flux_opening_gain_ppm_s_per_fraction"],
        root_zone_drain_fraction=values["root_zone_drain_fraction"],
        root_zone_water_capacity=values["root_zone_water_capacity"],
        root_zone_effective_depth_m=values["root_zone_effective_depth_m"],
        root_zone_drainage_onset_fraction=values["root_zone_drainage_onset_fraction"],
        crop=crop,
    )
    limits = replace(
        ActuatorLimits(),
        max_heating_request=values["action_max_heating_request"],
        max_co2_injection_request=values["co2_max_injection_request"],
    )
    heating = replace(
        HeatingParameters(),
        max_heat_w_m2=values["heating_max_heat_w_m2"],
        efficiency=values["heating_efficiency"],
        time_constant_s=values["heating_time_constant_s"],
        max_request_rate_per_s=values["heating_max_request_rate_per_s"],
    )
    led = replace(
        LEDParameters(),
        max_electrical_w_m2=values["led_max_electrical_w_m2"],
        max_ppfd_umol_m2_s=values["led_max_ppfd_umol_m2_s"],
        heat_fraction=values["led_heat_fraction"],
        response_time_constant_s=values["led_response_time_constant_s"],
        efficiency=values["led_efficiency"],
        saturation_activation_pct=values["led_saturation_activation_pct"],
    )
    ventilation = replace(
        VentilationParameters(),
        max_air_changes_per_hour=values["ventilation_max_air_changes_per_hour"],
        wind_gain=values["ventilation_wind_gain"],
        buoyancy_gain=values["ventilation_buoyancy_gain"],
        max_opening_rate_pct_per_s=values["ventilation_max_opening_rate_pct_per_s"],
        response_time_constant_s=values["ventilation_response_time_constant_s"],
        efficiency=values["ventilation_efficiency"],
        saturation_gain=values["ventilation_saturation_gain"],
    )
    screens = replace(
        ScreenParameters(),
        max_rate_pct_per_s=values["screen_max_rate_pct_per_s"],
        energy_screen_heat_loss_reduction=values["screen_heat_loss_reduction"],
        energy_screen_transmission_reduction=values["energy_screen_transmission_reduction"],
        blackout_screen_transmission_reduction=values["blackout_screen_transmission_reduction"],
        efficiency=values["screen_efficiency"],
        saturation_position_pct=values["screen_saturation_position_pct"],
    )
    co2 = replace(
        CO2Parameters(),
        max_request_rate_per_s=values["co2_max_request_rate_per_s"],
        max_injection_request=values["co2_max_injection_request"],
        efficiency=values["co2_actuator_efficiency"],
        saturation_request=values["co2_actuator_saturation_request"],
    )
    irrigation = replace(
        IrrigationParameters(),
        max_flow_kg_m2_s=values["irrigation_max_flow_kg_m2_s"],
        max_duration_s=values["irrigation_max_duration_s"],
        response_time_constant_s=values["irrigation_response_time_constant_s"],
        efficiency=values["irrigation_efficiency"],
        saturation_flow_fraction=values["irrigation_saturation_flow_fraction"],
    )
    base = SimulatorParameters(
        climate=climate,
        limits=limits,
        heating=heating,
        led=led,
        ventilation=ventilation,
        screens=screens,
        co2=co2,
        irrigation=irrigation,
    )
    return replace(
        base,
        co2_dosage_to_ppm_m2_kg=values["co2_dosage_to_ppm_m2_kg"],
        co2_injection_retention_efficiency=values["co2_injection_retention_efficiency"],
        observed_pipe_heat_gain_w_m2_k=values["observed_pipe_heat_gain_w_m2_k"],
        observed_heating_energy_efficiency=values["observed_heating_energy_efficiency"],
    )
