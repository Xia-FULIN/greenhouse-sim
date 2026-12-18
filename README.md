<div align="center">

# 🌱 Venlo Greenhouse Digital Twin & GreenhouseBench

**Interactive 3D White-Box Venlo Greenhouse Simulator · 4-Edition AGC Benchmark (30 Compartments) · High-Speed RL/MPC Control Suite**

[![Live 3D Demo](https://img.shields.io/badge/🌐_Live_3D_Demo-Launch_Now-14805a?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/?lang=en)
[![4-Edition AGC Dashboard](https://img.shields.io/badge/📊_AGC_1--4_Benchmark-Interactive_View-0284c7?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#license)

**[🇬🇧 English](README.md) · [🇨🇳 简体中文](README.zh-CN.md)**

*Developed by **Team IDEAS** (Prof. Tao Lin's Group, Zhejiang University) — Winner of the 4th Autonomous Greenhouse Challenge (AGC #4, 2024)*

</div>

---

## 🎥 Live 3D Digital Twin Animation

> **Zero-install browser 3D simulation** driven by a pure analytical white-box physics kernel (`5-min` step, exact energy & moisture conservation) — featuring real-time day/night solar sky domes, roof & side vents, dual thermal/blackout screens, top & inter-canopy LED grow lights, evaporative Pad & Fan cooling, 4 crop species, and live **3D Energy & Vapor Flux Overlay**.

<div align="center">
  <img src="assets/readme/demo_3d_simulation.gif" alt="Interactive 3D Venlo Greenhouse Digital Twin Animation" width="96%" />
  <br/>
  <sub><i>Real-time 3D Venlo greenhouse simulation cycling through real historical weather (WUR AGC #4 / ERA5), dynamic roof vents, dual screens, LED grow lights, live telemetry, and 3D Energy Flux overlay.</i></sub>
</div>

<br/>

<div align="center">
  <img src="assets/readme/screenshot_platform_en.png" alt="3D Venlo Greenhouse Digital Twin with 3D Energy Flux Overlay" width="96%" />
  <br/>
  <sub><i>Single-Greenhouse 3D Platform (<a href="https://fulin-xia.xyz/greenhouse-sim/?lang=en">Try Live Demo ↗</a>): Real ERA5/AGC weather, modular hardware retrofits, one-click A/B Diff comparison, and instant 3D energy/moisture flux diagnostics.</i></sub>
</div>

---

## ✨ Key Highlights

| Capability | What Makes It Different |
| :--- | :--- |
| **🏗️ Pure White-Box Analytical Physics** | Explicit cover node ($T_{\text{cover}}, T_{\text{sky}}$ longwave radiation, wind convection, Lewis roof condensation), thermal mass, natural/forced ventilation, Pad & Fan psychrometrics, CO₂ mass balance — **zero black-box neural residuals** and **0.000% energy closure error**. |
| **⚡ Ultra-Fast Dual-Engine Parity** | Python & browser JavaScript share the exact `SHARED_PHYSICS_PARAMS` contract. Runs at **9,524 steps/s** (setpoint mode) and **13,450 steps/s** (actuator mode) on single-core CPU — ideal for RL / MPC / LLM-Agent benchmarking. |
| **🌍 6-City Real Historical Weather** | Built-in hourly **ERA5 & WUR AGC** real weather packs for **Wageningen (NL)**, **Beijing (CN)**, **Shanghai (CN)**, **Kunming (CN)**, **Almeria (ES)**, and **Leamington (CA)**, linearly interpolated to 5-min steps, alongside synthetic presets. |
| **🏆 Real Competition Champion Baseline** | Includes the actual **AGC #4 Champion (Team IDEAS)** climate & off-peak LED strategy alongside Balanced, High-Yield, Eco-Saving, and fully customizable rule/MPC/RL controllers. |
| **🔧 Modular Commercial Hardware Retrofits** | Configure glass type (single / double / AR-coated), whitewash, exterior shade screens (`> 500 W/m² & ≥ 27°C`), side vents, Pad & Fan cooling (with automatic roof/side vent physical interlock), heat-recovery dehumidifier, HAF circulation fans, top & inter-canopy LEDs, and rail/grow pipes. |
| **🍅 4 Crop Physiology Plugins** | Potted **Dwarf Tomato** (AGC #4), **Hydroponic Lettuce** (Van Henten 2-state, AGC #3), High-Wire **Cherry Tomato** (AGC #2), and **Cucumber** (AGC #1) — complete with dynamic spacing schedules, batch/once-over harvesting, and irreversible heat/Botrytis condensation stress. |
| **🔄 One-Click A/B Diff & Bilingual UI** | Lock any baseline configuration (`Compare (Diff)`) to inspect instantaneous & cumulative `+Δ / -Δ` changes across strategies, climates, or hardware retrofits in real time. Full **English / Chinese** UI switching (`?lang=en` / `?lang=zh`). |

---

## 📊 4-Edition AGC Benchmark (30 Real Greenhouse Compartments)

Validated using **Reference-only calibration** (zero data leakage) across all four editions of the Wageningen University & Research **Autonomous Greenhouse Challenge (2018–2024)** — spanning 4 crops, 5 seasons, and 30 real commercial-grade Venlo compartments:

<div align="center">
  <img src="assets/readme/screenshot_agc4_benchmark.png" alt="4-Edition Autonomous Greenhouse Challenge 6-Compartment Benchmark Dashboard" width="96%" />
  <br/>
  <sub><i>Interactive 4-Edition AGC 6-Compartment Replay & Error Audit Dashboard (<a href="https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en">Open Dashboard ↗</a>).</i></sub>
</div>

| Edition | Crop & Season | Compartments | Validation Highlights |
| :--- | :--- | :---: | :--- |
| **AGC #4 (2024)** | Potted Dwarf Tomato (Autumn) | 6 | Reference-only calibrated white-box physics; cross-compartment yield ranking Spearman **ρ = +0.90**; includes real **Team IDEAS** champion strategy. |
| **AGC #3 (2022)** | Hydroponic Lettuce (Winter + Summer) | 12 | Discovered & audited 24-hour summer weather timestamp shift (`t − 24h`, reducing decoupled T RMSE `3.41 → 2.30°C`); proportional CO₂ valve reduces CO₂ RMSE to `114.6–128.5 ppm`. |
| **AGC #2 (2019–20)** | High-Wire Cherry Tomato (Winter–Spring) | 6 | Full-cycle microclimate, heating, CO₂ dosing unit audit (`kg/ha/h` vs `mg/m²/s`), and yield ranking Spearman **ρ = +0.50**. |
| **AGC #1 (2018)** | High-Wire Cucumber (Autumn) | 6 | Unified Venlo microclimate kernel validated across all 5 AI teams + Dutch grower Reference. |

---

## 🤖 GreenhouseBench v1.0 (Gymnasium RL / MPC Benchmark)

Beyond the browser 3D Digital Twin, the repository includes **GreenhouseBench v1.0** — a Gymnasium-compatible control benchmark featuring:

- **12 Benchmark Tasks across 3 Tiers**: `L1` (In-Distribution Dutch AGC), `L2` (Cross-Crop & Cross-Season OOD), and `L3` (Extreme Climate & Commercial Hardware Retrofits: Beijing winter, Shanghai humid summer, Almeria dry heat, Leamington winter).
- **Dual Action Modes**: High-level `setpoint` mode (`9,524 steps/s`) and low-level `actuator` mode (`13,450 steps/s`).
- **6-Tier Baseline Suite**: Commercial RBC, AGC #4 Champion (`IDEAS`), Receding-Horizon MPC, plus verified 5-seed **PPO** & **SAC** RL baselines.

---

## 🚀 Quick Start

### Option 1 — Run Instantly in Your Browser (Recommended)
- **3D Single-Greenhouse Digital Twin**: [https://fulin-xia.xyz/greenhouse-sim/?lang=en](https://fulin-xia.xyz/greenhouse-sim/?lang=en)
- **4-Edition AGC 6-Compartment Benchmark**: [https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en)

### Option 2 — Local Preview
```bash
git clone https://github.com/Xia-FULIN/greenhouse-sim.git
cd greenhouse-sim
python -m http.server 8000
# Open http://localhost:8000/greenhouse_platform.html?lang=en
```

---

## 🏛️ Acknowledgements & Contact

- **Team IDEAS** — Prof. Tao Lin's Group, College of Biosystems Engineering and Food Science, **Zhejiang University**
- Experimental datasets courtesy of **Wageningen University & Research (WUR)** Autonomous Greenhouse Challenge (AGC Editions 1–4, 4TU.ResearchData) and **Open-Meteo ERA5** Historical Weather Archive.
- Interested in research collaboration or benchmark evaluation? Feel free to open an Issue or reach out via GitHub!

## License

Released under the [MIT License](LICENSE).
