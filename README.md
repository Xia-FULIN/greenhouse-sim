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

### Representative Baseline Results

Each cell shows **Net Margin (€/m²)** on top and **Yield (kg/m²)** below.

| Task | RBC | Grower | IDEAS | MPC | PPO | SAC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **L1** · Cucumber | +39.84 €<br/><sub>44.9 kg</sub> | +33.17 €<br/><sub>35.3 kg</sub> | +44.50 €<br/><sub>42.1 kg</sub> | **+50.30 €**<br/><sub>55.0 kg</sub> | +31.24 €<br/><sub>38.6 kg</sub> | +28.91 €<br/><sub>34.2 kg</sub> |
| **L1** · Cherry Tomato | -2.79 €<br/><sub>7.7 kg</sub> | -3.08 €<br/><sub>5.5 kg</sub> | **+1.72 €**<br/><sub>7.0 kg</sub> | +0.65 €<br/><sub>10.4 kg</sub> | -6.31 €<br/><sub>0.0 kg</sub> | -3.28 €<br/><sub>5.5 kg</sub> |
| **L1** · Dwarf Tomato | -0.89 €<br/><sub>2.4 kg</sub> | -1.36 €<br/><sub>1.2 kg</sub> | **+3.86 €**<br/><sub>3.5 kg</sub> | -0.64 €<br/><sub>5.6 kg</sub> | -0.45 €<br/><sub>0.01 kg</sub> | +0.12 €<br/><sub>3.1 kg</sub> |
| **L2** · Beijing Winter (Base) | -12.66 €<br/><sub>0.2 kg</sub> | -10.66 €<br/><sub>0.04 kg</sub> | -7.94 €<br/><sub>0.9 kg</sub> | **-1.85 €**<br/><sub>5.4 kg</sub> | -8.07 €<br/><sub>0.0 kg</sub> | -12.96 €<br/><sub>0.5 kg</sub> |
| **L2** · Beijing Winter (Retrofit) | -4.58 €<br/><sub>1.5 kg</sub> | -5.97 €<br/><sub>0.5 kg</sub> | +0.53 €<br/><sub>2.4 kg</sub> | **+3.08 €**<br/><sub>5.2 kg</sub> | -5.84 €<br/><sub>0.0 kg</sub> | -7.08 €<br/><sub>1.3 kg</sub> |
| **L2** · Riyadh Hot (Retrofit) | +16.77 €<br/><sub>5.0 kg</sub> | +17.01 €<br/><sub>4.9 kg</sub> | **+19.36 €**<br/><sub>4.5 kg</sub> | +16.11 €<br/><sub>4.9 kg</sub> | +9.36 €<br/><sub>2.2 kg</sub> | +9.02 €<br/><sub>3.0 kg</sub> |
| **L3** · Dynamic Tariff | -14.26 €<br/><sub>2.3 kg</sub> | -9.86 €<br/><sub>1.0 kg</sub> | **+0.16 €**<br/><sub>3.2 kg</sub> | -10.83 €<br/><sub>5.1 kg</sub> | -2.03 €<br/><sub>0.0 kg</sub> | -6.34 €<br/><sub>2.8 kg</sub> |

*PPO and SAC are trained on L1 tasks and evaluated zero-shot on L2/L3 tasks.*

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
