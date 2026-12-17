"""Candidate slow-thermal structure models.

The models are equation-level adaptations of the pinned GreenLight and
Greenhouses Modelica references.  They are disabled by default and do not
claim to be identified from AGC measurements.  This compatibility candidate
only handles sensible thermal storage; radiative exchange and condensation
belong to the typed V2 MultiNodeThermalFluxGenerator.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
import math
from typing import Any, Mapping

from ..data.schema import Disturbance, GreenhouseState


STRUCTURE_DISABLED = "disabled"
LUMPED_STRUCTURE = "lumped_structure"
MULTI_NODE_CANDIDATE = "multi_node_candidate"


@dataclass(frozen=True)
class StructureModelParameters:
    mode: str = STRUCTURE_DISABLED
    structure_capacity_j_m2_k: float | None = None
    air_structure_conductance_w_m2_k: float | None = None
    structure_outdoor_conductance_w_m2_k: float | None = None
    glass_capacity_j_m2_k: float | None = None
    air_glass_conductance_w_m2_k: float | None = None
    glass_outdoor_conductance_w_m2_k: float | None = None
    glass_emissivity: float | None = None
    top_air_volume_m3_m2: float | None = None
    air_top_air_exchange_m3_m2_s: float | None = None
    canopy_capacity_j_m2_k: float | None = None
    canopy_air_conductance_w_m2_k: float | None = None
    floor_capacity_j_m2_k: float | None = None
    floor_air_conductance_w_m2_k: float | None = None
    floor_outdoor_conductance_w_m2_k: float | None = None
    screen_capacity_j_m2_k: float | None = None
    screen_air_exchange_coefficient: float | None = None
    structure_input_fraction: float = 0.20
    node_input_fractions: Mapping[str, float] = field(
        default_factory=lambda: {
            "glass": 0.20,
            "canopy": 0.35,
            "floor": 0.30,
            "screen": 0.05,
            "top_air": 0.10,
        }
    )
    initialization_policy: str = "from_air_temperature"
    min_temperature_c: float = -30.0
    max_temperature_c: float = 80.0
    parameter_source: str = "GreenLight_and_Greenhouses_equation_level_prior"
    prior_low: Mapping[str, float] = field(default_factory=dict)
    prior_high: Mapping[str, float] = field(default_factory=dict)
    evidence_level: str = "literature_prior_not_AGC_calibrated"

    def __post_init__(self) -> None:
        if self.mode not in {STRUCTURE_DISABLED, LUMPED_STRUCTURE, MULTI_NODE_CANDIDATE}:
            raise ValueError(f"unsupported structure mode: {self.mode}")
        if self.initialization_policy not in {"from_air_temperature", "from_observation", "unknown"}:
            raise ValueError(f"unsupported structure initialization policy: {self.initialization_policy}")
        if not math.isfinite(self.structure_input_fraction) or not 0.0 <= self.structure_input_fraction <= 1.0:
            raise ValueError("structure_input_fraction must be in [0, 1]")
        if (
            not math.isfinite(self.min_temperature_c)
            or not math.isfinite(self.max_temperature_c)
            or self.min_temperature_c >= self.max_temperature_c
        ):
            raise ValueError("temperature bounds must be ordered")
        if self.mode == LUMPED_STRUCTURE:
            required = {
                "structure_capacity_j_m2_k": self.structure_capacity_j_m2_k,
                "air_structure_conductance_w_m2_k": self.air_structure_conductance_w_m2_k,
                "structure_outdoor_conductance_w_m2_k": self.structure_outdoor_conductance_w_m2_k,
            }
            _validate_positive_finite_parameters("lumped_structure", required)
        if self.mode == MULTI_NODE_CANDIDATE:
            required = {
                "glass_capacity_j_m2_k": self.glass_capacity_j_m2_k,
                "air_glass_conductance_w_m2_k": self.air_glass_conductance_w_m2_k,
                "glass_outdoor_conductance_w_m2_k": self.glass_outdoor_conductance_w_m2_k,
                "canopy_capacity_j_m2_k": self.canopy_capacity_j_m2_k,
                "canopy_air_conductance_w_m2_k": self.canopy_air_conductance_w_m2_k,
                "floor_capacity_j_m2_k": self.floor_capacity_j_m2_k,
                "floor_air_conductance_w_m2_k": self.floor_air_conductance_w_m2_k,
                "floor_outdoor_conductance_w_m2_k": self.floor_outdoor_conductance_w_m2_k,
                "screen_capacity_j_m2_k": self.screen_capacity_j_m2_k,
                "screen_air_exchange_coefficient": self.screen_air_exchange_coefficient,
                "top_air_volume_m3_m2": self.top_air_volume_m3_m2,
                "air_top_air_exchange_m3_m2_s": self.air_top_air_exchange_m3_m2_s,
            }
            _validate_positive_finite_parameters("multi_node_candidate", required)
            expected_nodes = {"glass", "canopy", "floor", "screen", "top_air"}
            if set(self.node_input_fractions) != expected_nodes:
                raise ValueError("node_input_fractions must define exactly the active multi-node states")
            fractions = tuple(self.node_input_fractions.values())
            if any(not math.isfinite(value) or not 0.0 <= value <= 1.0 for value in fractions):
                raise ValueError("node_input_fractions must be finite values in [0, 1]")
            if abs(math.fsum(fractions) - 1.0) > 1e-9:
                raise ValueError("node_input_fractions must sum to one")
        if self.glass_emissivity is not None:
            raise ValueError(
                "glass_emissivity is not consumed by StructureModelParameters; "
                "use the typed V2 MultiNodeThermalFluxGenerator for longwave exchange"
            )


def _validate_positive_finite_parameters(mode: str, parameters: Mapping[str, float | None]) -> None:
    invalid = [
        name for name, value in parameters.items()
        if value is None or not math.isfinite(value) or value <= 0.0
    ]
    if invalid:
        raise ValueError(f"{mode} requires finite positive parameters: {', '.join(invalid)}")


@dataclass(frozen=True)
class StructureStepResult:
    next_temperatures_c: Mapping[str, float]
    air_heat_flux_w_m2: float
    outdoor_loss_w_m2: float
    node_fluxes_w_m2: Mapping[str, float]
    diagnostics: Mapping[str, float | str]
    structure_input_w_m2: float = 0.0
    air_direct_input_w_m2: float = 0.0


def _require_temperature_in_bounds(
    value: float,
    params: StructureModelParameters,
    *,
    state_name: str,
    stage: str,
) -> float:
    """Fail closed instead of clipping away unaccounted candidate energy."""
    if not math.isfinite(value):
        raise ValueError(f"{stage} {state_name} must be finite; got {value!r}")
    if not params.min_temperature_c <= value <= params.max_temperature_c:
        raise ValueError(
            f"{stage} {state_name}={value:.9g} C is outside candidate bounds "
            f"[{params.min_temperature_c:.9g}, {params.max_temperature_c:.9g}] C"
        )
    return value


def _initial_temperature(state: GreenhouseState, name: str, params: StructureModelParameters) -> float:
    value = getattr(state, name, None)
    if value is not None:
        return _require_temperature_in_bounds(
            float(value), params, state_name=name, stage="initial"
        )
    if params.initialization_policy == "from_air_temperature":
        return _require_temperature_in_bounds(
            float(state.air_temperature_c), params, state_name=name, stage="initialized"
        )
    if params.initialization_policy == "from_observation":
        raise ValueError(
            f"structure initialization requires observed state {name}; "
            "no observation is available in the current greenhouse state"
        )
    raise ValueError(
        f"structure state {name} is unknown; initialization_policy='unknown' "
        "prohibits candidate state updates"
    )


def structure_step(
    state: GreenhouseState,
    disturbance: Disturbance,
    *,
    heat_input_w_m2: float,
    solar_input_w_m2: float,
    dt_s: float,
    parameters: StructureModelParameters,
) -> StructureStepResult:
    """Advance a candidate structure model and return explicit air-boundary heat."""

    if dt_s <= 0.0:
        raise ValueError("dt_s must be positive")
    if parameters.mode == STRUCTURE_DISABLED:
        return StructureStepResult({}, 0.0, 0.0, {}, {"structure_model": STRUCTURE_DISABLED})
    if parameters.initialization_policy == "unknown":
        raise ValueError(
            "initialization_policy='unknown' prohibits thermal-structure state updates"
        )

    t_air = state.air_temperature_c
    t_out = disturbance.outdoor_temperature_c
    if parameters.mode == LUMPED_STRUCTURE:
        state_was_missing = state.structure_temperature_c is None
        t_structure = _initial_temperature(state, "structure_temperature_c", parameters)
        k_air = float(parameters.air_structure_conductance_w_m2_k)
        k_out = float(parameters.structure_outdoor_conductance_w_m2_k)
        c = float(parameters.structure_capacity_j_m2_k)
        air_flux = k_air * (t_structure - t_air)
        outdoor_loss = k_out * (t_structure - t_out)
        node_input = max(0.0, heat_input_w_m2) * parameters.structure_input_fraction
        next_structure = _require_temperature_in_bounds(
            t_structure + dt_s * (node_input - air_flux - outdoor_loss) / c,
            parameters,
            state_name="structure_temperature_c",
            stage="updated",
        )
        return StructureStepResult(
            {"structure_temperature_c": next_structure},
            air_flux,
            outdoor_loss,
            {"structure_to_air": air_flux, "structure_to_outdoor": outdoor_loss},
            {
                "structure_model": LUMPED_STRUCTURE,
                "initialization_policy": parameters.initialization_policy,
                "initialization_source": (
                    "air_temperature_candidate_prior"
                    if state_was_missing and parameters.initialization_policy == "from_air_temperature"
                    else "populated_state_value_source_unverified"
                    if parameters.initialization_policy == "from_observation"
                    else "carried_state_value"
                ),
                "structure_temperature_c": next_structure,
                "structure_air_heat_flux_w_m2": air_flux,
                "structure_outdoor_loss_w_m2": outdoor_loss,
                "structure_input_w_m2": node_input,
                "air_direct_input_w_m2": max(0.0, heat_input_w_m2 + solar_input_w_m2 - node_input),
            },
            structure_input_w_m2=node_input,
            air_direct_input_w_m2=max(0.0, heat_input_w_m2 + solar_input_w_m2 - node_input),
        )

    state_names = (
        "glass_temperature_c",
        "top_air_temperature_c",
        "canopy_temperature_c",
        "floor_temperature_c",
        "thermal_screen_temperature_c",
    )
    missing_initial_states = [name for name in state_names if getattr(state, name, None) is None]
    temperatures = {
        "glass_temperature_c": _initial_temperature(state, "glass_temperature_c", parameters),
        "top_air_temperature_c": _initial_temperature(state, "top_air_temperature_c", parameters),
        "canopy_temperature_c": _initial_temperature(state, "canopy_temperature_c", parameters),
        "floor_temperature_c": _initial_temperature(state, "floor_temperature_c", parameters),
        "thermal_screen_temperature_c": _initial_temperature(state, "thermal_screen_temperature_c", parameters),
    }
    screen_fraction = max(0.0, min(1.0, state.energy_screen_position_pct / 100.0))
    k_air_top = float(parameters.air_top_air_exchange_m3_m2_s) * 1.2 * 1005.0
    k_air_top *= 1.0 + screen_fraction
    q_air_top = k_air_top * (temperatures["top_air_temperature_c"] - t_air)
    q_air_glass = float(parameters.air_glass_conductance_w_m2_k) * (temperatures["glass_temperature_c"] - t_air)
    q_air_canopy = float(parameters.canopy_air_conductance_w_m2_k) * (temperatures["canopy_temperature_c"] - t_air)
    q_air_floor = float(parameters.floor_air_conductance_w_m2_k) * (temperatures["floor_temperature_c"] - t_air)
    q_air_screen = float(parameters.screen_air_exchange_coefficient) * (temperatures["thermal_screen_temperature_c"] - t_air) * (1.0 - screen_fraction)
    q_glass_out = float(parameters.glass_outdoor_conductance_w_m2_k) * (temperatures["glass_temperature_c"] - t_out)
    q_floor_out = float(parameters.floor_outdoor_conductance_w_m2_k) * (temperatures["floor_temperature_c"] - t_out)
    fractions = parameters.node_input_fractions
    inputs = {
        "glass": max(0.0, solar_input_w_m2) * fractions["glass"],
        "canopy": max(0.0, heat_input_w_m2) * fractions["canopy"],
        "floor": max(0.0, heat_input_w_m2) * fractions["floor"],
        "screen": max(0.0, heat_input_w_m2) * fractions["screen"],
        "top_air": max(0.0, heat_input_w_m2) * fractions["top_air"],
    }
    capacities = {
        "glass_temperature_c": float(parameters.glass_capacity_j_m2_k),
        "top_air_temperature_c": 1.2 * float(parameters.top_air_volume_m3_m2) * 1005.0,
        "canopy_temperature_c": float(parameters.canopy_capacity_j_m2_k),
        "floor_temperature_c": float(parameters.floor_capacity_j_m2_k),
        "thermal_screen_temperature_c": float(parameters.screen_capacity_j_m2_k),
    }
    net = {
        "glass_temperature_c": inputs["glass"] - q_air_glass - q_glass_out,
        "top_air_temperature_c": inputs["top_air"] - q_air_top,
        "canopy_temperature_c": inputs["canopy"] - q_air_canopy,
        "floor_temperature_c": inputs["floor"] - q_air_floor - q_floor_out,
        "thermal_screen_temperature_c": inputs["screen"] - q_air_screen,
    }
    next_temperatures = {
        name: _require_temperature_in_bounds(
            temperatures[name] + dt_s * net[name] / capacities[name],
            parameters,
            state_name=name,
            stage="updated",
        )
        for name in temperatures
    }
    air_flux = q_air_top + q_air_glass + q_air_canopy + q_air_floor + q_air_screen
    outdoor_loss = q_glass_out + q_floor_out
    return StructureStepResult(
        next_temperatures,
        air_flux,
        outdoor_loss,
        {
            "top_air_to_air": q_air_top,
            "glass_to_air": q_air_glass,
            "canopy_to_air": q_air_canopy,
            "floor_to_air": q_air_floor,
            "screen_to_air": q_air_screen,
            "glass_to_outdoor": q_glass_out,
            "floor_to_outdoor": q_floor_out,
        },
        {
            "structure_model": MULTI_NODE_CANDIDATE,
            "initialization_policy": parameters.initialization_policy,
            "initialization_source": (
                "air_temperature_candidate_prior"
                if missing_initial_states and parameters.initialization_policy == "from_air_temperature"
                else "populated_state_values_source_unverified"
                if parameters.initialization_policy == "from_observation"
                else "carried_state_values"
            ),
            "structure_air_heat_flux_w_m2": air_flux,
            "structure_outdoor_loss_w_m2": outdoor_loss,
            "structure_input_glass_w_m2": inputs["glass"],
            "structure_input_canopy_w_m2": inputs["canopy"],
            "structure_input_floor_w_m2": inputs["floor"],
            "structure_input_screen_w_m2": inputs["screen"],
            "structure_input_top_air_w_m2": inputs["top_air"],
            "air_direct_input_w_m2": max(0.0, heat_input_w_m2 + solar_input_w_m2 - sum(inputs.values())),
            **next_temperatures,
        },
        structure_input_w_m2=inputs["glass"] + inputs["canopy"] + inputs["floor"] + inputs["screen"] + inputs["top_air"],
        air_direct_input_w_m2=max(0.0, heat_input_w_m2 + solar_input_w_m2 - sum(inputs.values())),
    )
