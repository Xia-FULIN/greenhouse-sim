# Modelica IBPSA Library

## Provenance

- Source ID: `ibpsa-modelica`
- URL: https://github.com/ibpsa/modelica-ibpsa
- Pinned commit: `bad7edb9696d7a88fc41627ad74a4a2d0d9f6dde`
- Tree: `a932f6cfc406a29867b0a45c4efb56e2b42ccab6`
- Archive: `C:/Users/kyle/greenhouse-reference-archive/ibpsa-modelica`
- License record: `IBPSA/legal.html`; BSD 3-clause declared by the project
- Archive note: current working tree is a complete code snapshot at the pinned commit; clone history is shallow
- Adoption state: `candidate`

## Source facts

IBPSA is a reusable Modelica library for building and community energy and control systems. The project describes it as a base library commonly integrated by downstream libraries such as Buildings, AixLib, BuildingSystems, and IDEAS.

Representative entry points:

- `IBPSA/package.mo`
- `IBPSA/Fluid/`
- `IBPSA/HeatTransfer/`
- `IBPSA/Controls/`
- `IBPSA/Media/`
- `IBPSA/Resources/`
- `IBPSA/legal.html`

## Borrowable concepts

- A reusable base layer should define stable interfaces before application-specific models.
- Fluid, heat, media, and control semantics should be explicit rather than hidden in a monolithic environment class.
- Shared connector conventions reduce incompatible component implementations.
- Application libraries can specialize a general component library without changing the base contract.

## AGC difference and limits

IBPSA does not establish greenhouse crop, vapor, CO₂ fertilization, ventilation-screen interaction, or AGC setpoint semantics. Its building assumptions and parameters cannot be imported as local truth. The local core does not need to become a Modelica library.

## Local use

Use IBPSA as an architecture and interface reference, especially when defining common Python dataclasses for fluxes, actuator states, media properties, and diagnostics. Keep adoption at `candidate` until a minimal Python connector contract passes unit and conservation tests.

