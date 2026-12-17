# V2-B calendar-split candidate screen (2026-09-18)

## Purpose and evidence status

This report screens three already-defined effective-air-volume candidates against the frozen UTC calendar split. It does not fit parameters, establish causality, or promote a model. The replay forces measured actuator outputs through the legacy V1 climate update; it is not free-running prediction, command-to-actuator validation, or a reconstruction of the Priva controller. The split was selected after prior full-season inspection, so it is retrospective rather than an untouched final test set.

Machine-readable team-level results, including actual scored timestamp bounds, are in [`v2b_calendar_split_candidate_comparison_20260918.json`](../results/v2b_calendar_split_candidate_comparison_20260918.json). Split provenance and raw-source hashes are in [`agc_calendar_split_registry_20260918.json`](../results/agc_calendar_split_registry_20260918.json).

## Split and leakage checks

- Shared cutoff: `2024-10-21 14:20 UTC`; calibration is strictly before it and temporal validation starts at it.
- Common validation end: exclusive `2024-11-11 11:05 UTC`; this prevents team-specific tails from changing the compared calendar window.
- All three calibration/temporal teams use the same boundaries. The replay initializes from the first observation inside each window and only scores adjacent five-minute transitions whose two records are both inside that window. No transition crosses the cutoff or common end.
- Registry raw CSV hashes match the existing data manifest for all six teams. The registry explicitly records retrospective selection and shared-weather limits.
- Eligibility and continuity checks reduce scored transitions from nominal row counts: calibration has 14,018 scored steps per team; common-window temporal validation has 5,995 per team. This is expected from rejected/missing boundaries, not a change to the frozen timestamp split.
- `ideas` and `trigger` are reported separately as compartment holdouts using only their first 1,500 observations; `reference` remains a separate audit cohort. Neither is pooled into temporal validation.

## Mean team-level errors

Errors are averages of each team's metric, not pooled record-weighted metrics. Units: temperature in °C, RH in percentage points, CO₂ in ppm.

| Candidate effective volume (m³ m⁻²) | Calibration temperature MAE / RMSE | Temporal temperature MAE / RMSE | Temporal RH MAE / RMSE | Temporal CO₂ MAE / RMSE |
|---|---:|---:|---:|---:|
| V1 baseline 3.00 | 2.425 / 2.902 | 2.681 / 3.157 | 19.054 / 21.067 | 259.39 / 294.10 |
| Below-eave 4.13 | **2.336 / 2.863** | 2.730 / 3.228 | 20.137 / 21.912 | 258.90 / 293.74 |
| Drawing-inferred 4.88 | 2.374 / 2.966 | 2.785 / 3.312 | 20.412 / 22.097 | 258.58 / 293.52 |

The 4.13 and 4.88 candidates slightly lower calibration temperature error but both worsen temporal temperature and RH error relative to 3.00. CO₂ changes are small and mixed. This is evidence against choosing an air-volume candidate from calibration fit alone; it is not a definitive ranking because the replay uses observed outputs, existing parameters, and a retrospectively selected split. No candidate clears a promotion gate.

## Compartment screen and interpretation

On the first 1,500-observation windows of `ideas` and `trigger`, mean temperature MAE is 1.969°C (3.00), 1.957°C (4.13), and 1.951°C (4.88); RH MAE is 9.48, 9.73, and 9.86 points; CO₂ MAE is 29.16, 29.11, and 29.08 ppm. These small, mixed differences over an early fixed window do not overturn the temporal result and do not represent independent weather-regime generalization.

## Decision and next validation boundary

- Preserve V1 effective volume 3.00 as the default; retain 4.13 and 4.88 as uncalibrated candidates only.
- Keep `model_status=experimental` and `promotion_status=hold`.
- Do not interpret this boundary-forcing replay as proof that the volume caused the residual differences. Shared actuator forcing, weather, crop fluxes, sensor timing, and other fixed parameters remain possible explanations.
- The next meaningful model test must use V2's actual-actuator/control chain and report free-running predictions separately from observed-output replay, with per-team fixed 5-minute, 30-minute, 1-hour, 6-hour, and 24-hour scores. The retrospective split cannot serve as an untouched final test; reserve a later independent period or new season before making a final predictive claim.
