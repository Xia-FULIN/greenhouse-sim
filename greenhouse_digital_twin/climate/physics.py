"""Transparent V1 greenhouse balance equations.

The defaults are engineering placeholders and are intentionally not presented
as calibrated AGC parameters.  Calibration replaces them through the parameter
registry after the balance tests pass.
"""

from __future__ import annotations

from dataclasses import dataclass

from .psychrometrics import humidity_ratio_from_rh, relative_humidity_from_ratio, vpd_pa
from ..data.schema import GreenhouseState, Disturbance
from ..crop.growth_state import CropGrowthParameters, canopy_absorbed_ppfd_umol_m2_s, update_crop_state
from .structure_models import StructureModelParameters, STRUCTURE_DISABLED, structure_step


@dataclass(frozen=True)
class ClimateParameters:
    air_density_kg_m3: float = 1.2
    air_heat_capacity_j_kg_k: float = 1005.0
    latent_heat_vaporization_j_kg: float = 2_450_000.0
    effective_air_volume_m3_m2: float = 3.0
    thermal_capacity_j_m2_k: float = 12_000_000.0
    # Optional second thermal node for the structure/crop/pipe thermal store.
    # A zero capacity or zero coupling retains the V1 single-node equation.
    thermal_storage_capacity_j_m2_k: float = 0.0
    air_structure_coupling_w_m2_k: float = 0.0
    thermal_input_to_air_fraction: float = 1.0
    envelope_heat_loss_w_m2_k: float = 2.5
    # Gain applied to the signed AGC pyrgeometer heat-emission flux.
    heat_emission_gain: float = 1.0
    cover_transmission: float = 0.72
    solar_heat_gain_fraction: float | None = None
    screen_heat_loss_reduction: float = 0.35
    # Initial shared estimate from the AGC PAR audit: observed PAR is roughly
    # 0.6 umol m-2 s-1 per W m-2 of outdoor global radiation before explicit
    # screen effects.  This is an auditable initialization, not a final fit.
    par_from_global_radiation: float = 0.85
    outdoor_pressure_pa: float = 101_325.0
    crop_transpiration_coeff_kg_m2_s_pa: float = 1.2e-10
    co2_air_capacity_kg_m2_ppm: float = 0.0000018
    co2_injection_scale_ppm_s: float = 0.12
    photosynthesis_scale_ppm_s: float = 0.0006
    canopy_extinction_coefficient: float = 0.7
    # If unset, humidity/CO2 use the physical ventilation exchange fraction.
    # An explicit effective gain can be used during calibration because
    # measured window position does not uniquely identify airflow.
    humidity_ventilation_gain_s_inv: float | None = None
    thermal_ventilation_multiplier: float = 1.0
    thermal_ventilation_gain_w_m2_k: float | None = None
    co2_ventilation_gain_s_inv: float | None = None
    co2_ventilation_multiplier: float = 1.0
    # Optional effective-mixing saturation: positive values reduce the CO2
    # exchange fraction at large opening fractions without changing thermal
    # or humidity ventilation.  Zero disables the diagnostic candidate.
    co2_ventilation_opening_saturation: float = 0.0
    # Optional canopy-zone CO2 node. Zero retains the single well-mixed node.
    co2_canopy_exchange_s_inv: float = 0.0
    # Optional lumped unresolved-flux candidate.  Defaults remain zero; these
    # terms are only for explicit train/holdout diagnosis and are not a hidden
    # state correction or an accepted physical source.
    unresolved_heat_flux_w_m2: float = 0.0
    unresolved_moisture_flux_kg_m2_s: float = 0.0
    unresolved_co2_flux_ppm_s: float = 0.0
    unresolved_co2_flux_par_gain_ppm_s_per_umol: float = 0.0
    unresolved_co2_flux_opening_gain_ppm_s_per_fraction: float = 0.0
    root_zone_drain_fraction: float = 0.25
    root_zone_water_capacity: float = 0.30
    # Volumetric root-zone state to mass-per-floor-area flux conversion.
    # Provisional structural prior; not identified from AGC in V1.
    root_zone_effective_depth_m: float = 0.20
    # Gravity drainage starts above this provisional volumetric threshold.
    root_zone_drainage_onset_fraction: float = 0.20
    crop: CropGrowthParameters = CropGrowthParameters()


def outdoor_humidity_ratio(disturbance: Disturbance, parameters: ClimateParameters) -> float:
    return humidity_ratio_from_rh(
        disturbance.outdoor_temperature_c,
        disturbance.outdoor_relative_humidity_pct,
        parameters.outdoor_pressure_pa,
    )


def crop_transpiration_kg_m2_s(state: GreenhouseState, parameters: ClimateParameters) -> float:
    lai = max(0.0, state.canopy_lai or 0.0)
    water_stress = 1.0
    if state.root_zone_water_fraction is not None:
        water_stress = max(0.0, min(1.0, state.root_zone_water_fraction / max(1e-9, parameters.root_zone_water_capacity)))
    return parameters.crop_transpiration_coeff_kg_m2_s_pa * lai * water_stress * vpd_pa(
        state.air_temperature_c,
        state.humidity_ratio,
        parameters.outdoor_pressure_pa,
    )


def update_climate_state(
    state: GreenhouseState,
    disturbance: Disturbance,
    actuator: dict[str, float],
    dt_s: float,
    parameters: ClimateParameters,
    structure_parameters: StructureModelParameters | None = None,
) -> tuple[GreenhouseState, dict[str, float]]:
    """Advance one internal substep using explicit balances."""

    t = state.air_temperature_c
    w = max(0.0, state.humidity_ratio)
    co2 = max(0.0, state.co2_ppm)
    outdoor_w = outdoor_humidity_ratio(disturbance, parameters)
    dry_air_mass_kg_m2 = max(
        1e-9,
        parameters.air_density_kg_m3 * parameters.effective_air_volume_m3_m2,
    )
    # Presence selects the candidate model; a valid zero flow is not the same
    # as a missing candidate result.  In particular, never reactivate the
    # independent V1 ventilation gains when a configured shared-flow model
    # returns exactly zero.
    shared_airflow_active = "shared_air_mass_flow_kg_m2_s" in actuator
    shared_air_mass_flow = max(0.0, actuator.get("shared_air_mass_flow_kg_m2_s", 0.0))
    if shared_airflow_active:
        ventilation_fraction = shared_air_mass_flow / max(
            1e-12, parameters.air_density_kg_m3 * parameters.effective_air_volume_m3_m2
        )
    else:
        ventilation_fraction = max(0.0, actuator.get("ventilation_fraction_per_s", 0.0))
    opening_fraction = max(0.0, min(1.0, actuator.get("opening_fraction", actuator.get("opening_pct", 0.0) / 100.0)))
    humidity_ventilation_fraction = ventilation_fraction
    if not shared_airflow_active and parameters.humidity_ventilation_gain_s_inv is not None:
        humidity_ventilation_fraction = max(0.0, parameters.humidity_ventilation_gain_s_inv * opening_fraction)
    co2_ventilation_fraction = ventilation_fraction
    if not shared_airflow_active:
        co2_ventilation_fraction *= max(0.0, parameters.co2_ventilation_multiplier)
    if not shared_airflow_active and parameters.co2_ventilation_gain_s_inv is not None:
        co2_ventilation_fraction = max(0.0, parameters.co2_ventilation_gain_s_inv * opening_fraction)
    if not shared_airflow_active and parameters.co2_ventilation_opening_saturation > 0.0:
        co2_ventilation_fraction /= 1.0 + parameters.co2_ventilation_opening_saturation * opening_fraction
    structure_parameters = structure_parameters or StructureModelParameters()
    candidate_structure = structure_parameters.mode != STRUCTURE_DISABLED
    storage_capacity = max(0.0, parameters.thermal_storage_capacity_j_m2_k)
    coupling = max(0.0, parameters.air_structure_coupling_w_m2_k)
    two_node = not candidate_structure and storage_capacity > 0.0 and coupling > 0.0
    storage_t = t if state.thermal_storage_temperature_c is None else state.thermal_storage_temperature_c
    envelope_loss = parameters.envelope_heat_loss_w_m2_k * (
        (storage_t if two_node else t) - disturbance.outdoor_temperature_c
    )
    screen_position = max(0.0, min(100.0, state.energy_screen_position_pct)) / 100.0
    effective_loss = envelope_loss * (1.0 - parameters.screen_heat_loss_reduction * screen_position)
    solar = actuator.get(
        "solar_gain_w_m2",
        (parameters.cover_transmission if parameters.solar_heat_gain_fraction is None else parameters.solar_heat_gain_fraction)
        * max(0.0, disturbance.global_radiation_w_m2),
    )
    led_heat = actuator.get("led_heat_flux_w_m2", 0.0)
    heating = actuator.get("heat_flux_w_m2", 0.0)
    total_input = solar + led_heat + heating + parameters.unresolved_heat_flux_w_m2
    measured_heat_emission = disturbance.heat_emission_w_m2
    if measured_heat_emission is not None:
        total_input += parameters.heat_emission_gain * measured_heat_emission
    structure_result = structure_step(
        state,
        disturbance,
        heat_input_w_m2=heating + led_heat,
        solar_input_w_m2=solar,
        dt_s=dt_s,
        parameters=structure_parameters,
    )
    if candidate_structure:
        effective_loss = 0.0
        air_structure_heat = structure_result.air_heat_flux_w_m2
        air_direct_input = total_input - structure_result.structure_input_w_m2
    else:
        air_structure_heat = 0.0
        air_direct_input = total_input
    if not shared_airflow_active and parameters.thermal_ventilation_gain_w_m2_k is not None:
        # Effective sensible exchange identified from the observed opening and
        # wind channels.  This is an explicit alternative mapping, not an
        # additional hidden heat source.
        thermal_exchange_coefficient = (
            max(0.0, parameters.thermal_ventilation_gain_w_m2_k)
            * opening_fraction
            * (1.0 + max(0.0, disturbance.wind_speed_m_s))
        )
    else:
        thermal_exchange_coefficient = (
            parameters.air_density_kg_m3
            * parameters.air_heat_capacity_j_kg_k
            * parameters.effective_air_volume_m3_m2
            * ventilation_fraction
            * max(0.0, parameters.thermal_ventilation_multiplier)
        )
    ventilation_heat = thermal_exchange_coefficient * (t - disturbance.outdoor_temperature_c)
    transpiration = max(0.0, crop_transpiration_kg_m2_s(state, parameters))
    root_water = state.root_zone_water_fraction
    root_zone_drainage = 0.0
    natural_drainage = 0.0
    root_zone_unmet_demand = 0.0
    root_zone_water_balance_residual = 0.0
    root_zone_storage_kg_m2 = 0.0
    root_zone_storage_capacity_kg_m2 = 0.0
    if root_water is not None:
        storage_per_fraction_kg_m2 = 1000.0 * max(1e-9, parameters.root_zone_effective_depth_m)
        capacity_fraction = max(0.0, parameters.root_zone_water_capacity)
        root_zone_storage_capacity_kg_m2 = storage_per_fraction_kg_m2 * capacity_fraction
        previous_storage_kg_m2 = max(0.0, root_water) * storage_per_fraction_kg_m2
        irrigation = max(0.0, actuator.get("irrigation_water_kg_m2", 0.0))
        onset = storage_per_fraction_kg_m2 * max(
            0.0, min(capacity_fraction, parameters.root_zone_drainage_onset_fraction)
        )
        drainable = max(0.0, previous_storage_kg_m2 - onset)
        # The gravity term is based on opening storage and cannot draw the
        # root zone below the drainage onset, even for a large substep.
        drain_fraction = min(1.0, max(0.0, parameters.root_zone_drain_fraction) * dt_s / 86_400.0)
        natural_drainage = drainable * drain_fraction
        available_kg_m2 = previous_storage_kg_m2 + irrigation - natural_drainage

        # Crop demand still uses opening root-zone stress. Use the realized
        # withdrawal (including current irrigation as available supply) for
        # both the root-zone ledger and the air's moisture and heat balances.
        demand_kg_m2 = transpiration * dt_s
        realized_kg_m2 = min(demand_kg_m2, available_kg_m2)
        root_zone_unmet_demand = demand_kg_m2 - realized_kg_m2
        transpiration = realized_kg_m2 / dt_s

        remaining_kg_m2 = available_kg_m2 - realized_kg_m2
        root_zone_drainage = max(0.0, remaining_kg_m2 - root_zone_storage_capacity_kg_m2)
        root_zone_storage_kg_m2 = min(remaining_kg_m2, root_zone_storage_capacity_kg_m2)
        root_water = root_zone_storage_kg_m2 / storage_per_fraction_kg_m2
        root_zone_water_balance_residual = (
            root_zone_storage_kg_m2 - previous_storage_kg_m2
            - (irrigation - natural_drainage - realized_kg_m2 - root_zone_drainage)
        ) / dt_s

    latent_heat_loss = transpiration * max(0.0, parameters.latent_heat_vaporization_j_kg)
    if candidate_structure:
        next_t = t + dt_s * (
            air_direct_input + air_structure_heat - ventilation_heat - latent_heat_loss
        ) / max(1e-9, parameters.thermal_capacity_j_m2_k)
        next_storage_t = None
    elif two_node:
        air_input = total_input * max(0.0, min(1.0, parameters.thermal_input_to_air_fraction))
        storage_input = total_input - air_input
        coupling_flux = coupling * (storage_t - t)
        dtemp_dt = (air_input + coupling_flux - ventilation_heat - latent_heat_loss) / max(1e-9, parameters.thermal_capacity_j_m2_k)
        dstorage_dt = (storage_input - coupling_flux - effective_loss) / storage_capacity
        next_t = t + dt_s * dtemp_dt
        next_storage_t = storage_t + dt_s * dstorage_dt
    else:
        dtemp_dt = (total_input - effective_loss - ventilation_heat - latent_heat_loss) / parameters.thermal_capacity_j_m2_k
        next_t = t + dt_s * dtemp_dt
        next_storage_t = None

    # Transpiration is a water-mass flux per floor area, while humidity ratio
    # is kg water per kg dry air.  Convert through the modeled dry-air mass
    # before adding it to the humidity-ratio derivative.
    transpiration_humidity_ratio_rate = transpiration / dry_air_mass_kg_m2
    dw_dt = (
        humidity_ventilation_fraction * (outdoor_w - w)
        + transpiration_humidity_ratio_rate
        + parameters.unresolved_moisture_flux_kg_m2_s / dry_air_mass_kg_m2
    )
    raw_next_w = max(0.0, w + dt_s * dw_dt)
    # Condensation removes water from the air but releases the same latent
    # energy back to the air node.  Iterate the saturation calculation because
    # that heat release slightly raises saturation humidity.
    condensation_heat_release = 0.0
    condensed_ratio = 0.0
    for _ in range(20):
        saturation_w = humidity_ratio_from_rh(next_t, 100.0, parameters.outdoor_pressure_pa)
        condensed_ratio = max(0.0, raw_next_w - saturation_w)
        condensation_flux = condensed_ratio * dry_air_mass_kg_m2 / max(1e-9, dt_s)
        condensation_heat_release = condensation_flux * max(0.0, parameters.latent_heat_vaporization_j_kg)
        next_t = (
            t
            + dt_s
            * (
                (
                    (
                        air_direct_input - effective_loss
                        if candidate_structure or not two_node
                        else total_input * max(0.0, min(1.0, parameters.thermal_input_to_air_fraction))
                    )
                    + (coupling * (storage_t - t) if two_node else 0.0)
                    + (air_structure_heat if candidate_structure else 0.0)
                    - ventilation_heat
                    - latent_heat_loss
                    + condensation_heat_release
                )
                / max(1e-9, parameters.thermal_capacity_j_m2_k)
            )
        )
    saturation_w = humidity_ratio_from_rh(next_t, 100.0, parameters.outdoor_pressure_pa)
    condensed_ratio = max(0.0, raw_next_w - saturation_w)
    condensation_flux = condensed_ratio * dry_air_mass_kg_m2 / max(1e-9, dt_s)
    condensation_heat_release = condensation_flux * max(0.0, parameters.latent_heat_vaporization_j_kg)
    next_w = raw_next_w - condensed_ratio
    effective_dw_dt = dw_dt - condensed_ratio / max(1e-9, dt_s)

    # The mass-flux path is authoritative for observed gas dosing.  Keep the
    # ppm/s and normalized-request paths for command-side backward
    # compatibility, but make the air-capacity conversion explicit whenever
    # a physical CO2 mass flux is supplied.
    co2_injection_mass_flux = max(0.0, actuator.get("co2_injection_kg_m2_s", 0.0))
    if "co2_injection_kg_m2_s" in actuator:
        injection = co2_injection_mass_flux / max(1e-12, parameters.co2_air_capacity_kg_m2_ppm)
    else:
        injection = actuator.get(
            "co2_injection_ppm_s",
            actuator.get("co2_injection_request", 0.0) * parameters.co2_injection_scale_ppm_s,
        )
    incident_par = max(0.0, actuator.get("indoor_par_umol_m2_s", 0.0))
    absorbed_par = canopy_absorbed_ppfd_umol_m2_s(
        incident_par, state.canopy_lai, parameters.canopy_extinction_coefficient
    )
    canopy_co2 = max(0.0, state.co2_canopy_ppm if state.co2_canopy_ppm is not None else co2)
    photosynthesis = (
        parameters.photosynthesis_scale_ppm_s
        * absorbed_par
        * max(0.0, canopy_co2 / 400.0)
    )
    co2_vent_loss = co2_ventilation_fraction * (co2 - disturbance.outdoor_co2_ppm)
    co2_exchange = max(0.0, parameters.co2_canopy_exchange_s_inv) * (canopy_co2 - co2)
    two_node_co2 = parameters.co2_canopy_exchange_s_inv > 0.0
    unresolved_co2_flux = (
        parameters.unresolved_co2_flux_ppm_s
        + parameters.unresolved_co2_flux_par_gain_ppm_s_per_umol * absorbed_par
        + parameters.unresolved_co2_flux_opening_gain_ppm_s_per_fraction * opening_fraction
    )
    dco2_dt = (
        injection
        - co2_vent_loss
        + (co2_exchange if two_node_co2 else 0.0)
        - (0.0 if two_node_co2 else photosynthesis)
        + unresolved_co2_flux
    )
    dcanopy_co2_dt = -photosynthesis - co2_exchange if two_node_co2 else 0.0
    next_co2 = max(0.0, co2 + dt_s * dco2_dt)
    next_canopy_co2 = max(0.0, canopy_co2 + dt_s * dcanopy_co2_dt) if two_node_co2 else None

    next_biomass, next_lai, crop_diagnostics = update_crop_state(
        state.crop_biomass_kg_m2,
        state.canopy_lai,
        absorbed_par,
        next_co2,
        dt_s,
        parameters.crop,
    )

    next_state = GreenhouseState(
        timestamp=state.timestamp,
        air_temperature_c=next_t,
        humidity_ratio=next_w,
        co2_ppm=next_co2,
        indoor_par_umol_m2_s=max(0.0, actuator.get("indoor_par_umol_m2_s", 0.0)),
        pipe_temperature_c=actuator.get("pipe_temperature_c", state.pipe_temperature_c),
        thermal_storage_temperature_c=next_storage_t,
        energy_screen_position_pct=actuator.get("energy_screen_position_pct", state.energy_screen_position_pct),
        blackout_screen_position_pct=actuator.get("blackout_screen_position_pct", state.blackout_screen_position_pct),
        root_zone_water_fraction=root_water,
        canopy_lai=next_lai,
        crop_biomass_kg_m2=next_biomass,
        co2_canopy_ppm=next_canopy_co2,
        structure_temperature_c=structure_result.next_temperatures_c.get("structure_temperature_c", state.structure_temperature_c),
        glass_temperature_c=structure_result.next_temperatures_c.get("glass_temperature_c", state.glass_temperature_c),
        top_air_temperature_c=structure_result.next_temperatures_c.get("top_air_temperature_c", state.top_air_temperature_c),
        canopy_temperature_c=structure_result.next_temperatures_c.get("canopy_temperature_c", state.canopy_temperature_c),
        floor_temperature_c=structure_result.next_temperatures_c.get("floor_temperature_c", state.floor_temperature_c),
        thermal_screen_temperature_c=structure_result.next_temperatures_c.get("thermal_screen_temperature_c", state.thermal_screen_temperature_c),
        diagnostics={
            "envelope_heat_loss_w_m2": effective_loss,
            "heat_emission_w_m2": (
                0.0 if measured_heat_emission is None else parameters.heat_emission_gain * measured_heat_emission
            ),
            "thermal_two_node_enabled": 1.0 if two_node else 0.0,
            "thermal_storage_temperature_c": next_storage_t if next_storage_t is not None else t,
            "thermal_storage_coupling_w_m2_k": coupling_flux if two_node else 0.0,
            "ventilation_heat_loss_w_m2": ventilation_heat,
            "humidity_ventilation_fraction_per_s": humidity_ventilation_fraction,
            "co2_ventilation_fraction_per_s": co2_ventilation_fraction,
            "shared_air_mass_flow_kg_m2_s": shared_air_mass_flow,
            "shared_airflow_enabled": 1.0 if shared_airflow_active else 0.0,
            "model_status": "experimental",
            "promotion_status": "hold",
            **{key: float(value) for key, value in structure_result.diagnostics.items() if isinstance(value, (int, float))},
            "structure_model": str(structure_result.diagnostics.get("structure_model", STRUCTURE_DISABLED)),
            "transpiration_kg_m2_s": transpiration,
            "latent_heat_loss_w_m2": latent_heat_loss,
            "condensation_heat_release_w_m2": condensation_heat_release,
            "unresolved_heat_flux_w_m2": parameters.unresolved_heat_flux_w_m2,
            "unresolved_moisture_flux_kg_m2_s": parameters.unresolved_moisture_flux_kg_m2_s,
            "unresolved_co2_flux_ppm_s": parameters.unresolved_co2_flux_ppm_s,
            "unresolved_co2_flux_conditioned_ppm_s": unresolved_co2_flux,
            "dry_air_mass_kg_m2": dry_air_mass_kg_m2,
            "transpiration_humidity_ratio_rate_s_inv": transpiration_humidity_ratio_rate,
            "condensation_kg_m2_s": condensation_flux,
            "root_zone_water_stress_factor": (
                1.0
                if state.root_zone_water_fraction is None
                else max(0.0, min(1.0, state.root_zone_water_fraction / max(1e-9, parameters.root_zone_water_capacity)))
            ),
            "irrigation_water_kg_m2": max(0.0, actuator.get("irrigation_water_kg_m2", 0.0)),
            "photosynthesis_co2_ppm_s": photosynthesis,
            "co2_canopy_ppm": next_canopy_co2 if next_canopy_co2 is not None else canopy_co2,
            "co2_canopy_exchange_ppm_s": co2_exchange if two_node_co2 else 0.0,
            "co2_two_node_enabled": 1.0 if two_node_co2 else 0.0,
            "incident_par_umol_m2_s": incident_par,
            "canopy_absorbed_par_umol_m2_s": absorbed_par,
            "canopy_light_absorption_fraction": absorbed_par / incident_par if incident_par > 0.0 else 0.0,
            "root_zone_drainage_kg_m2": root_zone_drainage,
            "root_zone_natural_drainage_kg_m2": natural_drainage,
            "root_zone_unmet_demand_kg_m2": root_zone_unmet_demand,
            "root_zone_storage_kg_m2": root_zone_storage_kg_m2,
            "root_zone_storage_capacity_kg_m2": root_zone_storage_capacity_kg_m2,
            "root_zone_effective_depth_m": parameters.root_zone_effective_depth_m,
            "root_zone_drainage_onset_fraction": parameters.root_zone_drainage_onset_fraction,
            "root_zone_water_balance_residual_kg_m2_s": root_zone_water_balance_residual,
            "relative_humidity_pct": relative_humidity_from_ratio(next_t, next_w, parameters.outdoor_pressure_pa),
            "vpd_pa": vpd_pa(next_t, next_w, parameters.outdoor_pressure_pa),
            "energy_balance_residual_w_m2": (
                (
                    parameters.thermal_capacity_j_m2_k * (next_t - t)
                    + (storage_capacity * (next_storage_t - storage_t) if two_node else 0.0)
                ) / dt_s
                - (
                    (air_direct_input + air_structure_heat if candidate_structure else total_input)
                    - (0.0 if candidate_structure else effective_loss)
                    - ventilation_heat - latent_heat_loss + condensation_heat_release
                )
            ),
            "water_balance_residual_kg_m2_s": (next_w - w) / dt_s - effective_dw_dt,
            "co2_balance_residual_ppm_s": (next_co2 - co2) / dt_s - dco2_dt,
            "co2_canopy_balance_residual_ppm_s": (
                (next_canopy_co2 - canopy_co2) / dt_s - dcanopy_co2_dt
                if two_node_co2
                else 0.0
            ),
            **crop_diagnostics,
        },
    )
    return next_state, {
        "solar_gain_w_m2": solar,
        "heat_input_w_m2": heating + led_heat,
        "ventilation_heat_loss_w_m2": ventilation_heat,
        "heat_emission_w_m2": (
            0.0 if measured_heat_emission is None else parameters.heat_emission_gain * measured_heat_emission
        ),
        "thermal_two_node_enabled": 1.0 if two_node else 0.0,
        "thermal_storage_temperature_c": next_storage_t if next_storage_t is not None else t,
        "humidity_ventilation_fraction_per_s": humidity_ventilation_fraction,
        "co2_ventilation_fraction_per_s": co2_ventilation_fraction,
        "shared_air_mass_flow_kg_m2_s": shared_air_mass_flow,
        "shared_airflow_enabled": 1.0 if shared_airflow_active else 0.0,
        "model_status": "experimental",
        "promotion_status": "hold",
        "structure_model": str(structure_result.diagnostics.get("structure_model", STRUCTURE_DISABLED)),
        "structure_air_heat_flux_w_m2": structure_result.air_heat_flux_w_m2,
        "structure_outdoor_loss_w_m2": structure_result.outdoor_loss_w_m2,
        "structure_input_w_m2": structure_result.structure_input_w_m2,
        "air_direct_input_w_m2": structure_result.air_direct_input_w_m2,
        **{
            f"structure_flux_{name}_w_m2": float(value)
            for name, value in structure_result.node_fluxes_w_m2.items()
        },
        "transpiration_kg_m2_s": transpiration,
        "latent_heat_loss_w_m2": latent_heat_loss,
        "condensation_heat_release_w_m2": condensation_heat_release,
        "condensation_kg_m2_s": condensation_flux,
        "unresolved_heat_flux_w_m2": parameters.unresolved_heat_flux_w_m2,
        "unresolved_moisture_flux_kg_m2_s": parameters.unresolved_moisture_flux_kg_m2_s,
        "unresolved_co2_flux_ppm_s": parameters.unresolved_co2_flux_ppm_s,
        "unresolved_co2_flux_conditioned_ppm_s": unresolved_co2_flux,
        "co2_injection_ppm_s": injection,
        "co2_injection_kg_m2_s": co2_injection_mass_flux,
        "co2_photosynthesis_ppm_s": photosynthesis,
        "co2_canopy_ppm": next_canopy_co2 if next_canopy_co2 is not None else canopy_co2,
        "co2_canopy_exchange_ppm_s": co2_exchange if two_node_co2 else 0.0,
        "co2_two_node_enabled": 1.0 if two_node_co2 else 0.0,
        "incident_par_umol_m2_s": incident_par,
        "canopy_absorbed_par_umol_m2_s": absorbed_par,
        "canopy_light_absorption_fraction": absorbed_par / incident_par if incident_par > 0.0 else 0.0,
        "root_zone_drainage_kg_m2": root_zone_drainage,
        "root_zone_natural_drainage_kg_m2": natural_drainage,
        "irrigation_water_kg_m2": max(0.0, actuator.get("irrigation_water_kg_m2", 0.0)),
        "root_zone_unmet_demand_kg_m2": root_zone_unmet_demand,
        "root_zone_storage_kg_m2": root_zone_storage_kg_m2,
        "root_zone_storage_capacity_kg_m2": root_zone_storage_capacity_kg_m2,
        "root_zone_effective_depth_m": parameters.root_zone_effective_depth_m,
        "root_zone_drainage_onset_fraction": parameters.root_zone_drainage_onset_fraction,
        "root_zone_water_balance_residual_kg_m2_s": root_zone_water_balance_residual,
        "energy_balance_residual_w_m2": next_state.diagnostics["energy_balance_residual_w_m2"],
        "water_balance_residual_kg_m2_s": next_state.diagnostics["water_balance_residual_kg_m2_s"],
        "co2_balance_residual_ppm_s": next_state.diagnostics["co2_balance_residual_ppm_s"],
        "co2_canopy_balance_residual_ppm_s": next_state.diagnostics["co2_canopy_balance_residual_ppm_s"],
        **{key: float(value) for key, value in structure_result.diagnostics.items() if isinstance(value, (int, float))},
    }
