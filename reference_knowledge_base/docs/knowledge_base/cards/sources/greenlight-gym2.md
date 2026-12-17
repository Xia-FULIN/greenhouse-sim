# GreenLight-Gym2

## Source fact

The pinned archive provides a Gymnasium greenhouse environment with separable action, observation, reward, parameter, weather and evaluation components. Its public action space represents normalized direct controls for heating, CO2, thermal screen, ventilation, lamps and blackout screen.

## Representative areas

- `gl_gym/components/actions.py`: action definitions.
- `gl_gym/components/observations.py`: modular observations.
- `gl_gym/components/rewards.py`: reward and climate penalties.
- `gl_gym/components/parameters.py`: parameter providers.
- `gl_gym/environments/greenlight_env.py`: environment orchestration.
- `experiments/`: baseline and RL evaluation.

## Relevance to this project

Use it for benchmark interfaces, scenario sampling, modular observations, reproducible evaluation and control-policy wrappers.

## Do not infer

Its direct physical action space is not the WUR field permission model. AGC CO2 and fogging access constraints cannot be represented by simply copying its action vector. The AGPL-3.0 code remains isolated from the local core unless a separate license decision is made.

## Status

`restricted_reference`: interface and evaluation ideas only; no default code reuse.

