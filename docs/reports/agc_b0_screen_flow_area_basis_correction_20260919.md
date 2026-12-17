# B0 parameter-traceability correction: screen airflow area basis

Date: 2026-09-19  
Scope: metadata and audit assertions only; no equation, runtime coefficient, geometry, or acceptance threshold changed.

## Evidence and correction

The pinned Greenhouses-Library `AirThroughScreen.mo` describes `f_AirTop` as a volume flux per square metre of greenhouse floor area. Its `K` values therefore carry `m3 m-2 floor s-1 K-0.66`; the dimensions reduce to `m s-1 K-0.66`, but that shorthand had hidden the area basis in the local traceability binding. The source table and equation documentation were checked at the pinned archive version recorded in `docs/knowledge_base/source_registry.yaml`.

Corrected the local binding and `docs/parameter_registry_v2_thermal_priors.json` so both energy-screen and blackout-screen airflow coefficients state:

- unit: `m3 m-2 floor s-1 K-0.66`
- area basis: `floor_area`
- calibration: not identified from AGC; candidate/reference values only

The GreenLight JSON exponent-sign metadata discrepancy remains explicitly recorded in the registry. This correction resolves the local area-basis omission; it does not claim that all upstream unit metadata are reconciled or that a reference coefficient is suitable for AGC.

The preceding factorial result records the pre-correction SHA-256 of `multinode_thermal.py` (`7f2f5bd2…`). The current file hash is `2d83c852…`; the difference is due to this binding/registry metadata correction, not a changed airflow equation or runtime coefficient. The factorial result is therefore a run-time-source snapshot, not a claim that its recorded source hash matches the current file. Its original machine result is retained rather than silently rewritten or recomputed.

## Verification

- `tests/test_b0_runtime_parameter_traceability.py` and `tests/test_b0_unified_parameter_index.py`: 14 passed.
- Refreshed six-team audit: [`agc_b0_all_team_candidate_config_traceability_20260919_r2.json`](../results/agc_b0_all_team_candidate_config_traceability_20260919_r2.json). All six base configurations retain complete active numeric traceability (151 unique IDs each); LED opt-in remains separately audited with zero untraced active values. Five geometry fields per team remain unknown.
- Detailed LED opt-in audit: [`agc_b0_candidate_config_traceability_20260919_r15_area_basis.json`](../results/agc_b0_candidate_config_traceability_20260919_r15_area_basis.json). Active numeric values without traceability: 0/231. Both screen-flow bindings report the corrected unit and area basis.

Adoption remains `candidate`; global `model_status=experimental` and `promotion_status=hold`.
