# Screen-width × timestep sensitivity (Mugrow)

Status: `experimental`; `promotion_status=hold`. This is a numerical/structural sensitivity diagnostic, not parameter calibration, independent validation, or evidence that the hidden states are observed.

The window exactly matches the 24 h B7 replay window (2024-10-21 22:20 to 2024-10-22 22:20 Asia/Shanghai; UTC bounds in JSON; equivalently 2024-10-21 16:20 to 2024-10-22 16:20 Europe/Amsterdam). This run replays the same measured actuator outputs and weather at a 2 s fixed step with a 2 m synthetic value for the equation's screen-span parameter W, completing the 2×2 sensitivity grid together with the three prior cells. In the Modelica reference, W denotes screen length when closed; it is not the curtain aperture gap itself. Neither 4 m nor 2 m is AGC-measured or mapped from the official 9.6 m greenhouse width.

| Step (s) | Synthetic screen width (m) | Status | Intervals | Last successful time | Temperature MAE (°C) | RH MAE (pp) | CO₂ MAE (ppm) | Max screen-independent shared airflow (kg dry air m⁻² s⁻¹) |
|---:|---:|---|---:|---|---:|---:|---:|---:|
| 2 | 2 | completed | 288/288 | 2024-10-22T14:20:00+00:00 | 4.895 | 7.867 | 107.9 | 0.06919 |

## Matched-window comparison

| Screen width (synthetic) | Step | Replay status | Last successful time (UTC) | Temperature MAE (°C) | RH MAE (pp) | CO₂ MAE (ppm) |
|---:|---:|---|---|---:|---:|---:|
| 4 m | 4 s | failed at 284/288 | 2024-10-22T14:00:00Z | 3.992 | 27.38 | 145.7 |
| 2 m | 4 s | completed 288/288 | 2024-10-22T14:20:00Z | 4.895 | 7.868 | 107.9 |
| 4 m | 2 s | completed 288/288 | 2024-10-22T14:20:00Z | 3.990 | 27.13 | 144.5 |
| 2 m | 2 s | completed 288/288 | 2024-10-22T14:20:00Z | 4.8953 | 7.8668 | 107.8610 |

At the 2 m W scenario, the 2 s and 4 s runs both complete. Their endpoint hidden-node temperatures differ by at most 0.00191 °C; temperature MAE differs by 0.00003 °C, RH MAE by 0.0012 percentage points, and CO₂ MAE by 0.0025 ppm. These are endpoint and aggregate-metric checks, not a pre-registered full-trajectory convergence criterion. The 4 m / 4 s failure is an explicit-Euler water-inventory boundary crossing, while the 2 m / 4 s and 4 m / 2 s cases complete. W values remain synthetic and hidden states unobserved. Error metrics are actual-output replay diagnostics, not free-run prediction scores; they must not be read as evidence of accuracy improvement.

## Interpretation boundary

A run completing at a different width or timestep can identify sensitivity of this implementation to those assumptions, but cannot identify the real screen gap or establish that the resulting trajectory is more accurate. A smaller step changing a failure outcome is numerical evidence; it does not validate the physics. Likewise, replay errors remain contaminated by unmodeled processes, hidden-state priors, and measured-output replay semantics.

All cases retain `model_status=experimental` and `promotion_status=hold`. Width semantics should be revisited against construction drawings or measured curtain geometry before any calibration. Full case records, including failures and hidden-node endpoints, are in the paired JSON artifact.

Reproduce with `python experiments/run_v2_screen_width_step_sensitivity.py --tag r5` (choose a fresh tag; existing artifacts are never overwritten).
