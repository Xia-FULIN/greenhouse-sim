<div align="center">

# 文洛型温室 3D 数字孪生仿真平台

**交互式 3D 文洛型温室数字孪生 · 四届国际自主温室挑战赛模拟验证**

[![在线 3D 演示](https://img.shields.io/badge/在线_3D_演示-立即体验-14805a?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/?lang=zh)
[![四届 AGC 验证看板](https://img.shields.io/badge/四届_AGC_验证看板-交互查看-0284c7?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh)
[![开源协议 MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#开源协议)

**[English](README.md) | [简体中文](README.zh-CN.md)**

*浙江大学林涛教授团队（Team IDEAS）研发 — 第四届国际自主温室挑战赛（2024）冠军团队*

</div>

---

## 3D 温室动态仿真展示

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
- **自主控制算法评测接口**：提供标准 Python Gymnasium 环境，可直接接入规则控制（RBC）、模型预测控制（MPC）与强化学习（PPO / SAC）算法进行训练与评测。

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

## 快速体验

- **单温室 3D 数字孪生平台**：[https://fulin-xia.xyz/greenhouse-sim/?lang=zh](https://fulin-xia.xyz/greenhouse-sim/?lang=zh)
- **四届 AGC 模拟验证看板**：[https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh)

本地运行：
```bash
git clone https://github.com/Xia-FULIN/greenhouse-sim.git
cd greenhouse-sim
python -m http.server 8000
# 浏览器访问 http://localhost:8000/greenhouse_platform.html?lang=zh
```

---

## 研发团队与开源协议

- **研发团队**：浙江大学林涛教授团队（Team IDEAS）
- **开源协议**：本项目基于 [MIT License](LICENSE) 开源。
