"""Experimental central state update driven only by typed physical fluxes."""

from __future__ import annotations

from dataclasses import replace
from datetime import timedelta
import math
from typing import Mapping

from ..data.contracts import FluxBundle, FluxRecord
from ..data.physical_state import PhysicalState
from ..data.schema import Disturbance, GreenhouseState
from .physics import ClimateParameters


def _net_into(node: str, records: tuple[FluxRecord, ...]) -> float:
    """Return a signed rate into ``node`` using source/target orientation."""

    return math.fsum(
        (record.value if record.target_node == node else 0.0)
        - (record.value if record.source_node == node else 0.0)
        for record in records
        if record.target_node == node or record.source_node == node
    )


def _canonical_thermal_node(node: str) -> str:
    """Map the legacy coupling label onto the V2 physical-state label."""

    return "structure" if node == "thermal_structure" else node


def _net_thermal_into(node: str, records: tuple[FluxRecord, ...]) -> float:
    """Reduce heat records while accepting the historical structure alias."""

    canonical = _canonical_thermal_node(node)
    return math.fsum(
        (record.value if _canonical_thermal_node(record.target_node) == canonical else 0.0)
        - (record.value if _canonical_thermal_node(record.source_node) == canonical else 0.0)
        for record in records
        if (
            _canonical_thermal_node(record.target_node) == canonical
            or _canonical_thermal_node(record.source_node) == canonical
        )
    )


def advance_state_from_flux_bundle(
    state: GreenhouseState,
    bundle: FluxBundle,
    *,
    dt_s: float,
    parameters: ClimateParameters,
    disturbance: Disturbance | None = None,
    thermal_capacities_j_m2_k: Mapping[str, float] | None = None,
) -> GreenhouseState:
    """Advance the explicitly modeled inventories from a typed flux bundle.

    This is an experimental central update boundary. It owns air temperature,
    air-water inventory, CO2 inventory, canopy PAR and root-zone water. When
    explicit ``thermal_capacities_j_m2_k`` are supplied, it also advances the
    represented hidden thermal nodes from the same typed heat edges; without
    those capacities, hidden-node temperature updates remain disabled rather
    than silently inventing storage. ``disturbance`` is accepted for a stable
    future signature but is not used: all state changes must come from
    ``bundle``.
    """

    del disturbance
    if dt_s <= 0.0:
        raise ValueError("dt_s must be positive")
    storage_active = parameters.thermal_storage_capacity_j_m2_k > 0.0 and state.thermal_storage_temperature_c is not None
    storage_records = tuple(
        record
        for record in bundle.sensible_heat
        if record.source_node == "thermal_storage" or record.target_node == "thermal_storage"
    )
    if storage_active and not storage_records:
        raise ValueError("typed flux update requires an explicit thermal-storage flux boundary")
    if not storage_active and storage_records:
        raise ValueError("typed flux bundle contains a thermal-storage flux but state storage is inactive")

    thermal_records = (
        *bundle.sensible_heat,
        *bundle.latent_heat,
        *bundle.shortwave_energy,
        *bundle.longwave_radiative,
    )
    net_sensible_w_m2 = _net_thermal_into("indoor_air", bundle.sensible_heat)
    net_storage_w_m2 = _net_into("thermal_storage", bundle.sensible_heat) if storage_active else 0.0
    net_latent_w_m2 = _net_thermal_into("indoor_air", bundle.latent_heat)
    net_longwave_w_m2 = _net_thermal_into("indoor_air", bundle.longwave_radiative)
    net_shortwave_energy_w_m2 = _net_thermal_into("indoor_air", bundle.shortwave_energy)
    next_temperature = state.air_temperature_c + dt_s * (
        net_sensible_w_m2 + net_latent_w_m2 + net_longwave_w_m2 + net_shortwave_energy_w_m2
    ) / max(1e-12, parameters.thermal_capacity_j_m2_k)

    physical = PhysicalState.from_legacy(
        state,
        co2_capacity_kg_m2_ppm=parameters.co2_air_capacity_kg_m2_ppm,
        dry_air_mass_kg_m2=parameters.air_density_kg_m3 * parameters.effective_air_volume_m3_m2,
        root_zone_bulk_density_kg_m3=1000.0,
        root_zone_effective_depth_m=parameters.root_zone_effective_depth_m,
    )
    next_physical = physical.advance_from_flux_bundle(bundle, dt_s)
    node_temperatures = dict(next_physical.thermal_node_temperatures_c)
    node_temperatures["indoor_air"] = next_temperature
    capacities = {
        str(name): float(value)
        for name, value in (thermal_capacities_j_m2_k or {}).items()
    }
    for name, capacity in capacities.items():
        if name == "indoor_air":
            continue
        if capacity <= 0.0:
            raise ValueError(f"thermal capacity for {name!r} must be positive")
        canonical = _canonical_thermal_node(name)
        if not any(
            _canonical_thermal_node(record.source_node) == canonical
            or _canonical_thermal_node(record.target_node) == canonical
            for record in thermal_records
        ):
            continue
        current_temperature = node_temperatures.get(canonical, state.air_temperature_c)
        node_temperatures[canonical] = current_temperature + dt_s * _net_thermal_into(canonical, thermal_records) / capacity
    if thermal_capacities_j_m2_k is not None:
        recorded_nodes = {
            _canonical_thermal_node(node)
            for record in thermal_records
            for node in (record.source_node, record.target_node)
            if _canonical_thermal_node(node) not in {"indoor_air", "outdoor_air", "thermal_storage"}
        }
        missing = {
            node for node in recorded_nodes
            if node in node_temperatures and node not in capacities
        }
        if missing:
            raise ValueError(
                "typed flux update requires explicit thermal capacity for represented hidden nodes: "
                f"{sorted(missing)}"
            )
    next_physical = replace(next_physical, air_temperature_c=next_temperature, thermal_node_temperatures_c=node_temperatures)
    next_legacy = next_physical.to_legacy(state)
    next_storage_temperature = (
        state.thermal_storage_temperature_c
        + dt_s * net_storage_w_m2 / max(1e-12, parameters.thermal_storage_capacity_j_m2_k)
        if storage_active
        else None
    )

    net_par_umol_m2_s = _net_into("canopy", bundle.shortwave_photon)
    next_par = max(0.0, net_par_umol_m2_s) if bundle.shortwave_photon else state.indoor_par_umol_m2_s
    diagnostics = {
        **dict(state.diagnostics),
        "typed_update_net_sensible_heat_w_m2": net_sensible_w_m2,
        "typed_update_net_latent_heat_w_m2": net_latent_w_m2,
        "typed_update_net_longwave_w_m2": net_longwave_w_m2,
        "typed_update_net_shortwave_energy_w_m2": net_shortwave_energy_w_m2,
        "typed_update_net_storage_heat_w_m2": net_storage_w_m2,
        "typed_update_co2_net_flux_kg_m2_s": _net_into("indoor_air", bundle.co2_mass),
        "typed_update_air_water_net_flux_kg_m2_s": _net_into("indoor_air", bundle.water_mass),
        "typed_update_root_water_net_flux_kg_m2_s": _net_into("root_zone", bundle.water_mass),
        "typed_update_source": "FluxBundle",
    }
    return replace(
        next_legacy,
        timestamp=state.timestamp + timedelta(seconds=dt_s),
        air_temperature_c=next_temperature,
        thermal_storage_temperature_c=next_storage_temperature,
        indoor_par_umol_m2_s=next_par,
        diagnostics=diagnostics,
    )
