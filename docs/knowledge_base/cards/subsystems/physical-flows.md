# Heat, water vapor and CO2 flows

Track heat, water-vapor mass, CO2 mass, air exchange and radiation as explicit SI quantities. Equipment modules should return realized state and physical flow contributions; the central greenhouse solver performs the state update once per internal step.

When multiple components contribute to one control volume, the central solver uses order-stable compensated summation for signed fluxes. Provider/record ordering is an implementation detail and must not change a physical state update, including near-cancelling transfers.

Greenhouses-Library provides the strongest connector/flow analogy. GreenLight provides equation and literature lineage. Local parameters remain provisional until AGC replay and conservation tests support them.

## Thermal-screen water transfer boundary

For the pinned Greenhouses Modelica Library (`89ae0e8097eb0751abce2013d304fa5f9c09b885`), the thermal-screen moisture path is intentionally asymmetric: condensation transfers water from the lower/main-air side to the screen; the screen model has no stored-water state and routes that water to upper-side evaporation or dripping. Its screen energy balance includes latent heat. GreenLight (`e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`, Vanthoor 2011 mapping) likewise defines `mvAirThScr` from main-air vapor pressure to screen saturation, and separately defines top-air-to-cover condensation (`mvTopCovIn`). These references do not establish AGC screen wetness or transfer coefficients.

The local multi-node candidate follows that boundary: main air can condense onto `thermal_screen`; screen water can evaporate into `top_air` (bounded by available condensation/film, screen-air transfer and vapor deficit); latent heat is paired with the water transfer. Inner-glass condensation uses the adjacent-air-zone weighting, including `top_air` when the screen is closed. Therefore, absence of a direct `top_air -> thermal_screen` condensation edge is not by itself evidence of a missing pathway or a justified RH-boundary fix. A two-sided screen-condensation alternative would be a separately named candidate, with its own liquid-film inventory and paired latent-heat/source-target tests; it must not silently alter the reference-style candidate or its parameters.

Local contract tests: `tests/test_v2_multinode_thermal_flux.py::test_both_screen_condensation_fluxes_remove_air_water_and_heat_their_surface_nodes`, `tests/test_v2_multinode_thermal_flux.py::test_glass_condensation_is_screen_zone_specific_and_requires_supersaturation`, and the surface-film storage/evaporation tests in the same module. Passing these tests establishes equation wiring and conservation only, not screen-side field validity. External sources and the local model remain `candidate`/`experimental`; no AGC-calibrated screen water state or coefficient is available.
