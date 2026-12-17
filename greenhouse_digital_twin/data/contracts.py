"""V2-A provenance-bearing compatibility contracts.

These contracts describe semantic boundaries without changing the V1 solver.
They are intentionally small and JSON-serializable so adapters can be added
before migrating existing call sites.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
import math
from types import MappingProxyType
from typing import Any, Mapping


# Canonical internal units for registered control-intent fields. Published
# channel units remain in the AGC semantic registry; adapters map them here
# without implying write authority or zero-delay availability.
CONTROL_INTENT_FIELD_UNITS: Mapping[str, str] = {
    "heating_temperature_c": "degC",
    "minimum_pipe_temperature_c": "degC",
    "ventilation_temperature_c": "degC",
    "minimum_ventilation_opening_pct": "%",
    "minimum_leeward_window_position_pct": "%",
    "co2_target_ppm": "ppm",
    "co2_deadband_ppm": "ppm",
    "max_humidity_pct": "%",
    "humidity_deficit_target_g_m3": "g m-3",
    "led_activation_pct": "%",
    "energy_screen_position_pct": "%",
    "blackout_screen_position_pct": "%",
    "irrigation_duration_s": "s",
    "irrigation_interval_min": "min",
    "irrigation_shot_duration_s": "s",
    "ventilation_temperature_lee_c": "degC",
    "ventilation_temperature_wind_c": "degC",
}


@dataclass(frozen=True)
class Provenance:
    source: str
    evidence_level: str
    state_kind: str
    calculation_source: str = ""


@dataclass(frozen=True)
class ScalarValue:
    # ``None`` is an explicit unknown, not an implicit zero.
    value: float | None
    unit: str
    area_basis: str
    provenance: Provenance
    uncertainty_low: float | None = None
    uncertainty_high: float | None = None
    derivation_formula: str = ""
    applicable_time: str = "static"
    default_allowed: bool = False

    def __post_init__(self) -> None:
        for bound in (self.uncertainty_low, self.uncertainty_high):
            if bound is not None and not math.isfinite(bound):
                raise ValueError("uncertainty bounds must be finite")
        if self.uncertainty_low is not None and self.uncertainty_high is not None:
            if self.uncertainty_low > self.uncertainty_high:
                raise ValueError("uncertainty_low must not exceed uncertainty_high")
        if self.value is not None and not math.isfinite(self.value):
            raise ValueError("scalar value must be finite or None")
        if not self.unit or not self.area_basis:
            raise ValueError("scalar unit and area_basis must be non-empty")


@dataclass(frozen=True)
class GeometryAndControlVolume:
    """Explicit geometry authority record; unknown values remain unknown."""

    floor_area_m2: ScalarValue
    air_volume_m3: ScalarValue
    cover_area_m2: ScalarValue
    canopy_area_m2: ScalarValue
    pipe_heat_transfer_area_m2: ScalarValue
    screen_effective_area_m2: ScalarValue
    vent_effective_area_m2: ScalarValue
    area_basis: str = "floor_area"
    growing_area_m2: ScalarValue | None = None
    geometric_air_volume_m3: ScalarValue | None = None
    effective_mixed_air_volume_m3: ScalarValue | None = None
    roof_surface_area_m2: ScalarValue | None = None
    screen_plan_area_m2: ScalarValue | None = None
    canopy_reference_area_m2: ScalarValue | None = None
    dynamic_leaf_area_m2: ScalarValue | None = None
    evaluation_area_m2: ScalarValue | None = None
    below_eave_air_volume_m3: ScalarValue | None = None

    def to_dict(self) -> dict[str, Any]:
        result = {
            key: (asdict(value) if value is not None else None)
            if key != "area_basis" else self.area_basis
            for key, value in (
                (key, getattr(self, key)) for key in self.__dataclass_fields__
                if key != "below_eave_air_volume_m3"
            )
        }
        # Preserve serialized V2 configuration fingerprints created before
        # this optional evidence-only geometry field existed.
        if self.below_eave_air_volume_m3 is not None:
            result["below_eave_air_volume_m3"] = asdict(self.below_eave_air_volume_m3)
        return result


@dataclass(frozen=True)
class ControlIntent:
    timestamp: datetime
    team: str | None = None
    setpoints: Mapping[str, float | None] = field(default_factory=dict)
    vip: Mapping[str, float | None] = field(default_factory=dict)
    strategy: Mapping[str, Any] = field(default_factory=dict)
    source: str = ""
    available_time: datetime | None = None
    setpoint_available_times: Mapping[str, datetime | None] = field(default_factory=dict)
    setpoint_units: Mapping[str, str] = field(default_factory=dict)
    vip_units: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.timestamp, datetime):
            raise TypeError("control intent timestamp must be a datetime")
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("control intent timestamp must be timezone-aware")
        if self.available_time is not None and (
            not isinstance(self.available_time, datetime)
            or self.available_time.tzinfo is None
            or self.available_time.utcoffset() is None
        ):
            raise ValueError("control intent available_time must be timezone-aware when provided")
        for name, value in self.setpoint_available_times.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError("control intent setpoint availability keys must be non-empty strings")
            if value is not None and (
                not isinstance(value, datetime)
                or value.tzinfo is None
                or value.utcoffset() is None
            ):
                raise ValueError(
                    "control intent setpoint_available_times must be timezone-aware when provided"
                )
        for value_name, values, units in (
            ("setpoint", self.setpoints, self.setpoint_units),
            ("VIP", self.vip, self.vip_units),
        ):
            missing_units = set(values) - set(units)
            if missing_units:
                raise ValueError(
                    f"control intent {value_name} values require explicit units: "
                    f"{sorted(missing_units)}"
                )
            for name, unit in units.items():
                if name not in values:
                    raise ValueError(f"control intent {value_name} unit has no matching value: {name}")
                if not isinstance(unit, str) or not unit.strip():
                    raise ValueError(f"control intent {value_name} unit must be a non-empty string: {name}")
                expected_unit = CONTROL_INTENT_FIELD_UNITS.get(name)
                if expected_unit is not None and unit != expected_unit:
                    raise ValueError(
                        f"control intent {value_name} unit mismatch for {name}: "
                        f"expected {expected_unit}, got {unit}"
                    )

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["timestamp"] = self.timestamp.isoformat()
        payload["available_time"] = self.available_time.isoformat() if self.available_time else None
        payload["setpoint_available_times"] = {
            key: value.isoformat() if value is not None else None
            for key, value in self.setpoint_available_times.items()
        }
        return payload


@dataclass(frozen=True)
class ClimateComputerFeedback:
    """Read-only values returned by the greenhouse climate computer."""

    timestamp: datetime
    values: Mapping[str, float | None] = field(default_factory=dict)
    source: str = ""
    evidence_level: str = "measured"

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["timestamp"] = self.timestamp.isoformat()
        return payload


@dataclass(frozen=True)
class MeteredObservation:
    """Interval or cumulative resource measurement, never a control input."""

    variable: str
    value: float | None
    unit: str
    timestamp: datetime
    semantic_kind: str
    interval_start: datetime | None = None
    interval_end: datetime | None = None
    boundary_convention: str | None = None
    reset_semantics: str | None = None
    source: str = ""
    evidence_level: str = "measured"
    physical_time: datetime | None = None
    sample_time: datetime | None = None
    available_time: datetime | None = None
    counter_reset_policy: str | None = None

    def __post_init__(self) -> None:
        if not self.variable or not self.unit or not self.source or not self.evidence_level:
            raise ValueError("metered observation requires variable, unit, source and evidence_level")
        if self.semantic_kind not in {"metered_interval", "metered_cumulative"}:
            raise ValueError("semantic_kind must be metered_interval or metered_cumulative")
        if self.counter_reset_policy not in {None, "never_resets", "daily_reset", "reset_possible", "unknown"}:
            raise ValueError("unsupported counter_reset_policy")
        if self.value is not None and not math.isfinite(self.value):
            raise ValueError("metered value must be finite or None")
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("metered observation timestamp must be timezone-aware")
        for name in ("physical_time", "sample_time", "available_time"):
            value = getattr(self, name)
            if value is not None and (
                not isinstance(value, datetime)
                or value.tzinfo is None
                or value.utcoffset() is None
            ):
                raise ValueError(f"metered observation {name} must be timezone-aware when provided")
        has_start = self.interval_start is not None
        has_end = self.interval_end is not None
        if has_start != has_end:
            raise ValueError("interval_start and interval_end must be supplied together")
        if has_start and has_end:
            assert self.interval_start is not None
            assert self.interval_end is not None
            if self.interval_start.tzinfo is None or self.interval_start.utcoffset() is None:
                raise ValueError("metered interval_start must be timezone-aware")
            if self.interval_end.tzinfo is None or self.interval_end.utcoffset() is None:
                raise ValueError("metered interval_end must be timezone-aware")
            if self.interval_end < self.interval_start:
                raise ValueError("metered interval_end must not precede interval_start")
        if self.semantic_kind == "metered_interval":
            if not has_start:
                raise ValueError("metered_interval requires interval_start and interval_end")
            if not self.boundary_convention:
                raise ValueError("metered_interval requires boundary_convention")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        for key in (
            "timestamp", "interval_start", "interval_end", "physical_time", "sample_time", "available_time",
        ):
            value = getattr(self, key)
            payload[key] = value.isoformat() if value else None
        return payload


@dataclass(frozen=True)
class WeatherForcingEvidence:
    """Provenance for weather values used as simulation forcing.

    ``observed`` values can be current observations or hindsight future
    observations; their valid timestamp and availability timestamp determine
    which. ``forecast`` values must have been issued by the controller read
    time. ``scenario`` values are explicit synthetic/analyst boundary inputs.
    """

    kind: str
    source: str
    evidence_level: str
    available_time: datetime | None = None

    def __post_init__(self) -> None:
        if self.kind not in {"observed", "forecast", "scenario"}:
            raise ValueError("weather forcing kind must be observed, forecast, or scenario")
        if not self.source or not self.evidence_level:
            raise ValueError("weather forcing requires source and evidence level")
        evidence = self.evidence_level.strip().lower()
        if self.kind == "observed" and not any(token in evidence for token in ("measured", "observation")):
            raise ValueError("observed weather forcing must carry measured/observation evidence level")
        if self.kind == "forecast" and "forecast" not in evidence:
            raise ValueError("forecast weather forcing must carry forecast evidence level")
        if self.kind == "scenario" and any(token in evidence for token in ("measured", "observation")):
            raise ValueError("weather scenario cannot carry measured/observation evidence level")
        if self.available_time is not None and (
            self.available_time.tzinfo is None or self.available_time.utcoffset() is None
        ):
            raise ValueError("weather forcing available_time must be timezone-aware when known")

    def to_dict(self) -> dict[str, object]:
        return {
            "kind": self.kind,
            "source": self.source,
            "evidence_level": self.evidence_level,
            "available_time": self.available_time.isoformat() if self.available_time else None,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, object]) -> "WeatherForcingEvidence":
        available = payload.get("available_time")
        return cls(
            kind=str(payload["kind"]),
            source=str(payload["source"]),
            evidence_level=str(payload["evidence_level"]),
            available_time=datetime.fromisoformat(str(available)) if available is not None else None,
        )


@dataclass(frozen=True)
class PhysicalCommand:
    timestamp: datetime
    values: Mapping[str, float]
    units: Mapping[str, str]
    source: str = "controller"

    def to_dict(self) -> dict[str, Any]:
        # Do not route immutable Mapping implementations (e.g. mappingproxy
        # restored from a checkpoint event queue) through dataclasses.asdict:
        # asdict deep-copies leaves and mappingproxy is intentionally unpicklable.
        return {
            "timestamp": self.timestamp.isoformat(),
            "values": dict(self.values),
            "units": dict(self.units),
            "source": self.source,
        }


@dataclass(frozen=True)
class CommandAfterConstraints:
    timestamp: datetime
    requested: PhysicalCommand
    applied: PhysicalCommand
    reasons: tuple[str, ...] = ()
    interlocks: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {"timestamp": self.timestamp.isoformat(), "requested": self.requested.to_dict(), "applied": self.applied.to_dict(), "reasons": list(self.reasons), "interlocks": list(self.interlocks)}


@dataclass(frozen=True)
class RealizedActuatorState:
    actuator: str
    timestamp: datetime
    value: float
    unit: str
    source: str
    evidence_level: str
    state_kind: str
    saturated: bool = False
    rate_limited: bool = False
    interlocked: bool = False
    resource_delta: Mapping[str, float] = field(default_factory=dict)
    diagnostics: Mapping[str, Any] = field(default_factory=dict)
    # Appended to preserve the historical positional constructor contract.
    available_time: datetime | None = None

    def __post_init__(self) -> None:
        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("realized actuator timestamp must be timezone-aware")
        if self.available_time is not None:
            if self.available_time.tzinfo is None or self.available_time.utcoffset() is None:
                raise ValueError("realized actuator available_time must be timezone-aware when known")
            if self.available_time < self.timestamp:
                raise ValueError("realized actuator available_time cannot precede its physical timestamp")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["timestamp"] = self.timestamp.isoformat()
        payload["available_time"] = self.available_time.isoformat() if self.available_time else None
        return payload


@dataclass(frozen=True)
class FluxRecord:
    value: float
    unit: str
    area_basis: str
    source_node: str
    target_node: str
    sign_convention: str
    calculation_source: str
    evidence_level: str
    phase_change_id: str | None = None
    component_id: str | None = None
    mechanism_id: str | None = None
    physical_domain_id: str | None = None

    def __post_init__(self) -> None:
        if not math.isfinite(self.value):
            raise ValueError("flux value must be finite")
        for name in ("unit", "area_basis", "source_node", "target_node", "sign_convention", "calculation_source", "evidence_level"):
            if not getattr(self, name):
                raise ValueError(f"flux {name} must be non-empty")
        if self.phase_change_id is not None and not self.phase_change_id:
            raise ValueError("flux phase_change_id must be non-empty when provided")
        for name in ("component_id", "mechanism_id", "physical_domain_id"):
            value = getattr(self, name)
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise ValueError(f"flux {name} must be a non-empty string when provided")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class AirTransportFlux(FluxRecord):
    """Dry-air mass transport between control volumes."""


@dataclass(frozen=True)
class SensibleHeatFlux(FluxRecord):
    """Sensible heat transfer; PAR is never represented by this type."""


@dataclass(frozen=True)
class LatentHeatFlux(FluxRecord):
    """Latent heat associated with phase change or evapotranspiration."""


@dataclass(frozen=True)
class PhaseChangeCoupling:
    """Auditable water-mass/latent-energy edges for one phase-change process."""

    phase_change_id: str
    latent_heat_vaporization_j_kg: float
    calculation_source: str
    evidence_level: str
    water_source_node: str | None = None
    water_target_node: str | None = None
    latent_heat_source_node: str | None = None
    latent_heat_target_node: str | None = None
    component_id: str | None = None
    mechanism_id: str | None = None
    physical_domain_id: str | None = None

    def __post_init__(self) -> None:
        if not self.phase_change_id or not self.calculation_source or not self.evidence_level:
            raise ValueError("phase-change coupling requires an ID, calculation source and evidence level")
        if not math.isfinite(self.latent_heat_vaporization_j_kg) or self.latent_heat_vaporization_j_kg <= 0.0:
            raise ValueError("phase-change latent heat must be finite and positive")
        edge_nodes = (
            self.water_source_node,
            self.water_target_node,
            self.latent_heat_source_node,
            self.latent_heat_target_node,
        )
        if any(not isinstance(node, str) or not node.strip() for node in edge_nodes):
            raise ValueError("phase-change coupling requires explicit water and latent-heat source/target nodes")
        if self.component_id is not None and not self.component_id.strip():
            raise ValueError("phase-change component_id must be non-empty when provided")
        if self.mechanism_id is not None and not self.mechanism_id.strip():
            raise ValueError("phase-change mechanism_id must be non-empty when provided")
        if self.physical_domain_id is not None and not self.physical_domain_id.strip():
            raise ValueError("phase-change physical_domain_id must be non-empty when provided")


@dataclass(frozen=True)
class WaterMassFlux(FluxRecord):
    """Water mass transfer between root-zone, canopy, air and condensate."""


@dataclass(frozen=True)
class CO2MassFlux(FluxRecord):
    """CO2 mass transfer; normalized actuator requests are not this type."""


@dataclass(frozen=True)
class CropGrowthFlux:
    """Candidate crop carbon/biomass rates applied only by the central solver."""

    gross_growth_kg_m2_s: float
    maintenance_kg_m2_s: float
    specific_leaf_area_m2_kg: float
    maximum_lai: float
    carbon_fraction: float
    calculation_source: str
    evidence_level: str
    component_id: str | None = None
    mechanism_id: str | None = None
    physical_domain_id: str | None = None

    def __post_init__(self) -> None:
        values = (self.gross_growth_kg_m2_s, self.maintenance_kg_m2_s,
                  self.specific_leaf_area_m2_kg, self.maximum_lai, self.carbon_fraction)
        if any(not math.isfinite(value) for value in values):
            raise ValueError("crop-growth flux values must be finite")
        if self.gross_growth_kg_m2_s < 0 or self.maintenance_kg_m2_s < 0:
            raise ValueError("crop growth and maintenance rates must be non-negative")
        if self.specific_leaf_area_m2_kg <= 0 or self.maximum_lai <= 0:
            raise ValueError("crop leaf-area parameters must be positive")
        if not 0 <= self.carbon_fraction <= 1:
            raise ValueError("crop carbon fraction must be in [0, 1]")
        if not self.calculation_source or not self.evidence_level:
            raise ValueError("crop-growth flux provenance is required")
        if self.component_id is not None and not self.component_id.strip():
            raise ValueError("crop-growth component_id must be non-empty when provided")
        if self.mechanism_id is not None and not self.mechanism_id.strip():
            raise ValueError("crop-growth mechanism_id must be non-empty when provided")
        if self.physical_domain_id is not None and not self.physical_domain_id.strip():
            raise ValueError("crop-growth physical_domain_id must be non-empty when provided")


@dataclass(frozen=True)
class CropProcessFlux:
    """Rates for Vanthoor-style crop carbohydrate pools and temperature memory."""

    buffer_rate_mg_ch2o_m2_s: float
    fruit_rate_mg_ch2o_m2_s: float
    leaf_rate_mg_ch2o_m2_s: float
    stem_rate_mg_ch2o_m2_s: float
    temperature_sum_rate_c_day_s: float
    temperature_mean_24h_rate_c_s: float
    lai_m2_leaf_m2_floor: float
    specific_leaf_area_m2_mg: float
    maximum_lai: float
    net_co2_uptake_kg_m2_s: float
    harvest_rate_mg_ch2o_m2_s: float
    ch2o_to_co2_mass_ratio: float
    calculation_source: str
    evidence_level: str
    component_id: str | None = None
    mechanism_id: str | None = None
    physical_domain_id: str | None = None

    def __post_init__(self) -> None:
        values = (self.buffer_rate_mg_ch2o_m2_s, self.fruit_rate_mg_ch2o_m2_s,
                  self.leaf_rate_mg_ch2o_m2_s, self.stem_rate_mg_ch2o_m2_s,
                  self.temperature_sum_rate_c_day_s, self.temperature_mean_24h_rate_c_s,
                  self.lai_m2_leaf_m2_floor, self.specific_leaf_area_m2_mg,
                  self.maximum_lai, self.net_co2_uptake_kg_m2_s,
                  self.harvest_rate_mg_ch2o_m2_s, self.ch2o_to_co2_mass_ratio)
        if any(not math.isfinite(value) for value in values):
            raise ValueError("crop-process rates and diagnostics must be finite")
        if self.lai_m2_leaf_m2_floor < 0 or self.specific_leaf_area_m2_mg <= 0 or self.maximum_lai <= 0:
            raise ValueError("crop LAI and leaf-area parameters are outside physical bounds")
        if self.harvest_rate_mg_ch2o_m2_s < 0 or self.ch2o_to_co2_mass_ratio <= 0:
            raise ValueError("crop harvest and carbon conversion parameters are outside physical bounds")
        if not self.calculation_source or not self.evidence_level:
            raise ValueError("crop-process provenance is required")
        if self.component_id is not None and not self.component_id.strip():
            raise ValueError("crop-process component_id must be non-empty when provided")
        if self.mechanism_id is not None and not self.mechanism_id.strip():
            raise ValueError("crop-process mechanism_id must be non-empty when provided")
        if self.physical_domain_id is not None and not self.physical_domain_id.strip():
            raise ValueError("crop-process physical_domain_id must be non-empty when provided")


@dataclass(frozen=True)
class ShortwavePhotonFlux(FluxRecord):
    """Photon flux in PAR units."""


@dataclass(frozen=True)
class ShortwaveEnergyFlux(FluxRecord):
    """Short-wave radiant energy absorbed, transmitted, or reflected by nodes."""


@dataclass(frozen=True)
class LongwaveRadiativeFlux(FluxRecord):
    """Long-wave radiative energy flux."""


@dataclass(frozen=True)
class ResourceLedgerDelta:
    resource: str
    value: float
    unit: str
    area_basis: str
    source_actuator: str
    timestamp: datetime
    evidence_level: str
    component_id: str | None = None
    mechanism_id: str | None = None
    physical_domain_id: str | None = None

    def __post_init__(self) -> None:
        if not math.isfinite(self.value):
            raise ValueError("resource value must be finite")
        for name in ("resource", "unit", "area_basis", "source_actuator", "evidence_level"):
            if not getattr(self, name):
                raise ValueError(f"resource {name} must be non-empty")
        if self.component_id is not None and not self.component_id.strip():
            raise ValueError("resource component_id must be non-empty when provided")
        if self.mechanism_id is not None and not self.mechanism_id.strip():
            raise ValueError("resource mechanism_id must be non-empty when provided")
        if self.physical_domain_id is not None and not self.physical_domain_id.strip():
            raise ValueError("resource physical_domain_id must be non-empty when provided")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["timestamp"] = self.timestamp.isoformat()
        return payload


@dataclass(frozen=True)
class ResourceLedgerTotal:
    """Cumulative episode total for one unit- and provenance-homogeneous resource."""

    resource: str
    total_value: float
    unit: str
    area_basis: str
    source_actuator: str
    evidence_level: str
    first_timestamp: datetime
    last_timestamp: datetime
    contribution_count: int

    def __post_init__(self) -> None:
        if not math.isfinite(self.total_value):
            raise ValueError("resource ledger total must be finite")
        for name in ("resource", "unit", "area_basis", "source_actuator", "evidence_level"):
            if not getattr(self, name):
                raise ValueError(f"resource ledger total {name} must be non-empty")
        if self.last_timestamp < self.first_timestamp:
            raise ValueError("resource ledger total timestamps are reversed")
        if (
            isinstance(self.contribution_count, bool)
            or not isinstance(self.contribution_count, int)
            or self.contribution_count <= 0
        ):
            raise ValueError("resource ledger contribution_count must be a positive integer")

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["first_timestamp"] = self.first_timestamp.isoformat()
        payload["last_timestamp"] = self.last_timestamp.isoformat()
        return payload


@dataclass(frozen=True)
class FluxBundle:
    air_transport: tuple[AirTransportFlux, ...] = ()
    sensible_heat: tuple[SensibleHeatFlux, ...] = ()
    latent_heat: tuple[LatentHeatFlux, ...] = ()
    water_mass: tuple[WaterMassFlux, ...] = ()
    co2_mass: tuple[CO2MassFlux, ...] = ()
    crop_growth: tuple[CropGrowthFlux, ...] = ()
    crop_process: tuple[CropProcessFlux, ...] = ()
    shortwave_photon: tuple[ShortwavePhotonFlux, ...] = ()
    shortwave_energy: tuple[ShortwaveEnergyFlux, ...] = ()
    longwave_radiative: tuple[LongwaveRadiativeFlux, ...] = ()
    phase_change_couplings: tuple[PhaseChangeCoupling, ...] = ()
    resources: tuple[ResourceLedgerDelta, ...] = ()
    diagnostics: Mapping[str, float | str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Reject records placed in a semantically wrong flux category."""

        expected = {
            "air_transport": AirTransportFlux,
            "sensible_heat": SensibleHeatFlux,
            "latent_heat": LatentHeatFlux,
            "water_mass": WaterMassFlux,
            "co2_mass": CO2MassFlux,
            "crop_growth": CropGrowthFlux,
            "crop_process": CropProcessFlux,
            "shortwave_photon": ShortwavePhotonFlux,
            "shortwave_energy": ShortwaveEnergyFlux,
            "longwave_radiative": LongwaveRadiativeFlux,
            "resources": ResourceLedgerDelta,
        }
        expected_units = {
            "air_transport": "kg dry air m-2 s-1",
            "sensible_heat": "W m-2",
            "latent_heat": "W m-2",
            "water_mass": "kg water m-2 s-1",
            "co2_mass": "kg CO2 m-2 s-1",
            "shortwave_photon": "umol photon m-2 s-1",
            "shortwave_energy": "W m-2",
            "longwave_radiative": "W m-2",
        }
        for category, record_type in expected.items():
            records = getattr(self, category)
            if not isinstance(records, tuple):
                raise TypeError(f"{category} must be a tuple")
            if not all(isinstance(record, record_type) for record in records):
                raise TypeError(f"{category} contains a record with the wrong semantic type")
            unit = expected_units.get(category)
            if unit is not None and not all(record.unit == unit for record in records):
                raise ValueError(f"{category} contains a record with the wrong unit")
        if not isinstance(self.phase_change_couplings, tuple) or not all(
            isinstance(item, PhaseChangeCoupling) for item in self.phase_change_couplings
        ):
            raise TypeError("phase_change_couplings must be a tuple of PhaseChangeCoupling records")
        coupling_by_id = {item.phase_change_id: item for item in self.phase_change_couplings}
        if len(coupling_by_id) != len(self.phase_change_couplings):
            raise ValueError("phase-change coupling IDs must be unique within a FluxBundle")
        water_by_id: dict[str, list[WaterMassFlux]] = {}
        latent_by_id: dict[str, list[LatentHeatFlux]] = {}
        for record in self.water_mass:
            if record.phase_change_id is not None:
                water_by_id.setdefault(record.phase_change_id, []).append(record)
        for record in self.latent_heat:
            if not record.phase_change_id:
                raise ValueError("every latent-heat flux must identify its paired phase-change process")
            latent_by_id.setdefault(record.phase_change_id, []).append(record)
        all_phase_ids = set(water_by_id) | set(latent_by_id) | set(coupling_by_id)
        if all_phase_ids != set(coupling_by_id):
            raise ValueError("phase-change flux records and coupling declarations must have matching IDs")
        for phase_id, coupling in coupling_by_id.items():
            water_records = water_by_id.get(phase_id, [])
            latent_records = latent_by_id.get(phase_id, [])
            if len(water_records) != 1 or len(latent_records) != 1:
                raise ValueError(
                    f"phase-change {phase_id!r} requires exactly one water-mass and one latent-heat flux"
                )
            water_rate = water_records[0].value
            latent_rate = latent_records[0].value
            paired_records = (water_records[0], latent_records[0])
            declared_edges = (
                (coupling.water_source_node, coupling.water_target_node),
                (coupling.latent_heat_source_node, coupling.latent_heat_target_node),
            )
            actual_edges = (
                (water_records[0].source_node, water_records[0].target_node),
                (latent_records[0].source_node, latent_records[0].target_node),
            )
            if actual_edges != declared_edges:
                raise ValueError(
                    f"phase-change {phase_id!r} source/target nodes do not match its coupling declaration"
                )
            if any(record.calculation_source != coupling.calculation_source for record in paired_records):
                raise ValueError(f"phase-change {phase_id!r} provenance does not match its coupling declaration")
            if any(record.evidence_level != coupling.evidence_level for record in paired_records):
                raise ValueError(f"phase-change {phase_id!r} evidence level does not match its coupling declaration")
            expected_latent = water_rate * coupling.latent_heat_vaporization_j_kg
            if not math.isclose(latent_rate, expected_latent, rel_tol=1e-10, abs_tol=1e-12):
                raise ValueError(
                    f"phase-change {phase_id!r} water and latent-energy rates do not balance"
                )
        for key, value in self.diagnostics.items():
            if not key or not isinstance(value, (float, str)):
                raise ValueError("flux diagnostics require non-empty keys and numeric/string values")
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError("flux diagnostics must be finite")
        object.__setattr__(self, "diagnostics", MappingProxyType(dict(self.diagnostics)))

    def to_dict(self) -> dict[str, Any]:
        payload = {
            key: [item.to_dict() if callable(getattr(item, "to_dict", None)) else asdict(item)
                  for item in getattr(self, key)]
            for key in ("air_transport", "sensible_heat", "latent_heat", "water_mass", "co2_mass",
                        "crop_growth", "crop_process", "shortwave_photon", "shortwave_energy",
                        "longwave_radiative", "phase_change_couplings", "resources")
        }
        payload["diagnostics"] = dict(self.diagnostics)
        return payload


@dataclass(frozen=True)
class ObservationRecord:
    value: float | None
    unit: str
    physical_time: datetime
    sample_time: datetime
    available_time: datetime | None
    controller_read_time: datetime | None
    source: str
    evidence_level: str
    bias: float | None = None
    noise_std: float | None = None
    missing_reason: str | None = None
    interval_start: datetime | None = None
    interval_end: datetime | None = None
    interval_boundary_convention: str | None = None
    variable: str | None = None
    quality_flags: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        required_times = ("physical_time", "sample_time")
        optional_times = (
            "available_time", "controller_read_time", "interval_start", "interval_end",
        )
        for name in required_times:
            value = getattr(self, name)
            if not isinstance(value, datetime):
                raise TypeError(f"observation {name} must be a datetime")
            if value.tzinfo is None or value.utcoffset() is None:
                raise ValueError(f"observation {name} must be timezone-aware")
        for name in optional_times:
            value = getattr(self, name)
            if value is not None:
                if not isinstance(value, datetime):
                    raise TypeError(f"observation {name} must be a datetime or None")
                if value.tzinfo is None or value.utcoffset() is None:
                    raise ValueError(f"observation {name} must be timezone-aware when provided")
        if (
            self.interval_start is not None
            and self.interval_end is not None
            and self.interval_end < self.interval_start
        ):
            raise ValueError("observation interval_end must not precede interval_start")
        if self.value is not None and (
            isinstance(self.value, bool)
            or not isinstance(self.value, (int, float))
            or not math.isfinite(float(self.value))
        ):
            raise ValueError("observation value must be finite numeric data or None")
        if self.bias is not None and (
            isinstance(self.bias, bool)
            or not isinstance(self.bias, (int, float))
            or not math.isfinite(float(self.bias))
        ):
            raise ValueError("observation bias must be finite numeric data or None")
        if self.noise_std is not None and (
            isinstance(self.noise_std, bool)
            or not isinstance(self.noise_std, (int, float))
            or not math.isfinite(float(self.noise_std))
            or self.noise_std < 0.0
        ):
            raise ValueError("observation noise_std must be finite and non-negative or None")
        flags = tuple(self.quality_flags)
        if any(not isinstance(flag, str) or not flag.strip() for flag in flags):
            raise ValueError("observation quality_flags must contain non-empty strings")
        object.__setattr__(self, "quality_flags", flags)

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        for key in ("physical_time", "sample_time", "available_time", "controller_read_time", "interval_start", "interval_end"):
            value = getattr(self, key)
            payload[key] = value.isoformat() if value else None
        return payload


@dataclass(frozen=True)
class ObservationQueue:
    records: tuple[ObservationRecord, ...] = ()

    def push(self, record: ObservationRecord) -> "ObservationQueue":
        return ObservationQueue(self.records + (record,))

    def extend(self, records: tuple[ObservationRecord, ...]) -> "ObservationQueue":
        return ObservationQueue(self.records + tuple(records))

    def available_at(self, timestamp: datetime) -> tuple[ObservationRecord, ...]:
        # Unknown availability is not permission to assume zero delay. Such a
        # record remains auditable in the queue but cannot enter control input.
        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            raise ValueError("observation queue read time must be timezone-aware")
        available = []
        for record in self.records:
            candidate = record.available_time
            if candidate is None or candidate.tzinfo is None or candidate.utcoffset() is None:
                continue
            try:
                if candidate <= timestamp:
                    available.append(record)
            except TypeError:
                continue
        return tuple(available)

    def to_dict(self) -> dict[str, Any]:
        return {"records": [record.to_dict() for record in self.records]}
