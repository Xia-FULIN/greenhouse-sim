# GreenLight

## Source fact

The pinned archive is a Python platform for defining, loading, combining and solving dynamic greenhouse and crop models. Its model definitions are separated from the solver and are linked to the Vanthoor and Katzin literature lineage.

## Representative areas

- `greenlight/models/katzin_2021/definition/`: greenhouse, crop, controls and parameter definitions.
- `greenlight/_load/`: model-definition loading and expansion.
- `greenlight/_solve/`: numerical integration and solver boundary.
- `greenlight/core.py`: public model execution.
- `unittests/`: core, EnergyPlus and utility checks.

## Relevance to this project

Use this source to compare state-vector design, equation provenance, parameter registries, model composition and solver interfaces. It is especially useful for tracing a greenhouse equation back to a source paper.

## Do not infer

GreenLight defaults, direct action semantics and weather assumptions are not AGC calibration evidence. Any adopted equation must be mapped to the AGC compartment, units, available observations and local validation tests.

## Status

`candidate`: architecture and equation reference; no external parameter is promoted to local runtime by this card.

