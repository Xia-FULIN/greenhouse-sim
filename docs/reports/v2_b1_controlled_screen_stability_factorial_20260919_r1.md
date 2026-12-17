# Controlled screen-position × exchange stability factorial

Run time: `2026-09-18T19:28:20.221581+00:00`  
Status: synthetic numerical experiment; `model_status=experimental`; `promotion_status=hold`.

## Fixed conditions and design

One severe cold/humid top-air gradient, weather boundary, geometry, and all thermal parameters are held fixed. Only five screen-position profiles and three equal energy/blackout-screen flow-coefficient levels vary; each cell is run at seven fixed Euler step sizes for one simulated hour.

Runs: 105; completed: 87; explicitly rejected: 18; all completed water/CO₂/condensate boundary ledgers close: `True`.

| Screen profile | Flow level | Completed step sizes (s) | Rejected step sizes (s) |
|---|---|---|---|
| both_open | low_reference_anchor | 0.25, 0.5, 1 | 1.5, 2, 4, 10 |
| both_open | intermediate_analysis_scenario | 0.25, 0.5, 1 | 1.5, 2, 4, 10 |
| both_open | high_analyst_prior_endpoint | 0.25, 0.5, 1 | 1.5, 2, 4, 10 |
| both_half_closed | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2 | 4, 10 |
| both_half_closed | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2 | 4, 10 |
| both_half_closed | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2 | 4, 10 |
| both_closed | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_closed | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_closed | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_open_blackout_closed | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_open_blackout_closed | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_open_blackout_closed | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_closed_blackout_open | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_closed_blackout_open | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_closed_blackout_open | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |

Rejected inventory counts: `{'water-mass': 18}`. First-failing nodes: `{'top_air': 18}`. Mechanism occurrences in failure ledgers: `{'screen.interzone_air_exchange': 18, 'phase_change.glass_condensation.top_air': 6}` (one rejection may include multiple contributing mechanisms).

Interpretation is limited to this synthetic controlled factorial. Coefficients are analyst scenarios, not AGC-calibrated ranges. Equal screen coefficients do not identify the separate energy- and blackout-screen coefficient effects. Completion does not establish a universal stable step or physical-model validity; no state clipping or adaptive step was used.

## Source fingerprints

- `experiments\run_v2_b1_controlled_screen_stability_factorial.py`: `ea2e1b74a7dc0cabdcb0d07cfd338897dd15bef1bbc0e7fa56d156a1ca8af2dc`
- `experiments\run_v2_b1_multinode_timestep_convergence.py`: `aed137ae6fc90e9ffda5b68d339937f3134c768a974a5fd8711068f818064fc6`
- `greenhouse_digital_twin\climate\multinode_thermal.py`: `7f2f5bd274ae7e31b9adbc68e2f339dedf31b4d6664c26b63ae83c69a74bafcd`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `9f97c64412db22e6b21f84683f4f8db5c27b1ee20d791376b9d99ba5a3998d9e`
