<div align="center">

# Venlo Greenhouse Digital Twin & GreenhouseBench

**Interactive 3D Venlo Greenhouse Digital Twin · 4-Edition AGC Validation · Gymnasium Control Benchmark**

[![Live 3D Demo](https://img.shields.io/badge/Live_3D_Demo-Launch_Now-14805a?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/?lang=en)
[![4-Edition AGC Validation](https://img.shields.io/badge/AGC_1--4_Validation-Open_Dashboard-0284c7?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#license)

**[English](README.md) | [简体中文](README.zh-CN.md)**

*Developed by **Team IDEAS** (Prof. Tao Lin's Group, Zhejiang University) — Winner of the 4th Autonomous Greenhouse Challenge (2024)*

</div>

---

## 3D Greenhouse Simulation Showcase

Run a physics-based Venlo glasshouse directly in your browser — watch real-time day/night sunlight, roof and side vents, thermal and blackout screens, LED grow lights, crop growth, and 3D energy and moisture flows respond to weather and control strategies.

<div align="center">
  <img src="assets/readme/demo_3d_simulation.gif" alt="Interactive 3D Venlo Greenhouse Simulation" width="96%" />
  <br/>
  <sub><i>Real-time 3D Venlo greenhouse simulation with dynamic lighting, vents, screens, LEDs, telemetry curves, and 3D energy flow overlay.</i></sub>
</div>

<br/>

<div align="center">
  <img src="assets/readme/screenshot_platform_en.png" alt="3D Greenhouse Digital Twin Interface" width="96%" />
  <br/>
  <sub><i>Single-Greenhouse 3D Platform (<a href="https://fulin-xia.xyz/greenhouse-sim/?lang=en">Launch Live Demo ↗</a>) with real-time 3D Energy Flow diagnostics and A/B strategy comparison.</i></sub>
</div>

---

## Core Features

- **Dual Control Modes (Direct Actuator & Setpoint Control)**: Control the greenhouse either through high-level climate setpoints (temperature, humidity, CO2, lighting) or by directly driving low-level actuators (heating pipes, roof/side vents, thermal & blackout screens, LED dimming, CO2 dosing, and fogging).
- **Interactive 3D Digital Twin & Live Energy Flow**: Real-time 3D visualization of greenhouse structure, actuator movements, crop canopy growth, and floating energy/moisture flow diagnostics.
- **6-City Real Historical Weather**: Built-in real historical weather for **Wageningen (NL)**, **Beijing (CN)**, **Shanghai (CN)**, **Kunming (CN)**, **Almeria (ES)**, and **Leamington (CA)**, plus customizable weather presets.
- **Modular Greenhouse Hardware Retrofits**: Flexibly configure glass type, roof whitewash, exterior shade screens, side vents, evaporative Pad & Fan cooling, dehumidifiers, circulation fans, top & inter-canopy LEDs, and heating pipes.
- **4 Crops & Champion Strategy Comparison**: Supports **Dwarf Tomato**, **Cherry Tomato**, **Cucumber**, and **Hydroponic Lettuce**, with the **AGC 4th Edition Champion (Team IDEAS)** strategy built in and one-click A/B difference comparison.

---

## 4-Edition Autonomous Greenhouse Challenge Validation

Validated across all four editions of the Wageningen University & Research **Autonomous Greenhouse Challenge (2018–2024)** covering **4 crops and 30 real greenhouse compartments** under a single unified physics model:

<div align="center">
  <img src="assets/readme/screenshot_agc4_benchmark.png" alt="4-Edition AGC 6-Compartment Validation Dashboard" width="96%" />
  <br/>
  <sub><i>Interactive 4-Edition AGC 6-Compartment Validation Dashboard (<a href="https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en">Open Dashboard ↗</a>).</i></sub>
</div>

| Edition | Crop & Season | Compartments | Avg. Temp RMSE | Avg. RH RMSE |
| :--- | :--- | :---: | :---: | :---: |
| **AGC 4th (2024)** | Dwarf Tomato (Autumn) | 6 | 1.51 °C | 8.5% |
| **AGC 3rd (2022)** | Hydroponic Lettuce (Winter / Summer) | 12 | 1.79 °C / 2.17 °C | 8.1% / 11.5% |
| **AGC 2nd (2019–20)** | Cherry Tomato (Winter–Spring) | 6 | 1.68 °C | 8.7% |
| **AGC 1st (2018)** | Cucumber (Autumn) | 6 | 1.75 °C | 7.7% |

---

## GreenhouseBench (Gymnasium RL / MPC Benchmark)

This repository includes the full Python **GreenhouseBench** suite (`greenhouse_digital_twin/benchmark/`) for evaluating autonomous greenhouse control algorithms (RBC, MPC, PPO, SAC, or LLM agents):

- **12 Standardized Tasks across 3 Tiers**:
  - **L1 (Dutch AGC Standard, 4 tasks)**: Cucumber, Cherry Tomato, Hydroponic Lettuce, and Dwarf Tomato under real WUR AGC weather.
  - **L2 (Extreme Climates & Hardware Retrofits, 6 tasks)**: Beijing cold winter, Shanghai humid summer, and Riyadh dry heat — comparing unretrofitted vs. retrofitted commercial greenhouses.
  - **L3 (Tariff & Robustness, 2 tasks)**: Time-of-use dynamic electricity tariffs and sensor-fault robustness.
- **Dual Action Spaces**: Switch seamlessly between `control_mode="setpoint"` and `control_mode="actuator"`.
- **Built-in Baselines**: Standard RBC, Dutch Grower Reference, AGC 4th Champion (**IDEAS**), Economic MPC, and RL training scripts (`tools/train_benchmark_rl.py`).

### Representative Baseline Results (Net Margin EUR/m² | Yield kg/m²)

| Task | RBC-Standard | Grower-Ref | IDEAS-Champion | Economic-MPC | PPO (5-seed) | SAC (5-seed) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `L1-agc1-cucumber` | +39.84 € (44.9 kg) | +33.17 € (35.3 kg) | +44.50 € (42.1 kg) | **+50.30 €** (55.0 kg) | — | — |
| `L1-agc2-cherry` | -2.79 € (7.7 kg) | -3.08 € (5.5 kg) | **+1.72 €** (7.0 kg) | +0.65 € (10.4 kg) | — | — |
| `L1-agc4-dwarf` | -0.89 € (2.4 kg) | -1.36 € (1.2 kg) | **+3.86 €** (3.5 kg) | -0.64 € (5.6 kg) | -0.45 ± 0.29 € (0.01 kg) | +0.12 ± 0.49 € (3.1 kg) |
| `L2-beijing-winter-base` | -12.66 € (0.2 kg) | -10.66 € (0.04 kg) | -7.94 € (0.9 kg) | **-1.85 €** (5.4 kg) | -8.07 ± 1.30 € (0.0 kg) | -12.96 ± 1.88 € (0.5 kg) |
| `L2-beijing-winter-retrofit` | -4.58 € (1.5 kg) | -5.97 € (0.5 kg) | +0.53 € (2.4 kg) | **+3.08 €** (5.2 kg) | -5.84 ± 0.92 € (0.0 kg) | -7.08 ± 3.02 € (1.3 kg) |
| `L2-riyadh-hot-retrofit` | +16.77 € (5.0 kg) | +17.01 € (4.9 kg) | **+19.36 €** (4.5 kg) | +16.11 € (4.9 kg) | — | — |
| `L3-dynamic-tariff-safety` | -14.26 € (2.3 kg) | -9.86 € (1.0 kg) | **+0.16 €** (3.2 kg) | -10.83 € (5.1 kg) | -2.03 ± 0.43 € (0.0 kg) | -6.34 ± 3.62 € (2.8 kg) |

*PPO (200k steps) and SAC (100k steps) are trained on `L1-agc4-dwarf` (5 random seeds) and evaluated zero-shot on L2/L3 tasks.*

---

## Quick Start

### 1. Browser 3D Platform (No Install)
- **3D Digital Twin**: [https://fulin-xia.xyz/greenhouse-sim/?lang=en](https://fulin-xia.xyz/greenhouse-sim/?lang=en)
- **4-Edition AGC Dashboard**: [https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en)

### 2. Python GreenhouseBench
```bash
git clone https://github.com/Xia-FULIN/greenhouse-sim.git
cd greenhouse-sim
pip install -r requirements.txt

# Run all 12 benchmark tasks across built-in baselines
python tools/run_greenhouse_bench_leaderboard.py

# Run benchmark test suite
pytest tests/test_greenhouse_bench.py
```

Minimal Python API example:
```python
from greenhouse_digital_twin.benchmark import make_env, list_tasks

print(list_tasks())  # 12 standardized L1/L2/L3 tasks

env = make_env("L1-agc4-dwarf", control_mode="setpoint")  # or control_mode="actuator"
obs, info = env.reset(seed=0)
action = env.action_space.sample()
obs, reward, terminated, truncated, info = env.step(action)
```

---

## Team & License

- **Team IDEAS** — Prof. Tao Lin's Group, Zhejiang University
- Open-source under the [MIT License](LICENSE).
