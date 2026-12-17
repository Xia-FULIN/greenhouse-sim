# Controlled screen-flow failure diagnosis

Date: 2026-09-19  
Source experiment: [controlled screen-position × exchange stability factorial](../reports/v2_b1_controlled_screen_stability_factorial_20260919_r1.md)  
Machine evidence: [105-run result](../results/v2_b1_controlled_screen_stability_factorial_20260919_r1.json)

## Finding

The 18 rejected runs all fail at the first internal step (`failure_elapsed_s = 0`) on the explicit-Euler non-negative water-inventory check for `top_air`. They are not long-horizon drift failures:

- 12 failures occur with both screens fully open; the diagnosed top-air inventory is `0.0109817993 kg water m-2`, net water transfer is `-0.00838252717 kg m-2 s-1`, and the positivity limit is `1.310082 s`.
- 6 failures occur with both screens half closed; the same starting inventory has net transfer between `-0.00296852` and `-0.00326269 kg m-2 s-1`, with positivity limits between `3.36587` and `3.69942 s`.
- Every other factorial cell completes at 1.5 s and above. All 15 cells complete at 1.0 s and below.

For the fully open example, the candidate reports `0.722691 m3 m-2 s-1` screen exchange (`0.870240 kg dry air m-2 s-1`). The water flux is a conservative transfer from `top_air` to `indoor_air`, paired with equal and opposite dry-air transport records. Thus the immediate failure is a local explicit-step positivity limit under the imposed two-node gradient, not evidence of a net water source/sink or a demonstrated total-water conservation defect.

The held synthetic initial conditions are `T_indoor=20 C`, `T_top=8 C`, `w_indoor=0.00836757`, and `w_top=0.018`; the latter hidden-node prior and the 4 m screen-width scenario are not AGC observations. This is a deliberately severe stress case, not an estimate of normal compartment gradients.

## Reference and implementation check

The pinned Greenhouses-Library `AirThroughScreen.mo` and `docs/flows.rst` define the same two-part relation used locally: fabric flow proportional to screen closure, coefficient, and `|deltaT|^0.66`, plus a buoyancy-driven gap term when the screen is open. The Modelica source states that `W` is the screen length when closed and gives example fabric coefficients from `0.161e-3` to `0.480e-3 m3 m-2 s-1 K-0.66`. The local Python expression has the same algebraic structure. This check does not establish that local `W`, airflow coefficients, or hidden-state priors describe the AGC greenhouse.

## Consequence for the next B1/B3 gate

Do not clip water inventory, weaken the humidity gradient, silently reduce screen width, or switch to adaptive stepping to make these cases pass. Keep the failure as a documented fixed-step boundary. Before considering a solver change, evaluate the declared parameter and initial-state scenarios against the explicit equation and its source-unit convention, then test the same cases with a predeclared smaller fixed step and inspect the coupled heat, water, and CO2 transfers together. The present factorial establishes only that 1 s passes this specific set of 15 configurations; it is not a universal stability guarantee or validation of the screen-flow model.

`model_status=experimental`; `promotion_status=hold`. No physical equation, parameter, state, or acceptance threshold was changed for this diagnosis.
