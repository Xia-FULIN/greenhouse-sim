# GreenLightPlus

## Source fact

The pinned archive is an independent Python toolkit built around a GreenLight-derived model, with geometry generation, EnergyPlus integration, result analysis and an RL environment.

## Representative areas

- `core/green_light_model.py`: model wrapper.
- `core/greenhouse_env.py`: RL environment.
- `core/greenlight_energyplus_simulation.py`: external simulator coupling.
- `greenhouse_geometry.py`: geometry generation.
- `create_green_light_model/`: model construction and initialization.
- `service_functions/`: unit and weather conversions.

## Relevance to this project

Use it as an integration case when the local project later needs external building-energy simulation, geometry variants or RL adapters.

## Do not infer

The project is not the authoritative GreenLight implementation, and its geometry, time-step, parameter and RL choices are not AGC evidence. Its GPL-3.0 code is isolated from the local core by default.

## Status

`watch`: useful integration case, not a local physics baseline.

