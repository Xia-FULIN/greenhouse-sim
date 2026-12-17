"""Canonical physical-state view for the V2-A migration path."""

from __future__ import annotations

from dataclasses import dataclass, field, fields, replace
from datetime import datetime, timedelta
import math
from typing import Any, Mapping

from .contracts import FluxBundle
from .inventory_state import InventoryState
from .schema import GreenhouseState
from .._immutable import freeze_json_value, thaw_json_value


@dataclass(frozen=True)
class PhysicalState:
    """State whose primary gas and water fields are conserved inventories.

    Concentration, humidity ratio and volumetric root-water fraction remain
    derived compatibility views when converted back to ``GreenhouseState``.
    Geometry and conversion constants are supplied by the caller rather than
    hidden inside this state object.
    """

    timestamp: datetime
    air_temperature_c: float
    indoor_par_umol_m2_s: float
    inventories: InventoryState
    pipe_temperature_c: float | None = None
    # V1 compatibility payload only. V2 must explicitly map it into a
    # topology-owned thermal_node_temperatures_c entry before integration.
    thermal_storage_temperature_c: float | None = None
    canopy_lai: float | None = None
    crop_biomass_kg_m2: float | None = None
    crop_carbohydrate_buffer_mg_m2: float | None = None
    crop_carbohydrate_fruit_mg_m2: float | None = None
    crop_carbohydrate_leaf_mg_m2: float | None = None
    crop_carbohydrate_stem_mg_m2: float | None = None
    crop_temperature_sum_c_day: float | None = None
    crop_temperature_mean_24h_c: float | None = None
    crop_harvested_ch2o_kg_m2: float | None = None
    diagnostics: dict[str, Any] | None = None
    thermal_node_temperatures_c: Mapping[str, float] = field(default_factory=dict)
    dry_air_mass_by_node_kg_m2: Mapping[str, float] = field(default_factory=dict)
    air_water_mass_by_node_kg_m2: Mapping[str, float] = field(default_factory=dict)
    co2_mass_by_node_kg_m2: Mapping[str, float] = field(default_factory=dict)
    surface_water_mass_by_node_kg_m2: Mapping[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.timestamp, datetime):
            raise TypeError("PhysicalState timestamp must be a datetime")
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("PhysicalState timestamp must be timezone-aware")
        if not math.isfinite(self.air_temperature_c):
            raise ValueError("physical air temperature must be finite")
        if not math.isfinite(self.indoor_par_umol_m2_s) or self.indoor_par_umol_m2_s < 0.0:
            raise ValueError("physical PAR must be finite and non-negative")
        if not isinstance(self.inventories, InventoryState):
            raise TypeError("physical state inventories must be an InventoryState")
        for field_name in (
            "pipe_temperature_c",
            "thermal_storage_temperature_c",
            "canopy_lai",
            "crop_biomass_kg_m2",
        ):
            value = getattr(self, field_name)
            if value is not None and not math.isfinite(float(value)):
                raise ValueError(f"{field_name} must be finite when known")
        for field_name in ("canopy_lai", "crop_biomass_kg_m2"):
            value = getattr(self, field_name)
            if value is not None and value < 0.0:
                raise ValueError(f"{field_name} must be non-negative")
        for field_name in (
            "thermal_node_temperatures_c",
            "dry_air_mass_by_node_kg_m2",
            "air_water_mass_by_node_kg_m2",
            "co2_mass_by_node_kg_m2",
            "surface_water_mass_by_node_kg_m2",
        ):
            values = getattr(self, field_name)
            if any(not math.isfinite(float(value)) for value in values.values()):
                raise ValueError(f"{field_name} values must be finite")
        for field_name in (
            "dry_air_mass_by_node_kg_m2",
            "air_water_mass_by_node_kg_m2",
            "co2_mass_by_node_kg_m2",
            "surface_water_mass_by_node_kg_m2",
        ):
            if any(float(value) < 0.0 for value in getattr(self, field_name).values()):
                raise ValueError(f"{field_name} values must be non-negative")
        for field_name in (
            "crop_carbohydrate_buffer_mg_m2", "crop_carbohydrate_fruit_mg_m2",
            "crop_carbohydrate_leaf_mg_m2", "crop_carbohydrate_stem_mg_m2",
            "crop_temperature_sum_c_day", "crop_temperature_mean_24h_c",
            "crop_harvested_ch2o_kg_m2",
        ):
            value = getattr(self, field_name)
            if value is not None and not math.isfinite(float(value)):
                raise ValueError(f"{field_name} must be finite when known")
            if (field_name.startswith("crop_carbohydrate_") or field_name == "crop_harvested_ch2o_kg_m2") and value is not None and value < 0:
                raise ValueError(f"{field_name} must be non-negative")
        if self.thermal_node_temperatures_c.get("indoor_air", self.air_temperature_c) != self.air_temperature_c:
            raise ValueError("thermal_node_temperatures_c['indoor_air'] must match air_temperature_c")
        pipe_node_temperature = self.thermal_node_temperatures_c.get("pipe")
        if (
            pipe_node_temperature is not None
            and self.pipe_temperature_c is not None
            and pipe_node_temperature != self.pipe_temperature_c
        ):
            raise ValueError(
                "thermal_node_temperatures_c['pipe'] must match pipe_temperature_c "
                "when both are set"
            )
        # A frozen dataclass does not make nested dictionaries immutable. These
        # maps are part of the authoritative state and must not be mutable
        # between solver steps or after a snapshot has been taken.
        for field_name in (
            "diagnostics",
            "thermal_node_temperatures_c",
            "dry_air_mass_by_node_kg_m2",
            "air_water_mass_by_node_kg_m2",
            "co2_mass_by_node_kg_m2",
            "surface_water_mass_by_node_kg_m2",
        ):
            value = getattr(self, field_name)
            if value is not None:
                object.__setattr__(self, field_name, freeze_json_value(value))

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> "PhysicalState":
        """Restore the complete authoritative state from its JSON representation."""

        values = dict(payload)
        timestamp = values.get("timestamp")
        if isinstance(timestamp, str):
            values["timestamp"] = datetime.fromisoformat(timestamp)
        if not isinstance(values.get("timestamp"), datetime):
            raise ValueError("physical state payload requires an ISO timestamp")
        inventories = values.get("inventories")
        if isinstance(inventories, Mapping):
            values["inventories"] = InventoryState(**dict(inventories))
        if not isinstance(values.get("inventories"), InventoryState):
            raise ValueError("physical state payload requires explicit inventories")
        for field_name in (
            "diagnostics",
            "thermal_node_temperatures_c",
            "dry_air_mass_by_node_kg_m2",
            "air_water_mass_by_node_kg_m2",
            "co2_mass_by_node_kg_m2",
            "surface_water_mass_by_node_kg_m2",
        ):
            if values.get(field_name) is None and field_name == "diagnostics":
                continue
            values[field_name] = dict(values.get(field_name) or {})
        allowed = {item.name for item in fields(cls)}
        unknown = set(values) - allowed
        if unknown:
            raise ValueError(f"physical state payload has unknown fields: {sorted(unknown)}")
        return cls(**values)

    @classmethod
    def from_legacy(
        cls,
        state: GreenhouseState,
        *,
        co2_capacity_kg_m2_ppm: float,
        dry_air_mass_kg_m2: float,
        root_zone_bulk_density_kg_m3: float | None = None,
        root_zone_effective_depth_m: float | None = None,
    ) -> "PhysicalState":
        dry_air_mass = float(dry_air_mass_kg_m2)
        pipe_is_observed = float(state.diagnostics.get("pipe_temperature_observed", 1.0)) > 0.5
        pipe_temperature = state.pipe_temperature_c if pipe_is_observed else None
        inventories = InventoryState.from_legacy(
            state,
            co2_capacity_kg_m2_ppm=co2_capacity_kg_m2_ppm,
            dry_air_mass_kg_m2=dry_air_mass,
            root_zone_bulk_density_kg_m3=root_zone_bulk_density_kg_m3,
            root_zone_effective_depth_m=root_zone_effective_depth_m,
        )
        temperatures = {
            "indoor_air": state.air_temperature_c,
        }
        for name in (
            "structure_temperature_c",
            "glass_temperature_c",
            "top_air_temperature_c",
            "canopy_temperature_c",
            "floor_temperature_c",
            "thermal_screen_temperature_c",
        ):
            value = getattr(state, name, None)
            if value is not None:
                temperatures[name.removesuffix("_temperature_c")] = float(value)
        return cls(
            timestamp=state.timestamp,
            air_temperature_c=state.air_temperature_c,
            indoor_par_umol_m2_s=state.indoor_par_umol_m2_s,
            inventories=inventories,
            pipe_temperature_c=pipe_temperature,
            thermal_storage_temperature_c=state.thermal_storage_temperature_c,
            canopy_lai=state.canopy_lai,
            crop_biomass_kg_m2=state.crop_biomass_kg_m2,
            diagnostics=dict(state.diagnostics),
            thermal_node_temperatures_c=temperatures,
            dry_air_mass_by_node_kg_m2={"indoor_air": dry_air_mass},
            air_water_mass_by_node_kg_m2={"indoor_air": inventories.air_water_mass_kg_m2},
            co2_mass_by_node_kg_m2={"indoor_air": inventories.co2_mass_kg_m2},
        )

    def advance_from_flux_bundle(self, bundle: FluxBundle, dt_s: float) -> "PhysicalState":
        if dt_s <= 0.0:
            raise ValueError("dt_s must be positive")
        return replace(
            self,
            timestamp=self.timestamp + timedelta(seconds=dt_s),
            inventories=self.inventories.advance_from_flux_bundle(bundle, dt_s),
        )

    def to_legacy(self, template: GreenhouseState) -> GreenhouseState:
        legacy_thermal_nodes = {
            "indoor_air", "structure", "glass", "top_air", "canopy", "floor",
            "thermal_screen", "pipe",
        }
        unsupported_thermal = set(self.thermal_node_temperatures_c) - legacy_thermal_nodes
        if unsupported_thermal:
            raise ValueError(
                "V1 GreenhouseState cannot represent V2 thermal nodes: "
                f"{sorted(unsupported_thermal)}"
            )
        for name, node_inventory in (
            ("dry-air", self.dry_air_mass_by_node_kg_m2),
            ("air-water", self.air_water_mass_by_node_kg_m2),
            ("CO2", self.co2_mass_by_node_kg_m2),
        ):
            unsupported_nodes = set(node_inventory) - {"indoor_air"}
            if unsupported_nodes:
                raise ValueError(
                    f"V1 GreenhouseState cannot represent multi-node {name} inventories: "
                    f"{sorted(unsupported_nodes)}"
                )
        if self.surface_water_mass_by_node_kg_m2:
            raise ValueError(
                "V1 GreenhouseState cannot represent V2 surface-water film inventories: "
                f"{sorted(self.surface_water_mass_by_node_kg_m2)}"
            )
        unsupported_crop_state = {
            name: getattr(self, name)
            for name in (
                "crop_carbohydrate_buffer_mg_m2", "crop_carbohydrate_fruit_mg_m2",
                "crop_carbohydrate_leaf_mg_m2", "crop_carbohydrate_stem_mg_m2",
                "crop_temperature_sum_c_day", "crop_temperature_mean_24h_c",
                "crop_harvested_ch2o_kg_m2",
            )
            if getattr(self, name) is not None
        }
        if unsupported_crop_state:
            raise ValueError(
                "V1 GreenhouseState cannot represent V2 crop-process state: "
                f"{sorted(unsupported_crop_state)}"
            )
        converted = self.inventories.to_legacy(template)
        return replace(
            converted,
            timestamp=self.timestamp,
            air_temperature_c=self.air_temperature_c,
            indoor_par_umol_m2_s=self.indoor_par_umol_m2_s,
            pipe_temperature_c=self.thermal_node_temperatures_c.get(
                "pipe",
                self.pipe_temperature_c if self.pipe_temperature_c is not None else template.pipe_temperature_c,
            ),
            thermal_storage_temperature_c=self.thermal_storage_temperature_c,
            canopy_lai=self.canopy_lai,
            crop_biomass_kg_m2=self.crop_biomass_kg_m2,
            diagnostics=dict(self.diagnostics or {}),
            structure_temperature_c=self.thermal_node_temperatures_c.get("structure"),
            glass_temperature_c=self.thermal_node_temperatures_c.get("glass"),
            top_air_temperature_c=self.thermal_node_temperatures_c.get("top_air"),
            canopy_temperature_c=self.thermal_node_temperatures_c.get("canopy"),
            floor_temperature_c=self.thermal_node_temperatures_c.get("floor"),
            thermal_screen_temperature_c=self.thermal_node_temperatures_c.get("thermal_screen"),
        )

    def to_dict(self) -> dict[str, Any]:
        payload = {item.name: getattr(self, item.name) for item in fields(self)}
        payload["timestamp"] = self.timestamp.isoformat()
        payload["inventories"] = {
            item.name: getattr(self.inventories, item.name)
            for item in fields(self.inventories)
        }
        for key in (
            "diagnostics",
            "thermal_node_temperatures_c",
            "dry_air_mass_by_node_kg_m2",
            "air_water_mass_by_node_kg_m2",
            "co2_mass_by_node_kg_m2",
            "surface_water_mass_by_node_kg_m2",
        ):
            payload[key] = thaw_json_value(getattr(self, key))
        return payload
