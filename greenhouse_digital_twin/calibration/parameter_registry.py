"""Auditable parameter registry for shared and compartment-specific values."""

from __future__ import annotations

from dataclasses import dataclass, asdict
import json
from pathlib import Path
from typing import Any, Iterable


@dataclass(frozen=True)
class ParameterDefinition:
    name: str
    value: float
    unit: str
    scope: str
    source: str
    description: str
    lower_bound: float | None = None
    upper_bound: float | None = None
    calibrated: bool = False
    status: str = "placeholder"
    evidence: str = ""

    def __post_init__(self) -> None:
        if self.scope not in {"shared", "crop_by_compartment", "observation"}:
            raise ValueError(f"unsupported parameter scope: {self.scope}")
        if self.status not in {"placeholder", "data_initialized", "diagnostic_boundary", "calibrated"}:
            raise ValueError(f"unsupported parameter status: {self.status}")
        if self.status == "calibrated" and not self.calibrated:
            raise ValueError(f"calibrated parameter must set calibrated=True: {self.name}")
        if self.lower_bound is not None and self.value < self.lower_bound:
            raise ValueError(f"{self.name} is below lower bound")
        if self.upper_bound is not None and self.value > self.upper_bound:
            raise ValueError(f"{self.name} is above upper bound")


class ParameterRegistry:
    def __init__(self, definitions: Iterable[ParameterDefinition] = ()):
        self._definitions = {definition.name: definition for definition in definitions}

    def add(self, definition: ParameterDefinition) -> None:
        if definition.name in self._definitions:
            raise ValueError(f"duplicate parameter: {definition.name}")
        self._definitions[definition.name] = definition

    def get(self, name: str) -> ParameterDefinition:
        return self._definitions[name]

    def values(self) -> tuple[ParameterDefinition, ...]:
        return tuple(self._definitions[name] for name in sorted(self._definitions))

    def to_dict(self) -> dict[str, Any]:
        return {"schema": "parameter-registry-v1", "parameters": [asdict(item) for item in self.values()]}

    def write_json(self, path: Path) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def default_registry() -> ParameterRegistry:
    return ParameterRegistry(
        [
            ParameterDefinition("air_density_kg_m3", 1.2, "kg m-3", "shared", "V1 physical prior", "Indoor air density used for sensible and moisture balances", 0.8, 1.5, evidence="Engineering prior; temperature/pressure dependence not yet modeled."),
            ParameterDefinition("air_heat_capacity_j_kg_k", 1005.0, "J kg-1 K-1", "shared", "V1 physical prior", "Specific heat capacity of air", 900.0, 1200.0, evidence="Engineering prior; composition dependence not identified from AGC."),
            ParameterDefinition("latent_heat_vaporization_j_kg", 2_450_000.0, "J kg-1", "shared", "V1 physical prior", "Latent heat carried by crop transpiration", 2_000_000.0, 3_000_000.0, evidence="Physical water-vapor energy coupling; not separately identified from AGC."),
            ParameterDefinition("effective_air_volume_m3_m2", 3.0, "m3 m-2", "shared", "V1 structural placeholder", "Effective air volume per floor area", 0.5, 20.0, evidence="Not directly observed in AGC; impacts humidity and CO2 capacity."),
            ParameterDefinition("outdoor_pressure_pa", 101325.0, "Pa", "shared", "V1 physical prior", "Pressure used in psychrometric conversions", 80_000.0, 110_000.0, evidence="No site pressure channel in AGC; standard pressure prior."),
            ParameterDefinition("screen_heat_loss_reduction", 0.35, "1", "shared", "V1 structural placeholder", "Energy-screen reduction of envelope heat loss", 0.0, 1.0, evidence="Engineering placeholder; screen material properties not supplied."),
            ParameterDefinition("co2_air_capacity_kg_m2_ppm", 1.8e-6, "kg m-2 ppm-1", "shared", "V1 physical prior", "Effective air CO2 mass capacity per ppm", 1e-7, 1e-4, evidence="Physical-capacity diagnostic; AGC dosage replay currently uses a separate effective conversion."),
            ParameterDefinition("co2_injection_scale_ppm_s", 0.12, "ppm s-1 per normalized request", "shared", "V1 structural placeholder", "Command-side normalized CO2 injection scale", 0.0, 10.0, evidence="No direct gas mass-flow command is available in AGC."),
            ParameterDefinition("co2_ventilation_multiplier", 1.0, "1", "shared", "V1 structural placeholder", "Effective CO2 exchange multiplier on the physical ventilation fraction", 0.0, 3.0, evidence="Shared airflow is a structural prior; CO2 sensor mixing and effective exchange remain unidentified."),
            ParameterDefinition("co2_ventilation_gain_s_inv", 0.0, "s-1 per opening fraction", "shared", "V1 optional effective mapping", "Optional effective CO2 exchange gain from measured window opening; zero disables this mapping", 0.0, 0.1, evidence="Window position does not uniquely identify gas exchange; candidate remains disabled until full trajectory validation supports it."),
            ParameterDefinition("unresolved_heat_flux_w_m2", 0.0, "W m-2", "shared", "diagnostic unresolved-flux candidate", "Explicit shared additive heat residual candidate; zero in the runtime base profile", -500.0, 500.0, evidence="Estimated only from one-step innovations; must pass temporal holdout before any promotion."),
            ParameterDefinition("unresolved_moisture_flux_kg_m2_s", 0.0, "kg m-2 s-1", "shared", "diagnostic unresolved-flux candidate", "Explicit shared additive moisture residual candidate; zero in the runtime base profile", -1.0e-4, 1.0e-4, evidence="Estimated only from one-step innovations; must pass temporal holdout before any promotion."),
            ParameterDefinition("unresolved_co2_flux_ppm_s", 0.0, "ppm s-1", "shared", "diagnostic unresolved-flux candidate", "Explicit shared additive CO2 residual candidate; zero in the runtime base profile", -10.0, 10.0, evidence="Estimated only from one-step innovations; must pass temporal holdout before any promotion."),
            ParameterDefinition("unresolved_co2_flux_par_gain_ppm_s_per_umol", 0.0, "ppm s-1 per umol m-2 s-1", "shared", "diagnostic conditioned CO2-flux candidate", "PAR-conditioned additive CO2 residual flux", -0.01, 0.01, evidence="Diagnostic only; no direct unmodeled source measurement."),
            ParameterDefinition("unresolved_co2_flux_opening_gain_ppm_s_per_fraction", 0.0, "ppm s-1", "shared", "diagnostic conditioned CO2-flux candidate", "Opening-conditioned additive CO2 residual flux", -10.0, 10.0, evidence="Diagnostic only; not a replacement for airflow identification."),
            ParameterDefinition("thermal_ventilation_multiplier", 1.0, "1", "shared", "V1 structural placeholder", "Effective sensible-heat exchange multiplier on the physical ventilation fraction", 0.0, 3.0, evidence="Window position and wind do not uniquely identify indoor sensible-air exchange; candidate must be validated jointly with climate variables."),
            ParameterDefinition("thermal_ventilation_gain_w_m2_k", 0.0, "W m-2 K-1", "shared", "V1 optional effective mapping", "Optional opening-and-wind sensible exchange coefficient; zero disables this mapping", 0.0, 100.0, evidence="Candidate mapping follows the bounded thermal diagnostic; not active until full trajectory validation supports it."),
            ParameterDefinition("root_zone_drain_fraction", 0.25, "day-1", "shared", "V1 structural placeholder", "Natural root-zone drainage fraction", 0.0, 2.0, evidence="Root-zone drainage is modeled but substrate hydraulic parameters are not identified."),
            ParameterDefinition("root_zone_water_capacity", 0.30, "m3 m-3", "crop_by_compartment", "V1 structural placeholder", "Root-zone water state capacity", 0.01, 1.0, evidence="No common substrate calibration has been accepted."),
            ParameterDefinition("root_zone_effective_depth_m", 0.20, "m", "crop_by_compartment", "V1 structural placeholder", "Effective root-zone depth converting volumetric water content to kg m-2 storage", 0.001, 2.0, evidence="Required unit conversion prior; substrate depth and water-content semantics are not jointly identified from AGC."),
            ParameterDefinition("root_zone_drainage_onset_fraction", 0.20, "m3 m-3", "crop_by_compartment", "V1 structural placeholder", "Volumetric root-zone water content above which gravity drainage begins", 0.0, 1.0, evidence="Hydraulic onset prior; substrate retention curve and field-capacity metadata are not identified from AGC."),
            ParameterDefinition("thermal_capacity_j_m2_k", 12_000_000.0, "J m-2 K-1", "shared", "V1 structural placeholder", "Effective greenhouse thermal capacity", 1e5, 1e9, evidence="Not yet accepted as an AGC-calibrated value."),
            ParameterDefinition("thermal_storage_capacity_j_m2_k", 0.0, "J m-2 K-1", "shared", "V1 optional structural candidate", "Optional structure/crop thermal storage capacity; zero disables the second node", 0.0, 1e9, evidence="Optional two-node candidate; not active in the current runtime profile."),
            ParameterDefinition("air_structure_coupling_w_m2_k", 0.0, "W m-2 K-1", "shared", "V1 optional structural candidate", "Optional air-to-structure thermal coupling", 0.0, 1e4, evidence="Optional two-node candidate; not active in the current runtime profile."),
            ParameterDefinition("thermal_input_to_air_fraction", 1.0, "1", "shared", "V1 optional structural candidate", "Fraction of sensible gains entering the air node in the two-node model", 0.0, 1.0, evidence="Optional two-node candidate; not active in the current runtime profile."),
            ParameterDefinition("envelope_heat_loss_w_m2_k", 2.5, "W m-2 K-1", "shared", "V1 structural placeholder", "Effective envelope heat-loss coefficient", 0.0, 100.0, evidence="Thermal diagnostic fit hit its upper bound; structural review required."),
            ParameterDefinition("heat_emission_gain", 0.0, "1", "shared", "AGC weather/heat_emission", "Gain applied to signed outdoor pyrgeometer heat-emission flux", 0.0, 2.0, evidence="AGC channel_info identifies a W m-2 pyrgeometer measurement; transfer to the indoor air node remains an unvalidated candidate."),
            ParameterDefinition("cover_transmission", 0.72, "1", "shared", "V1 structural placeholder", "Short-wave cover transmission", 0.0, 1.0, evidence="Kept separate from descriptive PAR regression."),
            ParameterDefinition("solar_heat_gain_fraction", 0.35, "1", "shared", "docs/results/observed_output_profile_comparison_v1.json", "Effective fraction of outdoor global radiation entering the air-energy balance", 0.0, 1.0, status="data_initialized", evidence="Exploratory trajectory initialization; intentionally separated from optical PAR transmission."),
            ParameterDefinition("humidity_ventilation_gain_s_inv", 0.0001, "s-1 per opening fraction", "shared", "docs/results/humidity_calibration_v1.json", "Effective moisture exchange gain from measured window opening", 0.0, 0.01, status="data_initialized", evidence="Pooled bounded diagnostic initialization; distinct from thermal airflow and not final calibrated value."),
            ParameterDefinition("par_from_global_radiation", 0.85, "umol m-2 s-1 per W m-2", "shared", "docs/results/radiation_audit_v1.json", "Conversion from outdoor global radiation before cover transmission", 0.0, 10.0, status="data_initialized", evidence="Rounded from pooled AGC descriptive coefficient; not causal optical calibration."),
            ParameterDefinition("led_max_ppfd_umol_m2_s", 180.0, "umol m-2 s-1", "shared", "docs/results/radiation_audit_v1.json", "LED PPFD at 100 percent activation", 0.0, 2000.0, status="data_initialized", evidence="Rounded from pooled AGC activation coefficient; sensor-position effects remain unresolved."),
            ParameterDefinition("co2_dosage_to_ppm_m2_kg", 200_000.0, "ppm m2 kg-1", "shared", "docs/results/co2_calibration_v1.json", "Effective AGC dosage-to-concentration conversion", 0.0, 1e6, status="data_initialized", evidence="Non-boundary one-step dosage fit; not a gas-system specification."),
            ParameterDefinition("co2_injection_retention_efficiency", 0.36, "1", "shared", "docs/results/co2_flux_semantics_audit_v1.json", "Retained fraction of metered CO2 dosage after converting through modeled air capacity", 0.0, 1.0, status="data_initialized", evidence="Explicitly represents the 0.36 efficiency implied by the current effective conversion and physical air-capacity prior; not independently identified."),
            ParameterDefinition("co2_ventilation_opening_saturation", 0.0, "1", "shared", "V1 optional CO2 structure candidate", "Effective CO2 exchange saturation as window opening increases", 0.0, 100.0, evidence="Diagnostic candidate motivated by CO2 residual stratification; zero disables the term and no runtime promotion has occurred."),
            ParameterDefinition("co2_canopy_exchange_s_inv", 0.0, "s-1", "shared", "V1 optional CO2 mixing candidate", "Exchange rate between greenhouse air and canopy-zone CO2 nodes", 0.0, 0.1, evidence="Diagnostic two-node mixing structure motivated by persistent CO2 residuals; zero disables it and canopy concentration is not directly observed."),
            ParameterDefinition("observed_pipe_heat_gain_w_m2_k", 250.0 / 45.0, "W m-2 K-1", "shared", "V1 observed-output mapping", "Effective measured pipe-temperature to heat-flux mapping", 0.0, 100.0, evidence="Explicit mapping; current value is not formally calibrated."),
            ParameterDefinition("observed_heating_energy_efficiency", 1.0, "1", "observation", "docs/results/observed_heating_input_validation_v1.json", "Fraction of published per-area interval heating energy treated as effective greenhouse heat in observed-output replay", 0.0, 1.0, evidence="The AGC heating channel is per-area interval energy by exact identity with the published pipe-rail derivation; effective transfer efficiency remains a provisional scenario choice."),
            ParameterDefinition("crop_transpiration_coeff_kg_m2_s_pa", 1.2e-10, "kg m-2 s-1 Pa-1", "crop_by_compartment", "V1 structural placeholder", "Canopy transpiration coefficient", 0.0, 1e-6, evidence="Humidity fit gains hit zero; not accepted as calibrated."),
            ParameterDefinition("photosynthesis_scale_ppm_s", 0.0006, "ppm s-1 per LAI and PPFD factor", "crop_by_compartment", "V1 structural placeholder", "Simplified photosynthesis scale", 0.0, 1.0, evidence="CO2 fit gain hit zero; not accepted as calibrated."),
            ParameterDefinition("canopy_extinction_coefficient", 0.7, "1", "crop_by_compartment", "V1 Beer-Lambert structural prior", "Canopy light-extinction coefficient used to derive absorbed PPFD", 0.0, 3.0, evidence="AGC has no direct absorbed-PAR measurement; value remains provisional."),
            ParameterDefinition("ventilation_max_air_changes_per_hour", 30.0, "h-1", "shared", "V1 structural placeholder", "Natural ventilation rate scale; not an enforced maximum", 0.0, 200.0, evidence="The runtime multiplies by this scale but does not clamp final ACH to it; opening-to-airflow mapping is not directly measured."),
            ParameterDefinition("ventilation_wind_gain", 0.7, "s m-1", "shared", "V1 structural placeholder", "Wind-speed coefficient in the natural ventilation mapping", 0.0, 10.0, evidence="Unit assignment required by the implemented formula so wind_gain × wind_speed is dimensionless; numerical value remains an uncalibrated placeholder."),
            ParameterDefinition("ventilation_buoyancy_gain", 0.15, "K-0.5", "shared", "V1 structural placeholder", "Square-root temperature-difference coefficient in the natural ventilation mapping", 0.0, 10.0, evidence="Unit assignment required by the implemented formula so buoyancy_gain × sqrt(abs(indoor-outdoor temperature)) is dimensionless; numerical value remains an uncalibrated placeholder."),
            ParameterDefinition("ventilation_max_opening_rate_pct_per_s", 0.0, "% s-1", "shared", "V1 actuator prior", "Natural-ventilation opening slew limit; zero means instantaneous response", 0.0, 100.0, evidence="No direct command response stream is available in AGC; zero is an explicit immediate-response base assumption."),
            ParameterDefinition("ventilation_response_time_constant_s", 0.0, "s", "shared", "V1 actuator prior", "Natural-ventilation opening response time constant; zero means no first-order lag", 0.0, 100_000.0, evidence="No direct command response stream is available in AGC."),
            ParameterDefinition("ventilation_efficiency", 1.0, "1", "shared", "V1 actuator prior", "Natural-ventilation effective flow efficiency", 0.0, 1.0, evidence="No direct airflow meter is available in AGC."),
            ParameterDefinition("ventilation_saturation_gain", 0.0, "1", "shared", "V1 actuator prior", "Natural-ventilation opening saturation gain", 0.0, 100.0, evidence="Optional nonlinear airflow limitation; zero disables it."),
            ParameterDefinition("heating_max_heat_w_m2", 250.0, "W m-2", "shared", "V1 actuator prior", "Maximum command-side heating flux", 0.0, 2000.0, evidence="Equipment capacity prior; not identified from direct commands."),
            ParameterDefinition("heating_efficiency", 0.95, "1", "shared", "V1 actuator prior", "Command-side heating efficiency", 0.0, 1.0, evidence="Equipment efficiency prior."),
            ParameterDefinition("heating_time_constant_s", 900.0, "s", "shared", "V1 actuator prior", "Heating pipe first-order response time", 1.0, 100_000.0, evidence="Actuator response prior; measured pipe output is not a command response experiment."),
            ParameterDefinition("heating_max_request_rate_per_s", 1.0 / 600.0, "s-1", "shared", "V1 actuator prior", "Heating request slew limit", 0.0, 1.0, evidence="Engineering constraint prior."),
            ParameterDefinition("led_max_electrical_w_m2", 200.0, "W m-2", "shared", "V1 actuator prior", "Maximum LED electrical power", 0.0, 2000.0, evidence="Equipment capacity prior."),
            ParameterDefinition("led_heat_fraction", 0.35, "1", "shared", "V1 actuator prior", "LED electrical power converted to heat", 0.0, 1.0, evidence="Engineering placeholder."),
            ParameterDefinition("led_response_time_constant_s", 0.0, "s", "shared", "V1 actuator prior", "LED activation response time constant; zero means immediate response", 0.0, 100_000.0, evidence="AGC exposes measured activation but not a reliable command stream."),
            ParameterDefinition("led_efficiency", 1.0, "1", "shared", "V1 actuator prior", "LED electrical-to-optical effectiveness", 0.0, 1.0, evidence="Sensor placement and fixture efficiency are not separately identified."),
            ParameterDefinition("led_saturation_activation_pct", 100.0, "%", "shared", "V1 actuator prior", "LED activation saturation limit", 0.0, 100.0, evidence="Explicit command saturation boundary."),
            ParameterDefinition("screen_max_rate_pct_per_s", 0.25, "% s-1", "shared", "V1 actuator prior", "Screen position slew limit", 0.0, 100.0, evidence="Actuator constraint prior."),
            ParameterDefinition("energy_screen_transmission_reduction", 0.55, "1", "shared", "V1 actuator prior", "Energy-screen short-wave transmission reduction", 0.0, 1.0, evidence="Screen optical placeholder."),
            ParameterDefinition("blackout_screen_transmission_reduction", 0.85, "1", "shared", "V1 actuator prior", "Blackout-screen short-wave transmission reduction", 0.0, 1.0, evidence="Screen optical placeholder."),
            ParameterDefinition("screen_efficiency", 1.0, "1", "shared", "V1 actuator prior", "Screen position actuation effectiveness", 0.0, 1.0, evidence="No direct screen command response stream is available in AGC."),
            ParameterDefinition("screen_saturation_position_pct", 100.0, "%", "shared", "V1 actuator prior", "Screen position saturation limit", 0.0, 100.0, evidence="Explicit position boundary."),
            ParameterDefinition("co2_max_request_rate_per_s", 1.0 / 600.0, "s-1", "shared", "V1 actuator prior", "CO2 request slew limit", 0.0, 1.0, evidence="Engineering constraint prior."),
            ParameterDefinition("co2_max_injection_request", 1.0, "1", "shared", "V1 actuator prior", "Maximum normalized CO2 request", 0.0, 1.0, evidence="Normalized command boundary."),
            ParameterDefinition("co2_actuator_efficiency", 1.0, "1", "shared", "V1 actuator prior", "CO2 actuator delivery efficiency", 0.0, 1.0, evidence="No direct gas mass-flow command is available in AGC."),
            ParameterDefinition("co2_actuator_saturation_request", 1.0, "1", "shared", "V1 actuator prior", "CO2 actuator nonlinear saturation scale", 1.0, 100.0, evidence="Explicit optional delivery saturation; one means no additional saturation."),
            ParameterDefinition("action_max_heating_request", 1.0, "1", "shared", "V1 action boundary", "Maximum normalized heating command", 0.0, 1.0, evidence="Normalized physical-command boundary."),
            ParameterDefinition("irrigation_max_flow_kg_m2_s", 1.0e-5, "kg m-2 s-1", "shared", "V1 actuator prior", "Maximum irrigation flow", 0.0, 1.0, evidence="Hydraulic prior; no reliable flow-meter calibration."),
            ParameterDefinition("irrigation_max_duration_s", 900.0, "s", "shared", "V1 actuator prior", "Maximum irrigation duration", 0.0, 100_000.0, evidence="Command boundary prior."),
            ParameterDefinition("irrigation_response_time_constant_s", 0.0, "s", "shared", "V1 actuator prior", "Irrigation pulse response time constant; zero means immediate hydraulic response", 0.0, 100_000.0, evidence="No direct valve command response stream is available in AGC."),
            ParameterDefinition("irrigation_efficiency", 1.0, "1", "shared", "V1 actuator prior", "Irrigation delivery efficiency", 0.0, 1.0, evidence="No reliable flow-meter calibration is available in AGC."),
            ParameterDefinition("irrigation_saturation_flow_fraction", 1.0, "1", "shared", "V1 actuator prior", "Irrigation flow saturation fraction", 0.0, 1.0, evidence="Explicit hydraulic capacity boundary."),
            ParameterDefinition("crop_maximum_biomass_growth_kg_m2_s", 2.0e-8, "kg m-2 s-1", "crop_by_compartment", "V1 crop prior", "Maximum simplified biomass growth rate", 0.0, 1.0e-4, evidence="Closure prior; not a yield calibration."),
            ParameterDefinition("crop_reference_ppfd_umol_m2_s", 500.0, "umol m-2 s-1", "crop_by_compartment", "V1 crop prior", "Reference PPFD for simplified growth", 1.0, 5000.0, evidence="Closure prior."),
            ParameterDefinition("crop_co2_half_saturation_ppm", 300.0, "ppm", "crop_by_compartment", "V1 crop prior", "CO2 half-saturation for simplified growth", 0.0, 5000.0, evidence="Closure prior."),
            ParameterDefinition("crop_specific_leaf_area_m2_kg", 18.0, "m2 kg-1", "crop_by_compartment", "V1 crop prior", "Specific leaf area for simplified LAI state", 0.0, 200.0, evidence="Closure prior."),
            ParameterDefinition("crop_max_lai", 8.0, "1", "crop_by_compartment", "V1 crop prior", "Maximum simplified LAI", 0.0, 30.0, evidence="Closure prior."),
            ParameterDefinition("crop_maintenance_fraction_per_day", 0.003, "day-1", "crop_by_compartment", "V1 crop prior", "Simplified daily maintenance fraction", 0.0, 1.0, evidence="Closure prior."),
        ]
    )
