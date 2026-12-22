<div align="center">

# 文洛型温室 3D 数字孪生与自主控制基准（GreenhouseBench）

**交互式 3D 文洛型温室数字孪生 · 四届国际自主温室挑战赛模拟验证 · 自主控制算法基准**

[![在线 3D 演示](https://img.shields.io/badge/在线_3D_演示-立即体验-14805a?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/?lang=zh)
[![四届 AGC 验证看板](https://img.shields.io/badge/四届_AGC_验证看板-交互查看-0284c7?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh)
[![开源协议 MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#开源协议)

**[English](README.md) | [简体中文](README.zh-CN.md)**

*浙江大学林涛教授团队（Team IDEAS）研发 — 第四届国际自主温室挑战赛（2024）冠军团队*

</div>

---

## 3D 温室动态仿真

打开浏览器即可零安装运行文洛型玻璃温室物理仿真：实时呈现昼夜光照变化、天窗与侧窗开合、保温与遮黑幕布展开、LED 补光、作物三维生长以及实时 3D 能量与水汽通量分布。

<div align="center">
  <img src="assets/readme/demo_3d_simulation.gif" alt="文洛型玻璃温室 3D 实时仿真动画" width="96%" />
  <br/>
  <sub><i>3D 文洛型温室全天动态仿真：光照变化、天窗与幕布动作、夜间补光、实时环控曲线与 3D 能量流叠加。</i></sub>
</div>

<br/>

<div align="center">
  <img src="assets/readme/screenshot_platform_en.png" alt="文洛型温室 3D 数字孪生主界面" width="96%" />
  <br/>
  <sub><i>单温室 3D 交互仿真平台（<a href="https://fulin-xia.xyz/greenhouse-sim/?lang=zh">点击在线体验 ↗</a>），支持 3D 能量流实时诊断与 A/B 方案对比。</i></sub>
</div>

---

## 核心功能亮点

- **执行器直控 + 设定点控制双模式**：既可以通过目标温光湿与 CO2 设定点进行策略仿真，也可以直接操控加热管道、天窗/侧窗、双层幕布、LED 调光、CO2 补气与喷雾等底层执行器。
- **交互式 3D 温室与实时能量流**：全三维动态展示温室结构、设备运行状态、作物生长过程，并可叠加查看屋面、通风、冠层与管道的实时热量和水汽去向。
- **6 城市真实历史气象**：内置荷兰瓦赫宁根、北京、上海、昆明、西班牙阿尔梅里亚、加拿大利明顿 6 个典型气候区的真实历史气象数据，同时支持自定义天气场景。
- **模块化温室硬件选配**：支持自由组合玻璃材质、屋面刷白、外遮阳网、侧窗通风、湿帘风机降温、除湿机、环流风机、顶部与株间 LED 补光及加热管道，直观对比改造收益。
- **4 种作物与冠军策略对比**：覆盖矮生番茄、樱桃番茄、黄瓜、水培生菜四种作物，内置第四届冠军（Team IDEAS）策略，支持一键 A/B 差值对比产量、能耗与收益。

---

## 四届国际自主温室挑战赛模拟验证

基于同一套机理仿真底座，在荷兰瓦赫宁根大学四届国际自主温室挑战赛（2018–2024）共 **4 种作物、30 个实棚隔间** 的公开实测数据上完成全周期模拟验证：

<div align="center">
  <img src="assets/readme/screenshot_agc4_benchmark.png" alt="四届国际自主温室挑战赛 6 隔间验证看板" width="96%" />
  <br/>
  <sub><i>四届 AGC 6 隔间全周期回放与误差对比看板（<a href="https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh">在线打开看板 ↗</a>）。</i></sub>
</div>

| 比赛届次 | 作物与季节 | 验证隔间数 | 平均温度 RMSE | 平均湿度 RMSE |
| :--- | :--- | :---: | :---: | :---: |
| **第四届 AGC（2024）** | 矮生番茄（秋季） | 6 | 1.51 °C | 8.5% |
| **第三届 AGC（2022）** | 水培生菜（冬春 / 夏季） | 12 | 1.79 °C / 2.17 °C | 8.1% / 11.5% |
| **第二届 AGC（2019–20）** | 樱桃番茄（冬春季） | 6 | 1.68 °C | 8.7% |
| **第一届 AGC（2018）** | 黄瓜（秋季） | 6 | 1.75 °C | 7.7% |

---

## GreenhouseBench 自主控制算法基准

仓库同步开源了完整的 Python 自主控制评测基准 **GreenhouseBench**（位于 `greenhouse_digital_twin/benchmark/`），标准兼容 Gymnasium，可直接用于评测规则控制（RBC）、模型预测控制（MPC）、强化学习（PPO / SAC）与智能体控制算法：

- **三层 12 项标准任务**：
  - **L1（荷兰 AGC 标准场景，4 项）**：基于真实 AGC 气象的黄瓜、樱桃番茄、水培生菜、矮生番茄种植控制。
  - **L2（极端气候与硬件改造，6 项）**：北京严寒冬季、上海湿热夏季、利雅得高温干热场景下的基础温室与改造温室对比。
  - **L3（分时电价与鲁棒性，2 项）**：峰谷动态电价调度与传感器故障容错测试。
- **双模式控制与混合 RL-MPC**：支持高层设定点控制（`setpoint`）、底层执行器直控（`actuator`）以及带白盒安全护盾的 **混合 RL-MPC / 残差强化学习**（`make_residual_env`）。
- **内置多阶基线**：包含标准规则控制器、荷兰种植者对照、第四届冠军（**IDEAS**）、24h 峰谷电价 **MPC**、**PPO / TD3 / SAC**、**混合 RL-MPC** 以及 **大模型 Agent + SafeLoop**（`tools/run_llm_agent_benchmark.py`）。

### 基线对比

每格上方为 **净收益（€/m²）**，下方为 **产量（kg/m²）**。

| 任务 | 规则 RBC | 种植者对照 | IDEAS 冠军 | 24h MPC | PPO | SAC | RL-MPC | 大模型 Agent |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **L1** · 黄瓜 | +39.84 €<br/><sub>44.9 kg</sub> | +33.17 €<br/><sub>35.3 kg</sub> | +44.50 €<br/><sub>42.1 kg</sub> | +44.12 €<br/><sub>47.2 kg</sub> | **+49.55 €**<br/><sub>51.8 kg</sub> | +36.98 €<br/><sub>43.6 kg</sub> | +48.17 €<br/><sub>54.1 kg</sub> | +46.18 €<br/><sub>42.6 kg</sub> |
| **L1** · 矮生番茄 | -0.89 €<br/><sub>2.4 kg</sub> | -1.36 €<br/><sub>1.2 kg</sub> | **+3.86 €**<br/><sub>3.5 kg</sub> | +3.82 €<br/><sub>3.3 kg</sub> | -0.37 €<br/><sub>0.04 kg</sub> | -1.92 €<br/><sub>2.1 kg</sub> | +3.64 €<br/><sub>3.2 kg</sub> | +2.50 €<br/><sub>2.7 kg</sub> |
| **L2** · 北京冬季（改造） | -4.58 €<br/><sub>1.5 kg</sub> | -5.97 €<br/><sub>0.5 kg</sub> | +0.53 €<br/><sub>2.4 kg</sub> | -0.85 €<br/><sub>2.0 kg</sub> | -4.72 €<br/><sub>0.0 kg</sub> | -6.60 €<br/><sub>0.7 kg</sub> | **+0.93 €**<br/><sub>2.5 kg</sub> | -2.67 €<br/><sub>1.3 kg</sub> |
| **L2** · 上海湿热（改造） | +1.97 €<br/><sub>6.1 kg</sub> | +2.26 €<br/><sub>5.9 kg</sub> | +3.46 €<br/><sub>5.6 kg</sub> | +3.39 €<br/><sub>5.6 kg</sub> | +2.40 €<br/><sub>5.1 kg</sub> | -6.75 €<br/><sub>3.2 kg</sub> | +3.09 €<br/><sub>5.5 kg</sub> | **+3.70 €**<br/><sub>5.5 kg</sub> |
| **L2** · 利雅得高温（改造） | +16.77 €<br/><sub>5.0 kg</sub> | +17.01 €<br/><sub>4.9 kg</sub> | **+19.36 €**<br/><sub>4.5 kg</sub> | +19.30 €<br/><sub>4.5 kg</sub> | +17.05 €<br/><sub>4.2 kg</sub> | +0.27 €<br/><sub>1.8 kg</sub> | +18.72 €<br/><sub>4.4 kg</sub> | +19.06 €<br/><sub>4.4 kg</sub> |
| **L3** · 动态峰谷电价 | -14.26 €<br/><sub>2.3 kg</sub> | -9.86 €<br/><sub>1.0 kg</sub> | +0.16 €<br/><sub>3.2 kg</sub> | **+0.71 €**<br/><sub>3.2 kg</sub> | -2.00 €<br/><sub>0.0 kg</sub> | -12.29 €<br/><sub>2.4 kg</sub> | +0.62 €<br/><sub>3.1 kg</sub> | +0.62 €<br/><sub>2.3 kg</sub> |

*PPO、SAC 与 RL-MPC 均为统一口径多种子均值；大模型 Agent（`deepseek-flash`）采用零训练每日监督规划 + 3 天反思记忆 + 白盒安全护盾（JSON 合规率 94.7–97.3%）。*

---

## 快速开始

### 1. 浏览器 3D 平台（零安装）
- **单温室 3D 数字孪生平台**：[https://fulin-xia.xyz/greenhouse-sim/?lang=zh](https://fulin-xia.xyz/greenhouse-sim/?lang=zh)
- **四届 AGC 模拟验证看板**：[https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh)

### 2. 本地运行 GreenhouseBench
```bash
git clone https://github.com/Xia-FULIN/greenhouse-sim.git
cd greenhouse-sim
pip install -r requirements.txt

# 运行全部 12 项基准任务的基线对比
python tools/run_greenhouse_bench_leaderboard.py

# 运行基准环境测试
pytest tests/test_greenhouse_bench.py
```

Python 调用示例：
```python
from greenhouse_digital_twin.benchmark import make_env, list_tasks
from greenhouse_digital_twin.benchmark.baselines import make_residual_env

print(list_tasks())  # 查看全部 12 项 L1/L2/L3 基准任务

# 标准 Gymnasium 环境（设定点或执行器直控）
env = make_env("L1-agc4-dwarf", control_mode="setpoint", decision_interval_steps=12, include_forecast=True)
obs, info = env.reset(seed=0)
obs, reward, terminated, truncated, info = env.step(env.action_space.sample())

# 混合 RL-MPC / Residual-IDEAS 残差强化学习环境（含白盒安全护盾）
res_env = make_residual_env("L1-agc4-dwarf", base="mpc", use_safety_shield=True)
```

---

## 数据来源与致谢

本平台与基准仅用于**学术研究与科研论文发表**（非商业用途）。诚挚感谢**荷兰瓦赫宁根大学及研究中心（Wageningen University & Research, WUR）**温室技术与自主栽培团队主办全部四届**国际自主温室挑战赛（AGC 1–4）**并在 **4TU.ResearchData** 公开全部实测基准数据集，为本项目的跨届验证奠定了坚实基础：

- **第 1 届 AGC #1（2018 · 黄瓜）** — Hemming et al., *Sensors* 19(8):1807 (2019) · 数据集：`10.4121/uuid:e4987a7b-04dd-4c89-9b18-883aad30ba9a`
- **第 2 届 AGC #2（2019–2020 · 樱桃番茄）** — Hemming et al., *Sensors* 20(22):6430 (2020) · 数据集：`10.4121/uuid:88d22c60-21b3-4ea8-90db-20249a5be2a7`
- **第 3 届 AGC #3（2022 · 水培生菜）** — Petropoulou et al., *Sensors* 23(6):2929 (2023) · 数据集：`10.4121/21960932.v1`
- **第 4 届 AGC #4（2024 · 矮生番茄）** — Maree et al., *Sensors* 25(14):4321 (2025) · 数据集：`10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1`
- **全球历史气象包** — 来源于 Copernicus **ERA5** 历史再分析数据集（Open-Meteo）。

---

## 研发团队与开源协议

- **研发团队**：浙江大学生物系统工程与食品科学学院 林涛教授团队（Team IDEAS）
- **开源协议**：本项目基于 [MIT License](LICENSE) 开源。
