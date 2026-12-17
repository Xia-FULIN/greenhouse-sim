# Screen-width × timestep sensitivity (Mugrow)

Exploratory run only: this artifact uses a 24-hour window that starts 20 minutes before the matched B7 comparison window. Do not use it for direct width-effect attribution; the matched-window rerun is `agc_v2_screen_width_step_sensitivity_20260918_r3.md`.

Status: `experimental`; `promotion_status=hold`. This is a numerical/structural sensitivity diagnostic, not parameter calibration, independent validation, or evidence that the hidden states are observed.

The window is 2024-10-22 in Europe/Amsterdam (24 h; UTC bounds in JSON). This run replays the same measured actuator outputs and weather at a 4 s fixed step with a 2 m synthetic screen width. Compare it with the persisted 4 m / 4 s failure and 4 m / 2 s completion in `agc_v2_b7_calendar_horizon_replay_20260918.json` and `agc_v2_b7_calendar_horizon_replay_20260918_b7_2s_r1.json`. The local 4 m fixture value and tested 2 m width are not AGC-measured geometry; these are scenario values, not a confidence interval.

| Step (s) | Synthetic screen width (m) | Status | Intervals | Last successful time | Temperature MAE (°C) | RH MAE (pp) | CO₂ MAE (ppm) | Max screen-independent shared airflow (kg dry air m⁻² s⁻¹) |
|---:|---:|---|---:|---|---:|---:|---:|---:|
| 4 | 2 | completed | 288/288 | 2024-10-22T22:00:00+00:00 | 4.365 | 14.45 | 86.01 | 0.070049 |

## Interpretation boundary

A run completing at a different width or timestep can identify sensitivity of this implementation to those assumptions, but cannot identify the real screen gap or establish that the resulting trajectory is more accurate. A smaller step changing a failure outcome is numerical evidence; it does not validate the physics. Likewise, replay errors remain contaminated by unmodeled processes, hidden-state priors, and measured-output replay semantics.

All cases retain `model_status=experimental` and `promotion_status=hold`. Width semantics should be revisited against construction drawings or measured curtain geometry before any calibration. Full case records, including failures and hidden-node endpoints, are in the paired JSON artifact.

Reproduce with `python experiments/run_v2_screen_width_step_sensitivity.py`.
