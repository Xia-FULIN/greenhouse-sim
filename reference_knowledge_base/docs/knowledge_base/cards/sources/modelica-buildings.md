# Modelica Buildings Library

## Provenance

- Source ID: `modelica-buildings`
- URL: https://github.com/lbl-srg/modelica-buildings
- Pinned commit: `eccb40b3974bb10eef120c5670a6454e43ca36e3`
- Tree: `f1ed218a9c0aa6a390680d483b3c13a3e8e5da2a`
- Archive: `C:/Users/kyle/greenhouse-reference-archive/modelica-buildings`
- License record: `Buildings/UsersGuide/License.mo`; BSD 3-clause declared by the project
- Archive note: current working tree is a complete code snapshot at the pinned commit; clone history is shallow
- Adoption state: `candidate`

## Source facts

The library provides dynamic models for building energy and control systems. Its scope includes HVAC, thermal zones, multizone airflow, contaminant transport, heat transfer, controls, electrical systems, and optional EnergyPlus coupling.

Representative entry points:

- `Buildings/package.mo`
- `Buildings/Fluid/`
- `Buildings/HeatTransfer/`
- `Buildings/ThermalZones/`
- `Buildings/Controls/`
- `Buildings/Resources/src/`

## Borrowable concepts

- Component-level physical boundaries with typed connectors.
- Separation of fluid, heat-transfer, controls, zone, and electrical models.
- Common airflow and contaminant paths rather than independent device-specific environmental mutations.
- Replaceable model variants for different fidelity levels.
- Explicit integration boundary for EnergyPlus and external tools.

## AGC difference and limits

The library models buildings and HVAC systems, not AGC greenhouse permissions or crop feedback. Its parameters, schedules, comfort assumptions, and equipment performance curves are not AGC evidence. Modelica syntax and its solver semantics are not requirements for the local Python implementation.

## Local use

Use this source to review the local `actuator -> physical effect -> central conservation` boundary. Do not copy source code into the local core by default. A local adoption requires unit checks, AGC actuator-authority mapping, conservation tests, and holdout validation.

