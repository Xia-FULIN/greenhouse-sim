# B3 root-zone thermal candidate v2

## Scope and evidence boundary

This optional component adds thermal capacity to the existing root-zone control volume and exchanges heat with an explicit boundary node (default: `indoor_air`). The AGC technical document describes tomato plants in pots on tables and lists three soil-temperature measurements. The released `channel_info.json` labels three channels `Substrate Temperature` (`degree_Celsius`, `measurement`) for Agrifusion, iDEAS, MuGrow, TomatoNuts, and Trigger; Reference has no such channels. Each series is mostly populated on the five-minute grid (about 95.9–96.3% per sensor in the inspected files).

These are real partial observations, so it is inaccurate to say AGC has no root-zone-related temperature data. However, the public evidence reviewed here does not establish probe depth/position, pot identity, representativeness, or equivalence to the model's floor-area aggregate. They must not be mapped to the deeper greenhouse `soil` node. The previous direct soil-to-root-zone edge is therefore withdrawn as unsupported. Candidate parameters remain analyst scenarios, not AGC calibration; model status is `experimental`, promotion is `hold`.

## Equation and units

The candidate emits one directed internal sensible-heat edge per substep:

```text
Q_boundary_to_root_zone = G_effective * (T_boundary - T_root_zone)

C_root_zone * dT_root_zone/dt = Q_boundary_to_root_zone + other declared fluxes
C_boundary   * dT_boundary/dt   = -Q_boundary_to_root_zone + other boundary fluxes
```

`G_effective` is in W m-2 K-1 and `C_root_zone` in J m-2 K-1, both on floor-area basis. The default boundary is indoor air, an explicitly lumped effective exchange—not a claim that all heat transfer occurs by convection. Radiation, pot geometry, substrate water enthalpy, and any other pathway remain unresolved. The central solver applies equal-and-opposite transfer. A caller must not configure the deep `soil` node as the boundary without new evidence and a separately justified model.

## Parameter and initialization contract

- Capacity and effective exchange conductance are required explicit inputs with source/version/evidence and low/high scenario bounds.
- Bounds are analyst scenarios, not statistical posteriors or GreenLight defaults.
- Root-zone temperature is initialized explicitly once; it is not silently inferred from substrate sensors or indoor air. Existing snapshots cannot be overwritten.
- The caller extends the fixed topology before integration; duplicate root-zone capacity registration is rejected.
- The flux generator emits typed `SensibleHeatFlux` only; the central conservation solver remains the sole state updater.
- Published substrate temperatures are validation observations only. State assimilation requires a sensor/representativeness model and is out of scope.

## Dataset checks completed

The five team files containing substrate channels have unique, strictly increasing timestamps with no non-five-minute intervals in their released rows. Per-channel valid coverage is approximately 95.9–96.3%; observed ranges span about 14.6–33.2 °C across teams/sensors. These checks establish data presence and basic quality, not probe accuracy or spatial equivalence. Exact temporal alignment to actuator transitions, missingness mechanisms, and cross-sensor representativeness still need analysis before using these series for parameter estimation. Reference offers no substrate-temperature validation.

## Deliberate limitations

This candidate includes only one effective sensible-heat exchange and storage state. It does not model irrigation-water enthalpy, substrate evaporation/latent heat, root uptake heat, temperature-dependent crop hydraulics, pot radiation, or multiple independently observed pots. Those require separate control-volume boundaries, observations, and validation. It must not be used to claim whole-root-zone thermal identification from three probes.

## Verification and adoption

Contract tests cover direction reversal, one-step response, unchanged root-zone water inventory, equal-and-opposite exchange through `CentralConservationSolver`, no unintended `soil` temperature change, explicit boundary registration, and deterministic checkpoint resume. Passing these verifies software wiring and conservation only—not field validity, parameter suitability, or prediction skill. Keep V1/default behavior unchanged; promotion remains `hold`.
