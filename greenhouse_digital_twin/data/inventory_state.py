"""Shadow inventory state for reversible V1/V2-A migration."""

from __future__ import annotations

from dataclasses import dataclass
from dataclasses import replace
import math

from .inventories import (
    co2_mass_kg_m2_to_ppm,
    co2_ppm_to_mass_kg_m2,
    water_kg_m2_to_humidity_ratio,
    humidity_ratio_to_water_kg_m2,
    root_water_fraction_to_mass_kg_m2,
    root_water_mass_kg_m2_to_fraction,
)
from .schema import GreenhouseState
from .contracts import FluxBundle


@dataclass(frozen=True)
class InventoryState:
    """Conserved inventory view derived from a legacy GreenhouseState.

    This is a shadow representation. It is not yet used by the V1 solver, and
    values derived from provisional geometry retain that limitation explicitly.
    """

    co2_mass_kg_m2: float
    air_water_mass_kg_m2: float
    root_zone_water_mass_kg_m2: float | None
    co2_capacity_kg_m2_ppm: float
    dry_air_mass_kg_m2: float
    root_zone_bulk_density_kg_m3: float | None
    root_zone_effective_depth_m: float | None

    def __post_init__(self) -> None:
        nonnegative = {
            "co2_mass_kg_m2": self.co2_mass_kg_m2,
            "air_water_mass_kg_m2": self.air_water_mass_kg_m2,
        }
        if self.root_zone_water_mass_kg_m2 is not None:
            nonnegative["root_zone_water_mass_kg_m2"] = self.root_zone_water_mass_kg_m2
        for name, value in nonnegative.items():
            if not math.isfinite(float(value)) or float(value) < 0.0:
                raise ValueError(f"{name} must be finite and non-negative")

        for name, value in (
            ("co2_capacity_kg_m2_ppm", self.co2_capacity_kg_m2_ppm),
            ("dry_air_mass_kg_m2", self.dry_air_mass_kg_m2),
        ):
            if not math.isfinite(float(value)) or float(value) <= 0.0:
                raise ValueError(f"{name} must be finite and positive")

        for name, value in (
            ("root_zone_bulk_density_kg_m3", self.root_zone_bulk_density_kg_m3),
            ("root_zone_effective_depth_m", self.root_zone_effective_depth_m),
        ):
            if value is not None and (not math.isfinite(float(value)) or float(value) <= 0.0):
                raise ValueError(f"{name} must be finite and positive when known")

    def advance(
        self,
        dt_s: float,
        *,
        co2_net_flux_kg_m2_s: float = 0.0,
        air_water_net_flux_kg_m2_s: float = 0.0,
        root_water_net_flux_kg_m2_s: float = 0.0,
    ) -> "InventoryState":
        """Advance the shadow inventories with explicit net mass fluxes.

        Positive flux enters the corresponding control volume.  This method
        is deliberately not wired into the V1 solver until geometry and the
        AGC CO2 command-to-mass boundary are confirmed.
        """

        if not math.isfinite(dt_s) or dt_s <= 0.0:
            raise ValueError("dt_s must be finite and positive")
        rates = {
            "co2_net_flux_kg_m2_s": co2_net_flux_kg_m2_s,
            "air_water_net_flux_kg_m2_s": air_water_net_flux_kg_m2_s,
            "root_water_net_flux_kg_m2_s": root_water_net_flux_kg_m2_s,
        }
        if any(not math.isfinite(float(value)) for value in rates.values()):
            raise ValueError("inventory flux rates must be finite")

        next_co2 = self.co2_mass_kg_m2 + co2_net_flux_kg_m2_s * dt_s
        next_air_water = self.air_water_mass_kg_m2 + air_water_net_flux_kg_m2_s * dt_s
        root_mass = self.root_zone_water_mass_kg_m2
        if root_mass is not None:
            root_mass += root_water_net_flux_kg_m2_s * dt_s
        next_values = {
            "co2_mass_kg_m2": next_co2,
            "air_water_mass_kg_m2": next_air_water,
        }
        if root_mass is not None:
            next_values["root_zone_water_mass_kg_m2"] = root_mass
        for name, value in next_values.items():
            if not math.isfinite(value) or value < 0.0:
                raise ValueError(
                    f"inventory update crossed the non-negative finite boundary for {name}: {value!r}"
                )
        return replace(
            self,
            co2_mass_kg_m2=next_co2,
            air_water_mass_kg_m2=next_air_water,
            root_zone_water_mass_kg_m2=root_mass,
        )

    def to_legacy(self, state: GreenhouseState) -> GreenhouseState:
        """Expose the inventory view through the unchanged V1 state shape."""

        root_fraction = state.root_zone_water_fraction
        if self.root_zone_water_mass_kg_m2 is not None:
            if self.root_zone_bulk_density_kg_m3 is None or self.root_zone_effective_depth_m is None:
                raise ValueError(
                    "root-zone inventory cannot be projected to volumetric water fraction without "
                    "explicit bulk density and effective depth"
                )
            root_fraction = root_water_mass_kg_m2_to_fraction(
                self.root_zone_water_mass_kg_m2,
                bulk_density_kg_m3=self.root_zone_bulk_density_kg_m3,
                effective_depth_m=self.root_zone_effective_depth_m,
            )
        return replace(
            state,
            co2_ppm=co2_mass_kg_m2_to_ppm(self.co2_mass_kg_m2, self.co2_capacity_kg_m2_ppm),
            humidity_ratio=water_kg_m2_to_humidity_ratio(self.air_water_mass_kg_m2, self.dry_air_mass_kg_m2),
            root_zone_water_fraction=root_fraction,
        )

    def advance_from_flux_bundle(self, bundle: FluxBundle, dt_s: float) -> "InventoryState":
        """Advance air inventories from typed mass flows into/out of air.

        Root-zone inventory is intentionally not inferred from air water flux:
        the root-to-canopy boundary must be supplied explicitly by the crop
        model.  This prevents double counting transpiration.
        """

        if not math.isfinite(dt_s) or dt_s <= 0.0:
            raise ValueError("dt_s must be finite and positive")

        def net_into(node: str, records: tuple[object, ...]) -> float:
            # Record ordering is not physical. Use the same order-stable
            # reduction as the V2 central ledger for near-cancelling edges.
            return math.fsum(
                (record.value if record.target_node == node else 0.0)
                - (record.value if record.source_node == node else 0.0)
                for record in records
                if record.target_node == node or record.source_node == node
            )

        return self.advance(
            dt_s,
            co2_net_flux_kg_m2_s=net_into("indoor_air", bundle.co2_mass),
            air_water_net_flux_kg_m2_s=net_into("indoor_air", bundle.water_mass),
            root_water_net_flux_kg_m2_s=net_into("root_zone", bundle.water_mass),
        )

    @classmethod
    def from_legacy(
        cls,
        state: GreenhouseState,
        *,
        co2_capacity_kg_m2_ppm: float,
        dry_air_mass_kg_m2: float,
        root_zone_bulk_density_kg_m3: float | None = None,
        root_zone_effective_depth_m: float | None = None,
    ) -> "InventoryState":
        if (root_zone_bulk_density_kg_m3 is None) != (root_zone_effective_depth_m is None):
            raise ValueError(
                "root-zone inventory conversion requires both explicit density and effective depth"
            )
        root_mass = None
        if state.root_zone_water_fraction is not None and root_zone_bulk_density_kg_m3 is not None:
            root_mass = root_water_fraction_to_mass_kg_m2(
                state.root_zone_water_fraction,
                bulk_density_kg_m3=root_zone_bulk_density_kg_m3,
                effective_depth_m=float(root_zone_effective_depth_m),
            )
        return cls(
            co2_mass_kg_m2=co2_ppm_to_mass_kg_m2(state.co2_ppm, co2_capacity_kg_m2_ppm),
            air_water_mass_kg_m2=humidity_ratio_to_water_kg_m2(state.humidity_ratio, dry_air_mass_kg_m2),
            root_zone_water_mass_kg_m2=root_mass,
            co2_capacity_kg_m2_ppm=co2_capacity_kg_m2_ppm,
            dry_air_mass_kg_m2=dry_air_mass_kg_m2,
            root_zone_bulk_density_kg_m3=root_zone_bulk_density_kg_m3,
            root_zone_effective_depth_m=root_zone_effective_depth_m,
        )
