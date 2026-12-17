"""Lean AGC greenhouse digital twin (Temperature + Humidity + Light + Robust Control)."""

from .core.fast_lean_kernel import FastLeanKernel
from .core.lean_climate_core import (
    EnvelopeScenario,
    LeanClimateParameters,
    LeanPhysicalPriorEnvelope,
    build_lean_simulator_parameters,
    generate_prior_envelope_scenarios,
)
from .core.simulator import GreenhouseSimulator, ObservedOutputResult, SimulationResult, SimulatorParameters
from .control.envelope_robust_control import (
    ClimateSafetySpec,
    EnvelopePredictiveStrategy,
    build_default_study_controllers,
    run_closed_loop_episode,
    summarize_strategy_across_envelope,
)
from .data.schema import Action, Disturbance, GreenhouseState, Observation, ObservedActuatorOutput
