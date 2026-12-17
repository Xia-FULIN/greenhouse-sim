# AGC V1 observed-output replay revalidation — 2026-09-18

## Result

The current V1 observed-output replay again matches the frozen historical artifact exactly: six teams and all 42 historical team fields. The replay was read-only; `docs/results/observed_output_replay_v1.json` was not rewritten. Its post-run SHA-256 is recorded in the companion JSON result.

## Finding and correction

The first live replay attempt failed while assembling a typed `FluxBundle`. The phase-change validator correctly detected positive condensation latent heat paired with zero condensation water flow. Inspection showed that `update_climate_state` already computed and stored `condensation_kg_m2_s` in `GreenhouseState.diagnostics`, but omitted it from the separate balance mapping returned to the simulator. The adapter therefore supplied its zero fallback for water while forwarding the nonzero heat.

The correction exposes the already-computed condensation rate in the returned balance mapping. It does not change the V1 climate equations, parameter defaults, or frozen result artifact. The typed phase-change balance check remains strict.

## Verification

- Targeted physics, V1 pipeline, V2 contract, and P1 candidate tests: **59 passed**.
- Read-only six-team replay: **exact match**, 42/42 baseline fields, no differences.
- Candidate/promotion state remains `experimental` / `hold`.

## Limits

This verifies compatibility for the frozen observed-output replay and the targeted test suites. It does not establish free-running predictive validity, validate hidden-state parameters, complete B1 acceptance, or change the overall B0–B8 status. The frozen baseline is an output compatibility check, not evidence that the simulator has recovered the greenhouse or Priva controller's true dynamics.
