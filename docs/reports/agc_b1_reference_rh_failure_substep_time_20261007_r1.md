# Reference RH failure substep: current-source reproduction

- Result: `retrospective_exact_solver_failure_substep_reproduced`
- Interval: `2024-10-15T00:50:00+00:00`
- Rejected substep: `2024-10-15T00:51:04.375000+00:00` to `2024-10-15T00:51:04.500000+00:00` (0.125 s)
- Node / RH: `top_air` / `105.00041712950978%`
- Net water flux: `-4.6399418808870286e-08 kg m-2 s-1`
- Instrumentation: temporary class-level wrapper; no solver instance configuration or core source mutation.
- Interpretation: this identifies the local rejected substep and its immediate boundary condition only. It does not explain the upstream near-saturation trajectory, establish hidden-state truth, or validate a condensation parameter.
- Evidence status: experimental; promotion hold.
- Machine-readable evidence: `docs/results/agc_b1_reference_rh_failure_substep_time_20261007_r1.json`
