# Functional Mock-up Interface Standard

## Provenance

- Source ID: `fmi-standard`
- URL: https://github.com/modelica/fmi-standard
- Pinned commit: `95ed8dd36ca28acc7051b37b57e9572954ab1276`
- Tree: `49ea757709aa9d5162f49fff8dd9a88306bb315b`
- Archive: `C:/Users/kyle/greenhouse-reference-archive/fmi-standard`
- License record: `LICENSE.txt`; BSD 2-clause applies to accompanying source/schema materials, while specification terms are recorded separately
- Archive note: complete Git history at the pinned commit
- Adoption state: `watch`

## Source facts

FMI defines interfaces for Model Exchange, Co-Simulation, and Scheduled Execution. It specifies how an importer and a dynamic model exchange variables, units, states, events, time advances, and status information through an FMU boundary.

Representative entry points:

- `docs/`
- `schema/`
- `fmi-standard/`
- `LICENSE.txt`

## Borrowable concepts

- Explicit module lifecycle: initialize, set inputs, advance time, read outputs, serialize/restore state.
- Variable metadata and unit definitions as part of the interface, not informal comments.
- Distinguish model exchange from co-simulation and scheduled execution.
- Make communication points and time synchronization explicit.
- Preserve status and diagnostic information across module boundaries.

## AGC difference and limits

FMI is an interoperability standard, not a greenhouse physical model. It cannot define AGC device behavior, crop equations, parameter values, or control permissions. FMU packaging also introduces build and solver complexity.

## Local use

Use FMI as a future boundary design reference. First implement an in-process Python protocol with equivalent lifecycle semantics. Consider FMU export only after the local device, flux, observation, and central-solver contracts are stable and tested.

