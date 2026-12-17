# Screen-width × timestep sensitivity (Mugrow)

Status: `experimental`; `promotion_status=hold`. This is a numerical/structural sensitivity diagnostic, not parameter calibration, independent validation, or evidence that the hidden states are observed.

The window exactly matches the 24 h B7 replay window (2024-10-21 22:20 to 2024-10-22 22:20 Asia/Shanghai; UTC bounds in JSON; equivalently 2024-10-21 16:20 to 2024-10-22 16:20 Europe/Amsterdam). This run replays the same measured actuator outputs and weather at a 4 s fixed step with a 2 m synthetic screen width. Compare it with the persisted 4 m / 4 s result and 4 m / 2 s completion in `agc_v2_b7_calendar_horizon_replay_20260918.json` and `agc_v2_b7_calendar_horizon_replay_20260918_b7_2s_r1.json`. The local 4 m fixture value and tested 2 m width are not AGC-measured geometry; these are scenario values, not a confidence interval.

| Step (s) | Synthetic screen width (m) | Status | Intervals | Last successful time | Temperature MAE (°C) | RH MAE (pp) | CO₂ MAE (ppm) | Max screen-independent shared airflow (kg dry air m⁻² s⁻¹) |
|---:|---:|---|---:|---|---:|---:|---:|---:|
| 4 | 2 | completed | 288/288 | 2024-10-22T14:20:00+00:00 | 4.895 | 7.868 | 107.9 | 0.069189 |

## Interpretation boundary

### Matched-window comparison

| Screen width (synthetic) | Step | Replay status | Last successful time (Asia/Shanghai) | Temperature MAE (°C) | RH MAE (pp) | CO₂ MAE (ppm) |
|---:|---:|---|---|---:|---:|---:|
| 4 m | 4 s | failed at 284/288 | 2024-10-22 22:00 | 3.992 | 27.38 | 145.7 |
| 2 m | 4 s | completed 288/288 | 2024-10-22 22:20 | 4.895 | 7.868 | 107.9 |
| 4 m | 2 s | completed 288/288 | 2024-10-22 22:20 | 3.990 | 27.13 | 144.5 |

The 4 m / 4 s failure is an explicit-Euler water-inventory boundary crossing, while the 2 m / 4 s case completes; this supports strong numerical sensitivity to the screen-width term in the current gap-flow equation under this synthetic setup. However, width and timestep are not a full factorial here, hidden states are unobserved, and this does not identify the real screen geometry. Error metrics are actual-output replay diagnostics, not free-run prediction scores; the failed run's scores and candidate scores must not be read as evidence of accuracy improvement.

A run completing at a different width or timestep can identify sensitivity of this implementation to those assumptions, but cannot identify the real screen gap or establish that the resulting trajectory is more accurate. A smaller step changing a failure outcome is numerical evidence; it does not validate the physics. Likewise, replay errors remain contaminated by unmodeled processes, hidden-state priors, and measured-output replay semantics.

All cases retain `model_status=experimental` and `promotion_status=hold`. Width semantics should be revisited against construction drawings or measured curtain geometry before any calibration. Full case records, including failures and hidden-node endpoints, are in the paired JSON artifact.

Reproduce with `python experiments/run_v2_screen_width_step_sensitivity.py`.
