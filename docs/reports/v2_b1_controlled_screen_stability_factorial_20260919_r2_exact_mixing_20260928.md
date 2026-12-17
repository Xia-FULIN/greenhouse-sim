# Controlled screen-position × exchange stability factorial

Run time: `2026-09-28T01:20:20.348764+00:00`  
Status: synthetic numerical experiment; `model_status=experimental`; `promotion_status=hold`.

## Fixed conditions and design

One severe cold/humid top-air gradient, weather boundary, geometry, and all thermal parameters are held fixed. Only five screen-position profiles and three equal energy/blackout-screen flow-coefficient levels vary; each cell is run at seven fixed Euler step sizes for one simulated hour.

Runs: 105; completed: 105; explicitly rejected: 0; all completed water/CO₂/condensate boundary ledgers close: `True`.

| Screen profile | Flow level | Completed step sizes (s) | Rejected step sizes (s) |
|---|---|---|---|
| both_open | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_open | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_open | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_half_closed | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_half_closed | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_half_closed | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_closed | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_closed | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| both_closed | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_open_blackout_closed | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_open_blackout_closed | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_open_blackout_closed | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_closed_blackout_open | low_reference_anchor | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_closed_blackout_open | intermediate_analysis_scenario | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |
| energy_closed_blackout_open | high_analyst_prior_endpoint | 0.25, 0.5, 1, 1.5, 2, 4, 10 | none |

Rejected inventory counts: `{}`. First-failing nodes: `{}`. Mechanism occurrences in failure ledgers: `{}` (one rejection may include multiple contributing mechanisms).

Interpretation is limited to this synthetic controlled factorial. Coefficients are analyst scenarios, not AGC-calibrated ranges. Equal screen coefficients do not identify the separate energy- and blackout-screen coefficient effects. Completion does not establish a universal stable step or physical-model validity; no state clipping or adaptive step was used.

## Source fingerprints

- `experiments\run_v2_b1_controlled_screen_stability_factorial.py`: `ea2e1b74a7dc0cabdcb0d07cfd338897dd15bef1bbc0e7fa56d156a1ca8af2dc`
- `experiments\run_v2_b1_multinode_timestep_convergence.py`: `8f15b6ef19faf16b5ee43e5414dffb2b32d433da6ecb7194749abe91c81abe8f`
- `greenhouse_digital_twin\climate\multinode_thermal.py`: `92c19be845d65074cdcac260efff282069e5cb2e1739a367436038c75086b207`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d7ef585d2082a9ee46c8dc2d1116f89fb2ca5b3dbf870407bfc7d96ad9e08024`
