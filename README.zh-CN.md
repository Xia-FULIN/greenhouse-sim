<div align="center">

# 🌱 文洛型玻璃温室数字孪生与自主控制基准（GreenhouseBench）

**交互式 3D 白盒温室机理仿真平台 · 四届国际自主温室挑战赛（30 隔间）统一校验 · 毫秒级 RL/MPC 控制基准**

[![在线 3D 体验](https://img.shields.io/badge/🌐_在线_3D_演示-立即体验-14805a?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/?lang=zh)
[![四届 AGC 基准看板](https://img.shields.io/badge/📊_四届_AGC_30隔间看板-交互查看-0284c7?style=for-the-badge)](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh)
[![开源协议: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#开源协议)

**[🇬🇧 English](README.md) · [🇨🇳 简体中文](README.zh-CN.md)**

*由**浙江大学林涛教授团队（Team IDEAS）**研发 —— 第四届国际自主温室挑战赛（AGC #4, 2024）冠军团队*

</div>

---

## 🎥 3D 温室数字孪生实时动态演示

> **浏览器零安装即开即用**：底层采用纯解析白盒物理内核（固定 `5 分钟`步长，严格热湿碳质量/能量守恒），实时驱动 3D 天空太阳轨迹、顶窗/侧窗开合、双层保温/遮黑幕布、顶部与株间 LED 补光、湿帘风机联锁降温、4 种作物三维生长以及 **3D 实时能量与水汽通量叠加视图**。

<div align="center">
  <img src="assets/readme/demo_3d_simulation.gif" alt="文洛型玻璃温室 3D 数字孪生实时仿真动画" width="96%" />
  <br/>
  <sub><i>基于真实历史气象（WUR AGC #4 / ERA5）的 3D 文洛型温室全天动态仿真：天窗开合、保温/遮黑幕布展开、夜间 LED 补光、实时环控曲线与 3D 能量流叠加。</i></sub>
</div>

<br/>

<div align="center">
  <img src="assets/readme/screenshot_platform_en.png" alt="3D 温室数字孪生平台与 3D 能量流叠加视图" width="96%" />
  <br/>
  <sub><i>单温室 3D 交互平台（<a href="https://fulin-xia.xyz/greenhouse-sim/?lang=zh">点击在线体验 ↗</a>）：内置 6 城市真实历史气象、模块化商业硬件改造、一键 A/B 差值对比（+Δ / -Δ）与实时能量/水汽通量诊断。</i></sub>
</div>

---

## ✨ 核心亮点

| 模块能力 | 核心技术特色 |
| :--- | :--- |
| **🏗️ 纯白盒解析物理底座** | 显式求解屋面玻璃节点（$T_{\text{cover}}, T_{\text{sky}}$ 长波辐射、风速对流、Lewis 屋面结露）、地坪热容、自然/机械通风、湿帘绝热蒸发与 CO₂ 质量守恒；**零黑盒神经网络残差**，**能量闭合误差 0.000%**。 |
| **⚡ 毫秒级双端物理同源** | Python 科研底座与浏览器 JS 引擎严格共享 `SHARED_PHYSICS_PARAMS` 物理契约。单核 CPU 吞吐达 **9,524 steps/s**（设定点模式）与 **13,450 steps/s**（执行器模式），可直接支撑大规模 RL / MPC / LLM Agent 训练评测。 |
| **🌍 6 城市真实历史气象包** | 内置 **荷兰瓦赫宁根（WUR AGC #4 实测）** 及 **北京、上海、昆明、西班牙阿尔梅里亚、加拿大利明顿（Open-Meteo ERA5 实测）** 6 城市逐时历史气象包（5 分钟线性插值），同时保留晴/阴/雨/雪等手工测试预设。 |
| **🏆 真实竞赛冠军策略基线** | 原生集成 **第四届国际自主温室挑战赛冠军（Team IDEAS）** 真实气候与谷电补光策略，并与平衡稳健、高产强化、节能低碳及自定义/MPC/RL 控制器同台对比。 |
| **🔧 模块化商业硬件改造** | 支持一键切换单/双层玻璃、AR 减反膜、屋面刷白、外遮阳网（`> 500 W/m² & ≥ 27°C`）、侧窗通风、**湿帘风机降温（含顶窗/侧窗自动关闭物理联锁）**、热回收除湿机、环流风机（HAF）、顶部/株间 LED 补光及地轨/生长管。 |
| **🍅 四大作物生理模型插件** | 覆盖 **矮生番茄**（AGC #4）、**水培生菜**（Van Henten 双状态，AGC #3）、高架 **樱桃番茄**（AGC #2）与 **黄瓜**（AGC #1），支持分阶段动态扩距、分批/清园采收以及高温落花与持续高湿结露灰霉病不可逆胁迫。 |
| **🔄 一键 A/B 差值与中英双语** | 点击「对比差异」锁定任意基准方案，切换地区、策略或硬件改造后即刻在 3D 能量流与指标卡上呈现同一步瞬时/累计 `+Δ / -Δ` 变化；支持中英文界面一键无损切换（`?lang=zh` / `?lang=en`）。 |

---

## 📊 四届自主温室挑战赛（30 个实棚隔间）统一验证

采用严格的 **仅对照隔间标定（Reference-Only Calibration，零数据泄漏）** 协议，在同一套开源白盒微气候物理底座上跨四届 WUR 国际自主温室挑战赛（2018–2024，4 种作物、5 个季节、30 个实棚隔间）完成盲测验证：

<div align="center">
  <img src="assets/readme/screenshot_agc4_benchmark.png" alt="四届国际自主温室挑战赛 6 隔间统一校验看板" width="96%" />
  <br/>
  <sub><i>四届 AGC 6 隔间全周期回放与误差审计看板（<a href="https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh">在线打开看板 ↗</a>）。</i></sub>
</div>

| 届次 | 作物与季节 | 实棚隔间数 | 校验与数据审计亮点 |
| :--- | :--- | :---: | :--- |
| **AGC #4 (2024)** | 盆栽矮生番茄（秋季） | 6 | 仅 Reference 标定白盒校验；跨隔间产量排序 Spearman **ρ = +0.90**；完整接入 **Team IDEAS** 冠军真实策略。 |
| **AGC #3 (2022)** | 水培生菜（冬春 + 夏季） | 12 | 首次发现并定量修复夏季气象时间标签错位 24 小时（`t − 24h`，解耦温度 RMSE `3.41 → 2.30°C`）；比例阀 CO₂ 投加将 CO₂ RMSE 降至 `114.6–128.5 ppm`。 |
| **AGC #2 (2019–20)** | 高架樱桃番茄（冬春季） | 6 | 全周期微气候、供热、CO₂ 单位量纲审计（`kg/ha/h` vs `mg/m²/s`）与跨隔间产量排序 Spearman **ρ = +0.50**。 |
| **AGC #1 (2018)** | 高架黄瓜（秋季） | 6 | 统一文洛型微气候物理底座跨全部 5 支 AI 队伍 + 荷兰人工对照隔间盲测校验。 |

---

## 🤖 GreenhouseBench v1.0（面向 RL / MPC 的自主控制基准）

除浏览器 3D 数字孪生外，项目还内置兼容 **Gymnasium** 的高速自主控制基准 **GreenhouseBench v1.0**：

- **三层 12 项基准任务**：`L1`（荷兰 AGC 同分布基准）、`L2`（跨作物 / 跨季节 OOD 泛化）、`L3`（极端气候与商业硬件改造：北京严寒冬季、上海湿热夏季、西班牙干热夏季、加拿大冬季）。
- **双控制模式**：高层设定点模式（`9,524 steps/s`）与底层执行器直控模式（`13,450 steps/s`）。
- **多阶基线矩阵**：商业规则控制器（RBC）、AGC #4 冠军策略（IDEAS）、滚动时域优化（MPC）以及 5 种子 **PPO / SAC** 深度强化学习基准。

---

## 🚀 快速体验

### 方式一：浏览器直接访问（推荐）
- **单温室 3D 数字孪生平台**：[https://fulin-xia.xyz/greenhouse-sim/?lang=zh](https://fulin-xia.xyz/greenhouse-sim/?lang=zh)
- **四届 AGC 6 隔间验证看板**：[https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh](https://fulin-xia.xyz/greenhouse-sim/six_compartments.html?lang=zh)

### 方式二：本地启动预览
```bash
git clone https://github.com/Xia-FULIN/greenhouse-sim.git
cd greenhouse-sim
python -m http.server 8000
# 浏览器打开 http://localhost:8000/greenhouse_platform.html?lang=zh
```

---

## 🏛️ 致谢与合作联系

- **研发团队**：**浙江大学**生物系统工程与食品科学学院 林涛教授团队（**Team IDEAS**）
- **数据来源**：瓦赫宁根大学及研究中心（WUR）国际自主温室挑战赛 1–4 届公开数据集（4TU.ResearchData）与 Open-Meteo ERA5 历史气象归档。
- 欢迎设施农业、数字孪生、强化学习与最优控制领域的同行通过 GitHub Issue 交流讨论或开展科研合作！

## 开源协议

本项目基于 [MIT License](LICENSE) 开源发布。
