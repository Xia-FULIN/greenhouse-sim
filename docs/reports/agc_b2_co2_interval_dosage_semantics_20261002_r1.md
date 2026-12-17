# AGC B2 CO₂ interval dosage semantics audit — 2026-10-02 r1

## Conclusion

The published `energy/co2_dosage` field is supported as an interval metered dosage in kg/m², while `compartment/co2_dosage_minutes_cumulative` is a cumulative valve-open-minute counter. This resolves the field's unit and interval-versus-cumulative classification to the extent supported by the published derivation and six-team data identity. It does **not** independently calibrate the AGC/Priva valve mass flow.

The audit remains partial: the official documents state that the cumulative counter resets at midnight, whereas the six published exports contain counter decreases at local timestamps from 07:00 to 08:35. The reset/time-alignment conflict and exact source interval boundary convention remain open.

## Evidence and method

The two official technical-document versions describe CO₂ supply as cumulative valve-open minutes, a daily reset, and a fixed supply rate of 7.5 g/(m²·h), equivalent to 0.125 g/(m²·min) or 0.000125 kg/(m²·min). See the printed page 13 (PDF page 14) of both `Greenhouse experiment technical document v20240614_2.pdf` and `Greenhouse experiment technical document v20240628.pdf`.

For each team and each adjacent pair not crossing a detected counter decrease, the audit checks:

```text
energy/co2_dosage[t]
  ≈ (co2_dosage_minutes_cumulative[t]
     - co2_dosage_minutes_cumulative[t-1]) × 0.000125 kg/(m²·min)
```

The registered absolute tolerance is `2e-10 kg/m²`. Reset-crossing pairs are excluded rather than assigned an assumed reset interval. The six team CSV SHA-256 hashes are checked against `docs/data_manifest.json`; all match. No raw data are modified.

## Results

- Six of six team CSV files match the pinned data manifest.
- All 129,440 non-reset adjacent pairs match the interval identity within tolerance (identity fraction 1.0).
- Maximum per-team absolute residual is at most `1e-10 kg/m²`.
- The cumulative-minute channel has 436 observed decreases across the six exports; their local timestamp range is 07:00–08:35.

## Evidence interpretation

- **Documentary fact:** the cited technical documents define a cumulative valve-open-minute quantity and publish a fixed dosage rate with a daily/midnight reset description.
- **Empirical result:** the published dosage-mass column reproduces the adjacent cumulative-minute difference multiplied by that fixed rate across all six manifest-matched team exports.
- **Inference:** classify `energy/co2_dosage` as `metered_interval` (kg/m²) and the minute counter as `metered_cumulative` (minute).
- **Not established:** actual valve mass-flow calibration, exact interval timestamp convention, cause of the reset-hour mismatch, independently measured delivered CO₂ mass, or predictive model validity.

## Registry and gate impact

The schema map and semantic registry now express the supported grain distinction and retain `counter_reset_time_alignment_unresolved`. B8 narrows the corresponding B2 open item to reconciling the documented midnight reset with the observed reset timestamps and identifying the exact interval boundary convention. Other B2 issues—including valve calibration, irrigation/drainage semantics, fogging output, and side-screen authority—remain open. Global status remains `experimental` / `hold`.

Reproduce with:

```powershell
uv run python experiments/audit_b2_co2_interval_dosage_semantics.py --output docs/results/agc_b2_co2_interval_dosage_semantics_20261002_r1.json
```

The command refuses to overwrite an existing dated artifact; choose a new output version for a rerun.
