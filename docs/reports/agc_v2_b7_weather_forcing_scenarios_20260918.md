# B7 weather-forcing scenario comparison (six AGC teams)

Status: candidate weather-forcing sensitivity only; `model_status=experimental`, `promotion_status=hold`.

The two runs hold the model, initial state, measured actuator outputs, interval window, and 1 s step fixed. The first uses each interval's timestamp-matched measured weather (retrospective perfect-weather hindcast). The second holds the measured weather vector at the window start for 24 h (an analyst persistence scenario, not a published forecast). Weather record availability times are not published.

Measured actuators are still supplied at every future interval in both cases. Therefore the comparison isolates weather forcing only; it is not end-to-end free-run prediction, a prospective forecast score, or controller validation.

## 24 h RMSE comparison

| Team | Variable | Measured future weather | Window-start persistence | Difference |
|---|---|---:|---:|---:|
| mugrow | temperature_c | 4.434 | 5.316 | +0.8823 |
| mugrow | rh_pct | 29.33 | 25.63 | -3.704 |
| mugrow | co2_ppm | 173.2 | 186 | +12.8 |
| mugrow | par_umol_m2_s | 59.56 | 97.86 | +38.3 |
| agrifusion | temperature_c | 3.314 | 4.255 | +0.9412 |
| agrifusion | rh_pct | 25.46 | 20.79 | -4.667 |
| agrifusion | co2_ppm | 319.5 | 318.3 | -1.151 |
| agrifusion | par_umol_m2_s | 85.64 | 126.1 | +40.51 |
| ideas | temperature_c | 5.307 | 5.753 | +0.4464 |
| ideas | rh_pct | 20.56 | 17.84 | -2.724 |
| ideas | co2_ppm | 419.4 | 420 | +0.629 |
| ideas | par_umol_m2_s | 116.3 | 145.4 | +29.09 |
| reference | temperature_c | 2.244 | 3.839 | +1.596 |
| reference | rh_pct | 26.62 | 22.23 | -4.391 |
| reference | co2_ppm | 449.5 | 449.2 | -0.2537 |
| reference | par_umol_m2_s | 115.7 | 151.6 | +35.95 |
| tomatonuts | temperature_c | 3.465 | 4.662 | +1.196 |
| tomatonuts | rh_pct | 25.35 | 20.95 | -4.406 |
| tomatonuts | co2_ppm | 323.2 | 350.7 | +27.51 |
| tomatonuts | par_umol_m2_s | 96.11 | 122.4 | +26.33 |
| trigger | temperature_c | 3.725 | 3.915 | +0.19 |
| trigger | rh_pct | 14.27 | 16.72 | +2.449 |
| trigger | co2_ppm | 90.44 | 90.88 | +0.4398 |
| trigger | par_umol_m2_s | 99.54 | 132.4 | +32.85 |

## Interpretation limits

- Five-minute through 24-hour metrics are preserved in the machine result for every team and variable.
- A change in error under persistence is conditional weather sensitivity under the same measured future actions; it does not measure a deployable forecast's skill.
- The at-time weather record availability is unknown. The window-start vector is assumed available at the start only for this explicit scenario.
- The replay does not simulate action selection or actuator response. Future measured outputs remain an information leak for any end-to-end prospective forecast interpretation.
- No parameter is calibrated and no model promotion follows from this run.

Full per-team diagnostics, exact horizons, weather input vector counts, source hashes, and failure states are in the paired JSON.
