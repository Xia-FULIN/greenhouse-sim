from datetime import datetime, timezone

import pytest

from greenhouse_digital_twin.climate.physics import (
    ClimateParameters,
    crop_transpiration_kg_m2_s,
    update_climate_state,
)
from greenhouse_digital_twin.core.simulator import GreenhouseSimulator, SimulatorParameters
from greenhouse_digital_twin.data.schema import Action, Disturbance, GreenhouseState


def test_root_zone_overflow_is_reported_as_drainage():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 500.0, 100.0, root_zone_water_fraction=0.29, canopy_lai=0.0)
    weather = Disturbance(timestamp, 20.0, 60.0, 0.0, 0.0)
    next_state, diagnostics = update_climate_state(
        state,
        weather,
        {"irrigation_water_kg_m2": 0.05, "indoor_par_umol_m2_s": 0.0},
        300.0,
        ClimateParameters(root_zone_effective_depth_m=0.00001),
    )
    assert next_state.root_zone_water_fraction == 0.30
    assert diagnostics["root_zone_drainage_kg_m2"] > 0.0
    assert abs(diagnostics["root_zone_water_balance_residual_kg_m2_s"]) < 1e-15


def test_root_zone_fraction_uses_depth_and_density_conversion():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.01, 500.0, 100.0, root_zone_water_fraction=0.15, canopy_lai=0.0)
    weather = Disturbance(timestamp, 20.0, 60.0, 0.0, 0.0)
    parameters = ClimateParameters(root_zone_effective_depth_m=0.20, root_zone_drain_fraction=0.0)
    next_state, diagnostics = update_climate_state(
        state, weather, {"irrigation_water_kg_m2": 0.009, "indoor_par_umol_m2_s": 0.0}, 900.0, parameters
    )
    expected = 0.15 + 0.009 / (1000.0 * 0.20)
    assert abs(next_state.root_zone_water_fraction - expected) < 1e-12
    assert abs(diagnostics["root_zone_storage_kg_m2"] - expected * 1000.0 * 0.20) < 1e-12
    assert diagnostics["root_zone_drainage_kg_m2"] == 0.0


def test_gravity_drainage_only_acts_above_onset_fraction():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    weather = Disturbance(timestamp, 20.0, 60.0, 0.0, 0.0)
    parameters = ClimateParameters(root_zone_drain_fraction=1.0, root_zone_drainage_onset_fraction=0.20)
    below, below_diagnostics = update_climate_state(
        GreenhouseState(timestamp, 20.0, 0.01, 500.0, 0.0, root_zone_water_fraction=0.15, canopy_lai=0.0),
        weather, {"indoor_par_umol_m2_s": 0.0}, 86400.0, parameters
    )
    above, above_diagnostics = update_climate_state(
        GreenhouseState(timestamp, 20.0, 0.01, 500.0, 0.0, root_zone_water_fraction=0.25, canopy_lai=0.0),
        weather, {"indoor_par_umol_m2_s": 0.0}, 86400.0, parameters
    )
    assert below_diagnostics["root_zone_natural_drainage_kg_m2"] == 0.0
    assert above_diagnostics["root_zone_natural_drainage_kg_m2"] > 0.0
    assert below.root_zone_water_fraction == 0.15
    assert above.root_zone_water_fraction < 0.25


@pytest.mark.parametrize("irrigation", [0.0, 0.0005])
def test_water_limited_transpiration_matches_air_and_root_balances(irrigation):
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 24.0, 0.004, 500.0, 0.0, root_zone_water_fraction=0.001, canopy_lai=2.0)
    weather = Disturbance(timestamp, 24.0, 50.0, 0.0, 0.0)
    # Thin effective store + high demand exposes the depletion bound in one short substep.
    parameters = ClimateParameters(root_zone_effective_depth_m=0.001, crop_transpiration_coeff_kg_m2_s_pa=5.0e-6)
    dt = 30.0
    initial_water = 0.001  # 1000 kg/m³ × 0.001 m × 0.001
    demand = crop_transpiration_kg_m2_s(state, parameters) * dt
    assert demand > initial_water + irrigation

    next_state, diagnostics = update_climate_state(
        state, weather, {"irrigation_water_kg_m2": irrigation}, dt, parameters
    )
    realized = initial_water + irrigation
    assert next_state.root_zone_water_fraction == 0.0
    assert diagnostics["transpiration_kg_m2_s"] * dt == pytest.approx(realized)
    assert diagnostics["root_zone_unmet_demand_kg_m2"] == pytest.approx(demand - realized)
    assert diagnostics["root_zone_water_balance_residual_kg_m2_s"] == pytest.approx(0.0, abs=1e-15)
    assert diagnostics["condensation_kg_m2_s"] == 0.0
    dry_air_mass = parameters.air_density_kg_m3 * parameters.effective_air_volume_m3_m2
    assert (next_state.humidity_ratio - state.humidity_ratio) * dry_air_mass == pytest.approx(realized)
    latent_energy = realized * parameters.latent_heat_vaporization_j_kg
    assert diagnostics["latent_heat_loss_w_m2"] * dt == pytest.approx(latent_energy)
    assert (state.air_temperature_c - next_state.air_temperature_c) * parameters.thermal_capacity_j_m2_k == pytest.approx(
        latent_energy
    )


def test_large_gravity_step_cannot_drain_below_onset():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.006, 500.0, 0.0, root_zone_water_fraction=0.25)
    weather = Disturbance(timestamp, 20.0, 50.0, 0.0, 0.0)
    parameters = ClimateParameters(root_zone_drain_fraction=1.0)
    next_state, diagnostics = update_climate_state(state, weather, {}, 3.0 * 86_400.0, parameters)

    assert next_state.root_zone_water_fraction == pytest.approx(parameters.root_zone_drainage_onset_fraction)
    assert diagnostics["root_zone_natural_drainage_kg_m2"] == pytest.approx(10.0)
    assert diagnostics["root_zone_drainage_kg_m2"] == 0.0
    assert diagnostics["root_zone_unmet_demand_kg_m2"] == 0.0
    assert diagnostics["root_zone_water_balance_residual_kg_m2_s"] == pytest.approx(0.0, abs=1e-15)


def test_command_step_accumulates_root_zone_overflow_and_gravity_drainage():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 20.0, 0.006, 500.0, 0.0, root_zone_water_fraction=0.30)
    weather = Disturbance(timestamp, 20.0, 50.0, 0.0, 0.0)
    climate = ClimateParameters(
        root_zone_effective_depth_m=0.003,
        root_zone_drain_fraction=1.0,
        crop_transpiration_coeff_kg_m2_s_pa=0.0,
    )
    sim = GreenhouseSimulator(SimulatorParameters(climate=climate, internal_substep_s=30.0))
    result = sim.step(state, Action(irrigation_duration_s=90.0), weather, dt=90.0)
    d = result.diagnostics

    # Every substep starts at capacity (irrigation exceeds gravity drainage).
    expected_gravity = 1000.0 * 0.003 * (0.30 - 0.20) * 90.0 / 86_400.0
    assert d["substeps"] == 3
    assert result.next_state.root_zone_water_fraction == pytest.approx(0.30)
    assert d["root_zone_natural_drainage_kg_m2"] == pytest.approx(expected_gravity)
    assert d["root_zone_drainage_kg_m2"] == pytest.approx(d["irrigation_water_kg_m2"] - expected_gravity)
    assert d["root_zone_balance_residual_abs_kg_m2"] == pytest.approx(0.0, abs=1e-15)


def test_command_step_retains_earlier_unmet_transpiration():
    timestamp = datetime(2024, 1, 1, tzinfo=timezone.utc)
    state = GreenhouseState(timestamp, 24.0, 0.004, 500.0, 0.0, root_zone_water_fraction=0.001, canopy_lai=2.0)
    weather = Disturbance(timestamp, 24.0, 50.0, 0.0, 0.0)
    parameters = ClimateParameters(root_zone_effective_depth_m=0.001, crop_transpiration_coeff_kg_m2_s_pa=5.0e-6)
    sim = GreenhouseSimulator(SimulatorParameters(climate=parameters, internal_substep_s=30.0))
    result = sim.step(state, Action(), weather, dt=90.0)
    d = result.diagnostics

    # Demand in the first substep exhausts the store; subsequent dry
    # substeps have zero demand under the existing water-stress law.
    expected_unmet = crop_transpiration_kg_m2_s(state, parameters) * 30.0 - 0.001
    assert expected_unmet > 0.0
    assert result.next_state.diagnostics["root_zone_unmet_demand_kg_m2"] == 0.0
    assert d["root_zone_unmet_demand_kg_m2"] == pytest.approx(expected_unmet)
    assert d["transpiration_water_kg_m2"] == pytest.approx(0.001)
    assert d["root_zone_balance_residual_abs_kg_m2"] == pytest.approx(0.0, abs=1e-15)
