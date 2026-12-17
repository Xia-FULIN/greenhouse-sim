# Greenhouses-Library

## Source fact

The Modelica library organizes greenhouse components, HVAC, crop yield, flow models, control systems and interfaces as independently connected submodels. Its documentation distinguishes heat, water-vapor, CO2, short-wave radiation and thermo-fluid interfaces.

## Representative areas

- `Greenhouses/Components/Greenhouse/`: cover, floor, heating pipe, screens and illumination.
- `Greenhouses/Flows/`: heat, vapor, CO2 and fluid-flow models.
- `Greenhouses/Interfaces/`: typed ports and connectors.
- `Greenhouses/ControlSystems/`: climate and HVAC control.
- `Greenhouses/Examples/`: greenhouse and system-level compositions.

## Relevance to this project

Use it to design the separation between equipment state and exchanged physical flow. The port idea is a useful conceptual analogue for the local realized-actuator and flux buses, even though the Python implementation should remain simpler.

## Do not infer

The Modelica class hierarchy, numerical solver behavior and parameter values should not be transplanted into the AGC simulator without a local observability and conservation review.

## Status

`candidate`: component/flow architecture reference; equations and parameters require independent local validation.

