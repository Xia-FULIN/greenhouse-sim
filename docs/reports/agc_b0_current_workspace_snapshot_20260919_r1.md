# B0 current workspace evidence snapshot

Snapshot date: 2026-09-19  
Machine-readable manifest: [`agc_b0_current_snapshot_20260919_r1.json`](../results/agc_b0_current_snapshot_20260919_r1.json)

## Captured evidence

- 24 files listed in `docs/data_manifest.json`; all current SHA-256 values and byte sizes match that manifest.
- Both official technical-document versions are separately hashed: 20240614_2 (primary evidence) and 20240628 (comparison evidence).
- 395 runtime, test, and experiment source files are recorded with path, size, and SHA-256; a post-generation verification found no missing or changed listed source.
- Historical V1 pipeline, acceptance thresholds, P0 evidence matrix, semantic schema map, and prior baseline-audit records are separately fingerprinted.
- Pinned GreenLight and Greenhouses-Library commits/tree hashes remain recorded from the local source registry.
- Full regression evidence: `py -3.1 -m pytest -q`, 533 passed, 0 failed, 366.22 s.

This is a **current workspace snapshot**, not a replacement for the historical frozen V1 baseline. The original `agc_b0_baseline_manifest_20260917.json` remains present with its original capture timestamp. The manifest generator now refuses to overwrite an existing output path so that future snapshots need a new explicit filename.

The snapshot supports source and data reproducibility; it does not demonstrate model calibration, predictive validation, or promotion. Unknown geometry and unobserved internal states remain unresolved, and the global state remains `experimental / hold`.
