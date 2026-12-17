# Greenhouse Digital Twin — Version Checkpoint & AI Handoff (`2026-12-17`)

- **Checkpoint Tag**: `v2.0-checkpoint-20261217`
- **Main Repo**: `c:\Users\kyle\greenhouse simulation` (base commit `84e1e52`)
- **GitHub Pages Repo**: `C:\Users\kyle\greenhouse-sim-pages` (commit `45afa4c` → live at `https://fulin-xia.xyz/greenhouse-sim/`)
- **Automated Test Suite**: `pytest -q` → **96 passed** (including Python ↔ Web-Builder ↔ JS 3-way physics agreement across all 4 crops)

---

## 1. Core Architecture & Key Files

| Layer | File | Responsibility |
|---|---|---|
| **Python Microclimate Core** | `greenhouse_digital_twin/physics/universal_microclimate.py` | Frozen Venlo 2-node thermal/moisture/CO₂ core with white-box **Lewis Cover Node** (`solve_cover_node`: explicit `T_cover`, `T_sky` longwave, wind convection, Lewis roof condensation with screen vapor blocking) |
| **IISI Climate Computer** | `greenhouse_digital_twin/control/iisi_climate_computer.py` | White-box Hoogendoorn IISI controller (wind/ΔT vent P-band, HD dehumidification, min-pipe hysteresis, screen ramp rates) |
| **4 Pluggable Crop Models** | `greenhouse_digital_twin/crop/crop_models.py` | Cucumber, Cherry Tomato (Heuvelink TOMSIM), Butterhead Lettuce (Van Henten 1994 2-state + dynamic DM%), Dwarf Tomato |
| **Standalone JS Engine** | `docs/site/js/climate_crop_engine.js` | Aligned with Python Cover Node; supports 6 regions, 4 crops, 5 strategies (incl. climate-adaptive `IDEAS 冠军策略`), 0-LED natural light mode, envelope/optics controls, 6 modular commercial devices, and real-time `fluxes` telemetry |
| **3D Three.js Twin** | `docs/site/js/greenhouse_3d_scene.js` | Interactive Venlo 3D glasshouse with Fresnel glazing (Single/Double glass, PO film, PC sheet, AR coating, whitewash), plump spherical butterhead lettuce, 4 crops, and 1-to-1 animated 3D entities for all modular devices |
| **3D Flux Overlay & Diff** | `docs/site/js/kassim_flux_view.js` | Real-time floating 3D energy/mass flux badges + full-cycle cumulative summary bar + instant A/B Diff (`+Δ / -Δ`) |
| **Main Web Platform** | `docs/site/greenhouse_platform.html` | Single-greenhouse simulator UI (auto-resets from Day 1 on hardware retrofit in normal mode; instant A/B comparison in Diff mode) |
| **4-Edition AGC Benchmark UI** | `docs/site/six_compartments.html` | 4 AGC editions × 6 compartments decoupled/closed-loop replay dashboard |
| **Web Data Generator** | `tools/build_four_editions_web_data.py` | Generates hourly JSONs for `six_compartments.html` (already synced to `solve_cover_node`) |
| **Tests** | `tests/test_agc_replay.py` (and `tests/`) | 96 unit & cross-engine consistency tests |

---

## 2. Verified Physics Upgrade (Joint Reference-Only Calibration)

Upgraded from static `u_cov` + simplified `m_cond` to explicit white-box **Lewis Cover Node (`T_cover + T_sky + Wind + Roof Condensation`)**. Jointly calibrated **strictly on AGC #4 Reference** (`u_cov_scale=1.28, tau_sol=0.466, k_vent=0.0060, k_pipe_low=1.83, k_tr=3.06`), then blind-validated across all **25 non-Reference compartments** (4 AGC editions):

| Edition (5 non-Ref teams mean) | Old Dec T | **New Dec T** | Old CL T | **New CL T** | Old CL RH | **New CL RH** |
|---|---:|---:|---:|---:|---:|---:|
| AGC #1 Cucumber | 2.434°C | **1.930°C** | 1.702°C | **1.489°C** | 7.54 pp | 8.15 pp |
| AGC #2 Cherry Tomato | 2.288°C | **2.077°C** | 1.434°C | 1.442°C | 9.58 pp | **9.22 pp** |
| AGC #3 Winter Lettuce | 2.208°C | **1.980°C** | 1.736°C | **1.526°C** | 9.86 pp | **9.00 pp** |
| AGC #3 Summer Lettuce | 3.136°C | 3.397°C | 2.280°C | **2.270°C** | 13.56 pp | **12.43 pp** |
| AGC #4 Dwarf Tomato | 1.682°C | **1.408°C** | 1.446°C | **1.250°C** | 7.80 pp | 8.44 pp |
| **5-Set Mean (25 compartments)** | **2.350°C** | **2.158°C (-0.19°C)** | **1.720°C** | **1.595°C (-0.13°C)** | **9.67 pp** | **9.45 pp (-0.22 pp)** |

---

## 3. Modular Commercial Greenhouse Equipment (Physics + 3D Animations)

All configurable inside the collapsible `执行器与硬件参数` panel:
- **Top LED Lighting**: now supports **`0` (`none`)** with exact `0.00 kWh/m²` electricity & zero 3D fixtures.
- **Envelope & Optics**: Cover Material (`single_glass` / `double_glass` / `poly_film` / `pc_sheet`), AR Coating (`none` / `single` / `double`), Summer Whitewash (`0–60%`), Air Leakage (`m³/m²h`).
- **Modular Devices (1-to-1 3D entities + animations)**:
  1. **株间加热管 (`growPipeSpec`)**: `Ø28 / Ø35 mm` canopy heating pipes
  2. **侧边通风 (`sideVentSpec`)**: dual hinged side-wall vent sashes (`+35% / +60%`)
  3. **株间补光 (`interLightPar`)**: `0–150 μmol/m²s` mid-canopy pink LED bars
  4. **主动排风风机 (`forcedVentM3M2H`)**: rear-gable spinning axial exhaust fans + airflow streaks
  5. **环流风机 (`hafFanSpec`)**: under-truss spinning HAF circulation fans
  6. **湿帘-风机降温 (`padFanSpec`)**: front-wall evaporative cellulose pad + rear exhaust fans
  7. **热回收除湿机组 (`dehumSpec`)**: `30 / 60 g/m²h` active dehumidifier with 75% latent heat recovery
  8. **外遮阳网 (`extShadePct`)**: `50% / 70%` exterior roof shade net (folded bundle always visible on left rail, deploys across roof on hot sunny hours)

---

## 4. Recommended Next Steps for Future AI / Iterations

1. **High-Detail `.glb` Crop Models**: Replace procedural crops in `greenhouse_3d_scene.js` with Tripo/Meshy/Hunyuan3D `.glb` assets (3k–8k tris each, origin at bottom center) using `InstancedMesh` + GPU vertex wind-sway shader.
2. **Regenerate 4-Edition Web JSONs**: Re-run `tools/build_four_editions_web_data.py` & `tools/build_six_teams_full_cycle.py` if you want `six_compartments.html` curves to reflect the newly upgraded Lewis Cover Node parameters.
3. **MPC Rolling Forecast & State Estimation**: Improve 1–48 h rolling prediction initialization (thermal mass / pipe state estimation + real weather forecast inputs).
4. **Cloudflare Workers Sync**: Deploy latest `docs/site/` to `https://greenhouse-platform.s5-worker.workers.dev/` when ready (GitHub Pages is already at the latest commit `45afa4c`).
