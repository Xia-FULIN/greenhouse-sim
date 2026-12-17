# Building Optimization Performance Tests (BOPTEST)

## Provenance

- Source ID: `boptest`
- URL: https://github.com/ibpsa/project1-boptest
- Pinned commit: `0f8a467cb1823f005b6512937e9333c65e1e483e`
- Tree: `7797e28112487786e59ca3504c7c72d2fb4151eb`
- Archive: `C:/Users/kyle/greenhouse-reference-archive/boptest`
- License record: `license.md`; BSD 3-clause declared by the project
- Archive note: current working tree is a complete code snapshot at the pinned commit; clone history is shallow
- Adoption state: `candidate`

## Source facts

BOPTEST provides simulated building test cases and a standard API for interacting with measurements, control inputs, forecasts, time advancement, scenarios, results, and KPIs.

Representative entry points:

- `service/web/server/docs/openapi.yaml`
- `testcases/`
- `data/`
- `forecast/`
- `kpis/`
- `examples/`
- `testing/`
- `README.md`

## Borrowable concepts

- Separate measurement metadata from control-input metadata.
- Make the communication step and simulation advancement explicit.
- Return results, diagnostics, forecasts, and KPIs through a stable interface.
- Use repeatable test cases and standardized metrics to compare controllers.
- Keep the controller-facing API narrower than the simulator's internal state.

## AGC difference and limits

BOPTEST test cases represent buildings and HVAC systems, not greenhouse crop dynamics or AGC field permissions. Its KPI definitions, scenarios, forecasts, and deployment stack are not automatically suitable for this project. It does not prove how AGC hidden climate-computer logic operates.

## Local use

Use BOPTEST to design a later `GreenhouseControlTestAPI` with explicit `measurements`, `inputs`, `forecast`, `step`, `results`, `diagnostics`, and `kpi` contracts. First test the API with deterministic replay and actuator-realization checks; do not add Docker or a network service to the model core yet.

