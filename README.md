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

## 3D Greenhouse Simulation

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
- **Dual Action Spaces & Hybrid RL-MPC**: Switch seamlessly between `control_mode="setpoint"`, `control_mode="actuator"`, and **Hybrid RL-MPC / Residual RL** (`make_residual_env`) with a white-box physical safety shield.
- **Built-in Baselines**: Standard RBC, Dutch Grower Reference, AGC 4th Champion (**IDEAS**), 24h Tariff-Aware **MPC**, **PPO / TD3 / SAC**, **Hybrid RL-MPC**, and **Supervisory LLM Agent + SafeLoop** (`tools/run_llm_agent_benchmark.py`).

### Baseline Results

Each cell shows **Net Margin (€/m²)** on top and **Yield (kg/m²)** below.

| Task | RBC | Grower | IDEAS | MPC | PPO | SAC | RL-MPC | LLM Agent |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **L1** · Cucumber | +39.84 €<br/><sub>44.9 kg</sub> | +33.17 €<br/><sub>35.3 kg</sub> | **+53.54 €**<br/><sub>53.0 kg</sub> | +44.12 €<br/><sub>47.2 kg</sub> | +49.55 €<br/><sub>51.8 kg</sub> | +36.98 €<br/><sub>43.6 kg</sub> | +48.17 €<br/><sub>54.1 kg</sub> | +46.18 €<br/><sub>42.6 kg</sub> |
| **L1** · Dwarf Tomato | -0.89 €<br/><sub>2.4 kg</sub> | -1.36 €<br/><sub>1.2 kg</sub> | **+3.86 €**<br/><sub>3.5 kg</sub> | +3.82 €<br/><sub>3.3 kg</sub> | -0.37 €<br/><sub>0.04 kg</sub> | -1.92 €<br/><sub>2.1 kg</sub> | +3.64 €<br/><sub>3.2 kg</sub> | +2.50 €<br/><sub>2.7 kg</sub> |
| **L2** · Beijing Winter (Retrofit) | -4.58 €<br/><sub>1.5 kg</sub> | -5.97 €<br/><sub>0.5 kg</sub> | +0.53 €<br/><sub>2.4 kg</sub> | -0.85 €<br/><sub>2.0 kg</sub> | -4.72 €<br/><sub>0.0 kg</sub> | -6.60 €<br/><sub>0.7 kg</sub> | **+0.93 €**<br/><sub>2.5 kg</sub> | -2.67 €<br/><sub>1.3 kg</sub> |
| **L2** · Shanghai Humid (Retrofit) | +1.97 €<br/><sub>6.1 kg</sub> | +2.26 €<br/><sub>5.9 kg</sub> | +3.46 €<br/><sub>5.6 kg</sub> | +3.39 €<br/><sub>5.6 kg</sub> | +2.40 €<br/><sub>5.1 kg</sub> | -6.75 €<br/><sub>3.2 kg</sub> | +3.09 €<br/><sub>5.5 kg</sub> | **+3.70 €**<br/><sub>5.5 kg</sub> |
| **L2** · Riyadh Hot (Retrofit) | +16.77 €<br/><sub>5.0 kg</sub> | +17.01 €<br/><sub>4.9 kg</sub> | **+19.36 €**<br/><sub>4.5 kg</sub> | +19.30 €<br/><sub>4.5 kg</sub> | +17.05 €<br/><sub>4.2 kg</sub> | +0.27 €<br/><sub>1.8 kg</sub> | +18.72 €<br/><sub>4.4 kg</sub> | +19.06 €<br/><sub>4.4 kg</sub> |
| **L3** · Dynamic Tariff | -14.26 €<br/><sub>2.3 kg</sub> | -9.86 €<br/><sub>1.0 kg</sub> | +0.16 €<br/><sub>3.2 kg</sub> | **+0.71 €**<br/><sub>3.2 kg</sub> | -2.00 €<br/><sub>0.0 kg</sub> | -12.29 €<br/><sub>2.4 kg</sub> | +0.62 €<br/><sub>3.1 kg</sub> | +0.62 €<br/><sub>2.3 kg</sub> |

*PPO, SAC, and RL-MPC show unified 5-seed means (1h decision + 24h forecast). LLM Agent uses zero-shot daily supervisory planning (`deepseek-flash`) with 3-day reflection and white-box safety shielding (94.7–97.3% JSON validity).*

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
from greenhouse_digital_twin.benchmark.baselines import make_residual_env

print(list_tasks())  # 12 standardized L1/L2/L3 tasks

# Standard Gymnasium env (setpoint or direct actuator mode)
env = make_env("L1-agc4-dwarf", control_mode="setpoint", decision_interval_steps=12, include_forecast=True)
obs, info = env.reset(seed=0)
obs, reward, terminated, truncated, info = env.step(env.action_space.sample())

# Hybrid RL-MPC / Residual-IDEAS env with white-box safety shield
res_env = make_residual_env("L1-agc4-dwarf", base="mpc", use_safety_shield=True)
```

---

## Data Attribution & Acknowledgements

This platform and benchmark are developed strictly for **academic research and scientific publication** (non-commercial). We gratefully acknowledge **Wageningen University & Research (WUR)** (Greenhouse Technology & Autonomous Cultivation) for organizing the **Autonomous Greenhouse Challenge (AGC 1–4)** and openly publishing the four benchmark datasets via **4TU.ResearchData**, which made cross-edition validation possible:

- **AGC #1 (2018, Cucumber)** — Hemming et al., *Sensors* 19(8):1807 (2019) · Dataset: `10.4121/uuid:e4987a7b-04dd-4c89-9b18-883aad30ba9a`
- **AGC #2 (2019–2020, Cherry Tomato)** — Hemming et al., *Sensors* 20(22):6430 (2020) · Dataset: `10.4121/uuid:88d22c60-21b3-4ea8-90db-20249a5be2a7`
- **AGC #3 (2022, Hydroponic Lettuce)** — Petropoulou et al., *Sensors* 23(6):2929 (2023) · Dataset: `10.4121/21960932.v1`
- **AGC #4 (2024, Dwarf Tomato)** — Maree et al., *Sensors* 25(14):4321 (2025) · Dataset: `10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1`
- **Global Historical Weather Packs** — Sourced from the Copernicus **ERA5** archive via Open-Meteo.

---

## Team & License

- **Team IDEAS** — Prof. Tao Lin's Group, College of Biosystems Engineering and Food Science, Zhejiang University
- Open-source under the [MIT License](LICENSE).
