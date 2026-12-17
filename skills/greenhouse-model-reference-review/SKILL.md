---
name: greenhouse-model-reference-review
description: Compare and audit greenhouse simulation references, control architectures, equations, parameters, and third-party reuse decisions against local AGC evidence.
metadata:
  short-description: Audit greenhouse model references
---

# Greenhouse model reference review

Use this skill when comparing, adopting, or auditing greenhouse simulation models, device models,
control interfaces, RL environments, or commercial greenhouse-control claims.

## Required workflow

1. State the local engineering question before selecting a source.
2. Read `docs/knowledge_base/source_registry.yaml` and the relevant subsystem cards first.
3. Inspect the pinned source archive only when the card points to a relevant file or symbol.
4. Separate source fact, local interpretation, hypothesis, and recommendation.
5. Check units, control authority, observability, calibration status, validation evidence, and license.
6. Compare at least one primary reference with one contrasting implementation when the decision is architectural.
7. Produce an adoption state: `watch`, `candidate`, `experimental`, `validated`, `default`, or `rejected`.
8. State what the source cannot prove and define a local test before recommending promotion.

## Hard boundaries

- Local AGC documents, data manifests, schema maps, measured outputs, and existing validation reports outrank external defaults.
- Do not copy AGPL/GPL source into the local core by default; keep it isolated and flag license review.
- Do not infer proprietary control algorithms, PID bands, parameters, or performance from vendor marketing material.
- Do not treat a GreenLight-family default parameter as an AGC-calibrated value.
- Do not let a reference source directly mutate local climate state; preserve the separation of intent, actuator state, physical flux, and central conservation.
- Do not upgrade a pinned upstream version automatically.

## Modes

- `compare`: return a source-by-subsystem comparison with assumptions, evidence grade, and differences from AGC.
- `adopt`: evaluate a proposed equation, interface, parameter, or module using the promotion states and local tests.
- `audit`: find unsupported external parameters, copied code, unit mismatches, permission mismatches, and overclaims.

## Local tools

From the project root, use `python tools/reference_kb.py search <query>`, `verify`, or `refresh --source <id>`.
The refresh command is report-only unless a separate implementation request explicitly authorizes an update.

