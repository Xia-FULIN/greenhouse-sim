<div align="center">

# Venlo Greenhouse Digital Twin

**Interactive 3D Venlo Greenhouse Digital Twin & 4-Edition Autonomous Greenhouse Challenge Validation**

[![Live 3D Demo](https://img.shields.io/badge/Live_3D_Demo-Launch_Now-14805a?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/?lang=en)
[![4-Edition AGC Validation](https://img.shields.io/badge/AGC_1--4_Validation-Open_Dashboard-0284c7?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#license)

**[English](README.md) | [简体中文](README.zh-CN.md)**

*Developed by **Team IDEAS** (Prof. Tao Lin's Group, Zhejiang University) — Winner of the 4th Autonomous Greenhouse Challenge (2024)*

</div>

---

## 3D Greenhouse Simulation Showcase

Run a full physics-based Venlo glasshouse directly in your browser — watch real-time day/night sunlight, roof and side vents, thermal and blackout screens, LED grow lights, crop growth, and 3D energy and moisture flows respond to climate and control strategies.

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
- **Autonomous Control Benchmark**: Ready-to-use Python Gymnasium environment supporting Rule-Based Control (RBC), Model Predictive Control (MPC), and Reinforcement Learning (PPO / SAC).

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

## Quick Start

- **3D Digital Twin Platform**: [https://fulin-xia.xyz/greenhouse-sim/?lang=en](https://fulin-xia.xyz/greenhouse-sim/?lang=en)
- **4-Edition AGC Validation Dashboard**: [https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=en)

To run locally:
```bash
git clone https://github.com/Xia-FULIN/greenhouse-sim.git
cd greenhouse-sim
python -m http.server 8000
# Open http://localhost:8000/greenhouse_platform.html?lang=en
```

---

## Team & License

- **Team IDEAS** — Prof. Tao Lin's Group, Zhejiang University
- Open-source under the [MIT License](LICENSE).
