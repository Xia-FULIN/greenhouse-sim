# ADR-002: Add Buildings, IBPSA, BOPTEST and FMI references

## Decision

Add the Modelica Buildings Library, Modelica IBPSA Library, BOPTEST, and the FMI standard as isolated pinned reference archives. Store source facts, representative entry points, license records, adoption states, and AGC-specific limits in the knowledge base. Do not copy their source code into the local greenhouse model core.

## Rationale

- Buildings and IBPSA provide mature component, connector, heat, fluid, airflow, contaminant, and control organization patterns.
- BOPTEST provides a mature controller-facing API, explicit time advancement, test cases, forecasts, results, and KPIs.
- FMI provides a general model boundary and time/state exchange vocabulary for future cross-tool integration.

## Boundaries

These sources do not establish AGC greenhouse dimensions, setpoint semantics, equipment response, crop equations, or local parameter values. The AGC authority layer and local measurements remain higher priority.

The first three archives are complete code snapshots at pinned commits with shallow Git history because full-history transfer was not reliable during acquisition. The FMI archive includes complete Git history. This difference is recorded in `source_registry.yaml` and must not be hidden.

## Promotion tests

Before adopting any implementation into the local core, require:

1. A documented mapping from the external interface to AGC permissions and units.
2. A local device or flux test with conservation checks.
3. Deterministic replay and time-step sensitivity checks.
4. Holdout validation for identifiable parameters.
5. Separate license review for any code reuse.

