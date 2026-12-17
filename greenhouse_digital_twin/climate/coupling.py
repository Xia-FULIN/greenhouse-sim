"""Experimental cross-device coupling layer.

This layer only constructs typed fluxes. The central climate solver remains the
single owner of state updates, so adding it cannot create device-order feedback.
"""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime
from typing import Iterable, Mapping

from ..data.contracts import (
    AirTransportFlux,
    CO2MassFlux,
    FluxBundle,
    LatentHeatFlux,
    LongwaveRadiativeFlux,
    PhaseChangeCoupling,
    ResourceLedgerDelta,
    SensibleHeatFlux,
    ShortwavePhotonFlux,
    WaterMassFlux,
)


def build_coupled_flux_bundle(
    actuator: Mapping[str, float],
    *,
    timestamp: datetime,
    indoor_temperature_c: float,
    outdoor_temperature_c: float,
    air_density_kg_m3: float,
    effective_air_volume_m3_m2: float,
    air_heat_capacity_j_kg_k: float,
    indoor_humidity_ratio: float | None = None,
    outdoor_humidity_ratio: float | None = None,
    indoor_co2_ppm: float | None = None,
    outdoor_co2_ppm: float | None = None,
    co2_capacity_kg_m2_ppm: float | None = None,
    dry_air_mass_kg_m2: float | None = None,
    envelope_heat_loss_w_m2: float | None = None,
    latent_heat_vaporization_j_kg: float = 2_450_000.0,
    evidence_level: str = "simulated",
) -> FluxBundle:
    """Construct a typed, single-source coupling view from realized outputs."""
    shared_airflow_active = "shared_air_mass_flow_kg_m2_s" in actuator
    shared_air_mass_flux = max(0.0, float(actuator.get("shared_air_mass_flow_kg_m2_s", 0.0)))
    legacy_air_rate = max(0.0, float(actuator.get("ventilation_fraction_per_s", 0.0)))
    if shared_airflow_active:
        air_mass_flux = shared_air_mass_flux
        air_rate = air_mass_flux / max(air_density_kg_m3 * effective_air_volume_m3_m2, 1e-12)
    else:
        air_rate = legacy_air_rate
        air_mass_flux = air_density_kg_m3 * effective_air_volume_m3_m2 * air_rate
    air = () if air_rate == 0.0 else (AirTransportFlux(air_mass_flux, "kg dry air m-2 s-1", "floor_area", "outdoor_air", "indoor_air", "positive_to_target", "coupling.ventilation", evidence_level),)
    sensible = []
    if air_rate:
        sensible.append(SensibleHeatFlux(air_mass_flux * air_heat_capacity_j_kg_k * (outdoor_temperature_c - indoor_temperature_c), "W m-2", "floor_area", "outdoor_air", "indoor_air", "positive_to_target", "coupling.ventilation_enthalpy", evidence_level))
    structure_mode = str(actuator.get("structure_model", "disabled"))
    if structure_mode != "disabled" and "air_direct_input_w_m2" in actuator:
        sensible.append(SensibleHeatFlux(
            float(actuator["air_direct_input_w_m2"]), "W m-2", "floor_area",
            "direct_heat_boundary", "indoor_air", "positive_to_target",
            "coupling.air_direct_input", evidence_level,
        ))
    else:
        for key, source in (
            ("heat_flux_w_m2", "heating"),
            ("led_heat_flux_w_m2", "led"),
            ("solar_gain_w_m2", "solar_boundary"),
            ("heat_emission_w_m2", "radiative_boundary"),
            ("unresolved_heat_flux_w_m2", "unresolved_heat"),
        ):
            if key in actuator:
                sensible.append(SensibleHeatFlux(float(actuator[key]), "W m-2", "floor_area", source, "indoor_air", "positive_to_target", f"coupling.{key}", evidence_level))
    if structure_mode == "lumped_structure" and "structure_input_w_m2" in actuator:
        sensible.append(SensibleHeatFlux(
            float(actuator["structure_input_w_m2"]), "W m-2", "floor_area",
            "thermal_input", "thermal_structure", "positive_to_target",
            "coupling.structure_input", evidence_level,
        ))
    elif structure_mode == "multi_node_candidate":
        for key, node in (
            ("structure_input_glass_w_m2", "glass"),
            ("structure_input_top_air_w_m2", "top_air"),
            ("structure_input_canopy_w_m2", "canopy"),
            ("structure_input_floor_w_m2", "floor"),
            ("structure_input_screen_w_m2", "thermal_screen"),
        ):
            if key in actuator:
                sensible.append(SensibleHeatFlux(
                    float(actuator[key]), "W m-2", "floor_area",
                    "thermal_input", node, "positive_to_target",
                    f"coupling.{key}", evidence_level,
                ))
    if structure_mode == "lumped_structure":
        if "structure_air_heat_flux_w_m2" in actuator:
            sensible.append(SensibleHeatFlux(float(actuator["structure_air_heat_flux_w_m2"]), "W m-2", "floor_area", "thermal_structure", "indoor_air", "positive_to_target", "coupling.structure_to_air", evidence_level))
        if "structure_outdoor_loss_w_m2" in actuator:
            # A positive loss is heat leaving the structure and entering the
            # outdoor boundary.  Keep the source/target orientation consistent
            # with the ledger.
            sensible.append(SensibleHeatFlux(abs(float(actuator["structure_outdoor_loss_w_m2"])), "W m-2", "floor_area", "thermal_structure", "outdoor_air", "positive_to_target", "coupling.structure_to_outdoor", evidence_level))
    elif structure_mode == "multi_node_candidate":
        for key, source, target in (
            ("structure_flux_top_air_to_air_w_m2", "top_air", "indoor_air"),
            ("structure_flux_glass_to_air_w_m2", "glass", "indoor_air"),
            ("structure_flux_canopy_to_air_w_m2", "canopy", "indoor_air"),
            ("structure_flux_floor_to_air_w_m2", "floor", "indoor_air"),
            ("structure_flux_screen_to_air_w_m2", "thermal_screen", "indoor_air"),
            ("structure_flux_glass_to_outdoor_w_m2", "glass", "outdoor_air"),
            ("structure_flux_floor_to_outdoor_w_m2", "floor", "outdoor_air"),
        ):
            if key in actuator:
                value = float(actuator[key])
                if target == "outdoor_air":
                    value = abs(value)
                sensible.append(SensibleHeatFlux(
                    value, "W m-2", "floor_area", source, target,
                    "positive_to_target", f"coupling.{key}", evidence_level,
                ))
    longwave = []
    if envelope_heat_loss_w_m2 is not None:
        longwave.append(
            LongwaveRadiativeFlux(
                abs(float(envelope_heat_loss_w_m2)),
                "W m-2",
                "floor_area",
                "indoor_air",
                "envelope",
                "positive_to_target",
                "coupling.envelope_longwave_loss",
                evidence_level,
            )
        )
    water = []
    co2 = []
    if air_rate and indoor_humidity_ratio is not None and outdoor_humidity_ratio is not None:
        water.append(
            WaterMassFlux(
                air_mass_flux * (outdoor_humidity_ratio - indoor_humidity_ratio),
                "kg water m-2 s-1",
                "floor_area",
                "outdoor_air",
                "indoor_air",
                "positive_to_target",
                "coupling.ventilation_water",
                evidence_level,
            )
        )
    if (
        air_rate
        and indoor_co2_ppm is not None
        and outdoor_co2_ppm is not None
        and co2_capacity_kg_m2_ppm is not None
        and dry_air_mass_kg_m2 is not None
        and dry_air_mass_kg_m2 > 0.0
    ):
        co2.append(
            CO2MassFlux(
                air_mass_flux
                * (outdoor_co2_ppm - indoor_co2_ppm)
                * co2_capacity_kg_m2_ppm
                / dry_air_mass_kg_m2,
                "kg CO2 m-2 s-1",
                "floor_area",
                "outdoor_air",
                "indoor_air",
                "positive_to_target",
                "coupling.ventilation_co2",
                evidence_level,
            )
        )
    if "co2_injection_kg_m2_s" in actuator:
        co2.append(CO2MassFlux(float(actuator["co2_injection_kg_m2_s"]), "kg CO2 m-2 s-1", "floor_area", "co2_supply", "indoor_air", "positive_to_target", "coupling.co2_injection", evidence_level))
    if "co2_photosynthesis_kg_m2_s" in actuator:
        co2.append(CO2MassFlux(float(actuator["co2_photosynthesis_kg_m2_s"]), "kg CO2 m-2 s-1", "floor_area", "indoor_air", "canopy", "positive_to_target", "coupling.photosynthesis", evidence_level))
    phase_change_couplings = []
    if "transpiration_kg_m2_s" in actuator:
        water.append(WaterMassFlux(
            float(actuator["transpiration_kg_m2_s"]), "kg water m-2 s-1", "floor_area",
            "canopy", "indoor_air", "positive_to_target", "coupling.transpiration",
            evidence_level, "coupling:transpiration",
        ))
        phase_change_couplings.append(PhaseChangeCoupling(
            "coupling:transpiration", latent_heat_vaporization_j_kg,
            "coupling.transpiration", evidence_level,
            water_source_node="canopy", water_target_node="indoor_air",
            latent_heat_source_node="indoor_air", latent_heat_target_node="canopy",
        ))
    if "root_transpiration_kg_m2_s" in actuator:
        water.append(WaterMassFlux(float(actuator["root_transpiration_kg_m2_s"]), "kg water m-2 s-1", "floor_area", "root_zone", "canopy", "positive_to_target", "coupling.root_uptake", evidence_level))
    if "condensation_kg_m2_s" in actuator:
        water.append(WaterMassFlux(
            float(actuator["condensation_kg_m2_s"]), "kg water m-2 s-1", "floor_area",
            "indoor_air", "condensate", "positive_to_target", "coupling.condensation",
            evidence_level, "coupling:condensation",
        ))
        phase_change_couplings.append(PhaseChangeCoupling(
            "coupling:condensation", latent_heat_vaporization_j_kg,
            "coupling.condensation", evidence_level,
            water_source_node="indoor_air", water_target_node="condensate",
            latent_heat_source_node="condensate", latent_heat_target_node="indoor_air",
        ))
    if "irrigation_water_kg_m2_s" in actuator:
        water.append(WaterMassFlux(float(actuator["irrigation_water_kg_m2_s"]), "kg water m-2 s-1", "floor_area", "irrigation", "root_zone", "positive_to_target", "coupling.irrigation", evidence_level))
    if "root_zone_drainage_kg_m2_s" in actuator:
        water.append(WaterMassFlux(float(actuator["root_zone_drainage_kg_m2_s"]), "kg water m-2 s-1", "floor_area", "root_zone", "drainage", "positive_to_target", "coupling.root_drainage", evidence_level))
    if "root_zone_natural_drainage_kg_m2_s" in actuator:
        water.append(WaterMassFlux(float(actuator["root_zone_natural_drainage_kg_m2_s"]), "kg water m-2 s-1", "floor_area", "root_zone", "drainage", "positive_to_target", "coupling.root_natural_drainage", evidence_level))
    latent = []
    if "latent_heat_loss_w_m2" in actuator:
        latent.append(LatentHeatFlux(
            abs(float(actuator["latent_heat_loss_w_m2"])), "W m-2", "floor_area",
            "indoor_air", "canopy", "positive_to_target", "coupling.transpiration",
            evidence_level, "coupling:transpiration",
        ))
    if "condensation_heat_release_w_m2" in actuator:
        latent.append(LatentHeatFlux(
            abs(float(actuator["condensation_heat_release_w_m2"])), "W m-2", "floor_area",
            "condensate", "indoor_air", "positive_to_target", "coupling.condensation",
            evidence_level, "coupling:condensation",
        ))
    photons = []
    if "indoor_par_umol_m2_s" in actuator:
        photons.append(
            ShortwavePhotonFlux(
                float(actuator["indoor_par_umol_m2_s"]),
                "umol photon m-2 s-1",
                "floor_area",
                "solar_and_led",
                "canopy",
                "positive_to_target",
                "coupling.indoor_par",
                evidence_level,
            )
        )
    resources = []
    if "energy_j_m2" in actuator:
        resources.append(ResourceLedgerDelta("heating_energy", float(actuator["energy_j_m2"]), "J m-2", "floor_area", "heating", timestamp, evidence_level))
    if "electricity_j_m2" in actuator:
        resources.append(ResourceLedgerDelta("electricity", float(actuator["electricity_j_m2"]), "J m-2", "floor_area", "led", timestamp, evidence_level))
    return FluxBundle(
        air_transport=air,
        sensible_heat=tuple(sensible),
        latent_heat=tuple(latent),
        water_mass=tuple(water),
        co2_mass=tuple(co2),
        shortwave_photon=tuple(photons),
        longwave_radiative=tuple(longwave),
        phase_change_couplings=tuple(phase_change_couplings),
        resources=tuple(resources),
    )


def merge_flux_bundles(bundles: Iterable[FluxBundle]) -> FluxBundle:
    """Aggregate diagnostic flux records without performing a state update."""

    merged: dict[str, list[object]] = {
        "air_transport": [],
        "sensible_heat": [],
        "latent_heat": [],
        "water_mass": [],
        "co2_mass": [],
        "crop_growth": [],
        "crop_process": [],
        "shortwave_photon": [],
        "shortwave_energy": [],
        "longwave_radiative": [],
        "phase_change_couplings": [],
        "resources": [],
    }
    diagnostics: dict[str, float | str] = {}
    for bundle_index, bundle in enumerate(bundles):
        phase_id_map = {
            item.phase_change_id: f"bundle_{bundle_index}:{item.phase_change_id}"
            for item in bundle.phase_change_couplings
        }
        for key in merged:
            records = getattr(bundle, key)
            if key in {"water_mass", "latent_heat"}:
                records = tuple(
                    replace(record, phase_change_id=phase_id_map[record.phase_change_id])
                    if record.phase_change_id in phase_id_map else record
                    for record in records
                )
            elif key == "phase_change_couplings":
                records = tuple(
                    replace(item, phase_change_id=phase_id_map[item.phase_change_id])
                    for item in records
                )
            merged[key].extend(records)
        for key, value in bundle.diagnostics.items():
            diagnostics[f"bundle_{bundle_index}.{key}"] = value
    return FluxBundle(**{key: tuple(value) for key, value in merged.items()}, diagnostics=diagnostics)
