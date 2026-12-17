# AGC3 summer: what the paired sensors can and cannot tell us

This is a measured-forcing replay sensitivity audit, not a forecast or a new calibrated model. The AGC3 summer WUR-v1 corrected weather only enters the models; we do not move the indoor clock. On the existing 56 held-out 24-hour targets, 54 have both primary (Tair/Rhair) and alternate (Tair_sigrow/Rhair_sigrow) air readings at the same greenhouse and exact five-minute tick. Missing are Koala June 15 11:55 (847 W/m2, a known high-residual point) and June 16 17:55 (316 W/m2). Score either sensor on the SAME 54 paired targets. The complete 56-primary benchmark remains the headline historical comparison.

## How different are simultaneous observations?

Entries are signed mean (Sigrow minus primary) / RMSE. Absolute humidity (AH) is derived from each channel's own temperature and RH.

| Cohort | Matched / requested | Temperature C | Relative humidity pp | AH g/m3 |
|---|---:|---:|---:|---:|
| All held-out | 54/56 | +0.781 / 1.661 | -2.473 / 5.047 | +0.239 / 1.424 |
| Bright, >=350 W/m2 | 16/17 | +2.492 / 2.882 | -1.981 / 4.960 | +1.663 / 2.280 |
| Dark, <5 W/m2 | 16/16 | -0.059 / 0.339 | -3.881 / 5.420 | -0.643 / 0.836 |
| Intermediate | 22/23 | +0.148 / 0.804 | -1.808 / 4.824 | -0.156 / 0.831 |

Over all native five-minute observations in the same late calendar span, 18,828/19,807 pairs exist. The same pattern appears: lit T bias +1.792 C and AH +1.162 g/m3 (5,967), night T -0.108 C and AH -0.524 g/m3 (6,041). These are serially and spatially dependent, not 18,828 independent replicates. By team the differences vary widely (e.g. dark RH: CVA -8.522 pp, Koala -1.346 pp). Using the same samples for a +/-60-minute lag check, T RMSE minimizes when comparing Sigrow(t+15 min) to primary(t), but it gains only 0.032-0.050 C by team. RH minima are at +5/+15 minutes (improvement up to 0.083 pp); AH minima at 0/+5 min (up to 0.015 g/m3). This is not enough to justify applying a common time correction. Local response time/averaging and genuine microclimate gradients cannot be separated in this export.

## Does the engineering conclusion depend on the target?

Fixed predictions, same 54 endpoints; values are RMSE T / RH / AH.

| Model | Against primary | Against Sigrow |
|---|---:|---:|
| Corrected-input native | 2.111 / 13.164 / 1.933 | 1.824 / 11.499 / 1.950 |
| Geometry only | 1.680 / 13.413 / 1.830 | 1.843 / 11.683 / 2.192 |
| Geometry plus condensation routing | 1.753 / 11.545 / 1.680 | 1.905 / 9.524 / 2.077 |
| Primary prior-day same time | 1.782 / 7.768 / 1.804 | 2.913 / 9.438 / 2.143 |

The combined geometry/routing RH improvement over native survives both targets (~1.62/1.98 pp) and every leave-one-date or leave-one-team-out pooled check (date omission: primary -2.030 to -1.222 pp, Sigrow -2.403 to -1.369 pp). It is not universal: bright RH worsens against both targets (10.247 -> 11.059 pp and 7.961 -> 8.710 pp); dark RH improves against both (12.478 -> 10.521 pp and 10.253 -> 8.579 pp). The 16 bright and 16 dark pairs occupy four dates each. Pooled T/AH improvements against primary reverse against Sigrow. The unchanged prior-day comparator uses **primary** history even when evaluated against Sigrow, to isolate target choice rather than simultaneously change initialization. Its alternate RH advantage of 0.086 pp is too small to promote a ranking.

There is **no measured irreducible true-air error floor**. The RMS sensor separation only supplies a geometric bound on *simultaneous scoring against both targets*: at least one target must have RH RMSE >=2.524 pp all-paired, or bright T RMSE >=1.441 C. This does not bound error against the unknown compartment-average air and does not identify either sensor's calibration variance. Common bias could be missed, while physical multipoint gradients could overstate instrument difference. Calling either channel ground truth would hide the uncertainty rather than solve it.

## Known boundary quality and when to stop tuning

- All 4,608 unique future five-minute outdoor slots are covered by the hash-gated weather correction, none were filled from an alternate source; 704 calm-wind readings were floored and 3 pyrgeometer values clamped in preprocessing. Agreement with the team weather export and independent Rotterdam station validates the date direction, not vent-plane wind, transmitted solar or the atmospheric state at each greenhouse. Whole-history spinup also includes some blocks before reviewed corrected coverage, not a future target substitution.
- Raw window/screen positions and rail pipe temperature are time-aligned observable states, not air flow, effective optical gap or delivered heat. Actual lamp power is not identified where feedback stays at 100 despite off commands. The export has no metered fog output, no independent ventilation air exchange or CO2 mass flow. Published 5-minute status and actuator labels are not calibration of those fluxes. See the separate realized-action and weather-alignment audits for command/status details.
- Do not tune against the same 56 points, change the indoor timestamp/target to improve score, or promote T/AH gains that reverse on alternate targets. Use this dataset for falsification and episode diagnosis. Before fitting more coefficients, synchronize and side-by-side check two shaded/aspirated temperature/RH sensors against a traceable reference; then log above-/below-canopy/horizontal gradients while also metering door/windows+airflow, lamp power, pipe inlet/outlet temperatures and water flow, and fog valve/water flow as relevant. Distinguish independent test dates and compartments from fit dates before recomputing; require a post-fix improvement against both measurement streams (or a verified calibrated bulk reference), retention of simple-baseline skill, and no material degradation in dark/bright and independently replicated wet episodes. A gain smaller than paired sensor-choice/block sensitivity is not an actionable model change.

Sources: [WUR release v1](https://doi.org/10.4121/21960932.v1), [organizers' methods and Appendix A](https://www.mdpi.com/1424-8220/23/6/2929), [KNMI hourly weather](https://www.knmi.nl/nederland-nu/klimatologie/uurgegevens). Model inputs and exact per-origin predictions, checksums, dates, group-deletion and lag analyses are in the JSON.

Reproduce in Windows PowerShell from the repository root:

    $combined = Join-Path $env:TEMP 'AGC_GEOMETRY_PLENUM_POINTS_20261217.json'
    python -B -m tools.agc_geometry_plenum_exploratory --only agc3_exp2 --output $combined
    python -B -m tools.agc3_sensor_floor_audit --combined $combined --output docs/reports/AGC3_PAIRED_SENSOR_FLOOR_20261217.json
