# ADR-003: V2-A typed contract and compatibility migration

## Decision

Adopt the V2-A contracts as a compatibility-layer target. First add provenance-bearing types and adapters, then migrate call sites. Keep `Action`, `GreenhouseState`, flat diagnostic views and the current low-level `SimulationSnapshot` available until equality tests pass.

## Non-decisions

This ADR does not change physical equations, default parameters, AGC field semantics, acceptance thresholds or model-promotion status. It does not promote any calibration candidate.

## Rationale

The V1 implementation has a functional central update boundary, but physical meaning is partly encoded by dictionary keys and comments. Typed flows and explicit state/observation provenance reduce the risk of mixing PAR with heat, CO2 resource with CO2 inventory, measured output with command, or provisional geometry with measured geometry.

## Evidence boundary

AGC official documents and local schema/audit artifacts outrank external references. GreenLight-Gym2 remains `restricted_reference`; its AGPL code is not copied into the local core. External sources may support architecture and candidate equations but cannot establish local AGC truth.

## Adoption gate

The contract layer may move from `experimental` toward `validated` only after unit/sign/node checks, round-trip conversion tests, snapshot determinism, actuator-order invariance, V1 replay equality, conservation tests and the unchanged formal acceptance audit all pass.

## Rollback

Remove only the new adapter/type modules and revert call-site patches using the pre-migration SHA-256 manifest in `docs/results/v2a_baseline_audit.json`. Do not delete or rewrite V1 result artifacts.
