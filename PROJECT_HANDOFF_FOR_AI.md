# 温室数字孪生与跨作物仿真平台 — AI 接力交接文档

> **项目根目录**：`c:\Users\kyle\greenhouse simulation`（GitHub Pages 部署目录：`C:\Users\kyle\greenhouse-sim-pages`）  
> **当前最新提交**：`ec464c6`（本地 `master`） / `503fb3c`（Pages `main`）  
> **测试基线**：`.venv` 下 `pytest -q` **85 passed**（全绿）

---

## 1. 项目定位与当前成果

本项目是一个**机理驱动的 Venlo 玻璃温室数字孪生与跨作物仿真平台**，包含两大核心部分：
1. **3D 交互式单温室数字孪生网页平台**（类似 WUR KASSIM，但支持动态日历时序、多地区全景气象、结构改造约束与 4 种作物形态演进）；
2. **跨 4 届自主温室挑战赛（AGC #1–#4，2018–2024，共 30 个实验隔间）的通用基准与全闭环验证系统**（严格仅用每届 `Reference` 对照隔间标定，其余 5 支参赛队 100% 盲测）。

### 线上与本地访问地址
- **本地预览服务**：`http://127.0.0.1:18088/`（启动脚本：`tools/serve_kassim_3d.py`）
  - 单温室 3D 模拟：`greenhouse_platform.html`
  - 四届 30 隔间对比：`six_compartments.html`
  - 系统全景总结页：`project_summary.html`
- **GitHub Pages（已同步最新）**：`https://fulin-xia.xyz/greenhouse-sim/`
- **Cloudflare Workers**：`https://greenhouse-platform.s5-worker.workers.dev/`（注意：此前更新了第 1–3 届数据，需重新登录 Cloudflare 插件授权后才能同步最新静态资源）

---

## 2. 仓库核心文件地图

### A. 核心 Python 仿真内核（`greenhouse_digital_twin/`）
- **通用微气候底座**：`greenhouse_digital_twin/physics/universal_microclimate.py`
  - `MicroclimateParams`、`EDITION_HARDWARE_SPECS`、`UniversalMicroclimateSimulator`
  - 含双热容显热模型（空气 `cap_th` + 建筑地面 `cap_mass`）、指数欧拉积分、双幕布三次方阻风与光学/热辐射分离、轨管+生长管（含停泵 25 min 指数余热衰减）、喷雾/冷凝水汽平衡、CO₂ 质量平衡。
- **Hoogendoorn IISI 环控电脑模型**：`greenhouse_digital_twin/control/iisi_climate_computer.py`
  - `HoogendoornIISIComputer`、`IISIParams`、`IISISetpoints`
  - 仅输入设定点（`VIP`）与温湿度，输出 5 分钟步长执行器动作：天窗 PI + 室外风温抑制 + HD 排湿 PI（含干燥误触发保护 `0.2 < hd_sp <= 6.5 and rh > 72%`）+ 降雨关窗 + 管道比例控制 + 水泵滞回（`30.5°C` 开 / `21.5°C` 关）+ 双幕布/LED 机械行程限速跟踪。
- **4 大独立作物生理与产量模型**：`greenhouse_digital_twin/crop/crop_models.py`
  - `CucumberCropModel`（第 1 届高架黄瓜，`kg/m²`，含高 `HD > 5.0 g/m³` 干燥减产惩罚）
  - `CherryTomatoCropModel`（第 2 届樱桃番茄，`kg/m²`，支持真实动态茎密度 `stem_dens`）
  - `LettuceCropModel`（第 3 届水培生菜，`g/颗`，Van Henten 1994 双状态 `x_ns/x_s` + 开放式水培槽水面蒸发 `m_evap_hydro`）
  - `DwarfTomatoCropModel`（第 4 届矮生番茄，`g/pot`，支持动态扩距 `56→42→30→20` 与 Sigmoid 转红果比例）
- **鲁棒控制 / 精简内核（早期基础模块）**：`control/envelope_robust_control.py`、`core/lean_climate_core.py`、`core/fast_lean_kernel.py`

### B. 数据加载、基准测试与网页数据生成（`tools/`）
- `tools/benchmark_four_editions.py`：4 届官方原始数据统一加载器（`load_agc1`、`load_agc2`、`load_agc3`、`load_agc4`）。
- `tools/build_four_editions_web_data.py`：仅用各届 `Reference` 标定微气候/IISI/作物参数，其余 5 队盲测，输出 `docs/site/vendor/agc{1,2,3_exp1,3_exp2}_full_cycle.json`。
- `tools/build_six_teams_full_cycle.py`：第 4 届专属数据与全周期对比生成器（输出 `six_teams_full_cycle.json`）。
- `tools/serve_kassim_3d.py`：本地静态服务器（端口 `18088`）。

### C. Web 前端与 3D 渲染（`docs/site/`）
> ⚠️ **注意**：`docs/site` 被 `.gitignore` 忽略，提交该目录内文件需使用 `git add -f`。
- `docs/site/greenhouse_platform.html`：单温室 3D 主界面。
- `docs/site/js/greenhouse_3d_scene.js`：Three.js 3D 场景（1K HDR IBL `vendor/outdoor_ibl_1k.hdr`、Fresnel 蓝绿玻璃、Warren 桁架、Ø51mm 管道、4 作物形态及个体差异、双向几何约束 `resolveGreenhouseLayout`）。
- `docs/site/js/climate_crop_engine.js`：前端独立 15 分钟步长 JS 仿真引擎（支持 6 地区气象合成、8 种天气、策略与改造参数联动）。
- `docs/site/six_compartments.html`：四届 30 隔间同步动画 + 10 类指标曲线 + 解耦/全闭环双模式对比页（第 3 届已合并为「水培生菜」+ 冬/夏切换）。
- `docs/site/project_summary.html`：面向用户的系统全景总结网页。

### D. 原始数据集位置（本地大文件，未入 Git）
- **AGC #1 (2018 黄瓜)**：`agc_editions_1_2_3\agc1_2018\extracted\`
- **AGC #2 (2019–20 樱桃番茄)**：`agc_editions_1_2_3\agc2_2019\extracted\`
- **AGC #3 (2022 生菜 冬/夏)**：`agc_editions_1_2_3\agc3_2022\{1st Experiment,2nd Experiment}\...`
- **AGC #4 (2024 矮生番茄)**：`autonomous_greenhouse_challenge4_timeseries\timeseries\`

---

## 3. 各届数据集已踩过的“坑”与专属处理（接手必读）

1. **第 1 届 (AGC #1)**：
   - `ResourceCalculations.csv` 中 `Heating_Energy` 实际单位为 **MJ/m²/天**（已 `/ 3.6` 转 kWh/m²）；
   - `vip.csv` 中 `HumDef_Vip` 为 `g/kg`（已 `× 1.2` 转 `g/m³`）；`AiCU` 独有 6 时段列（`_1.._6`）且缺时钟，已取激活时段均值；
   - 官方未公开幕布和补光灯 VIP，第 1 届全闭环中温控/天窗/管温用 `vip.csv`，幕布与灯具沿用实测开关位置。
2. **第 2 届 (AGC #2)**：
   - HPS + Heliospectra LED 混光存在独立调光，已用 `Tot_PAR_Lamps / 197` 还原真实灯具出力（满载 `140 W/m²`）；
   - 部分队伍 `scr_*_vip` 为恒定上限限幅（`80–96%`），动态设定点在 `scr_*_sp` 中（已自动识别切换）；
   - `CropParameters.csv` 含真实动态茎密度 `stem_dens`（`2.6 → 8.0` 株/m²），已接入樱桃番茄模型。
3. **第 3 届 (AGC #3)**：
   - **重大数据坑**：`GreenhouseClimate.xlsx` 中 `AssimLight` 在夜间无光时长期卡死 `100%` 假信号，已改为用 `assim_vip` + 夜间实测 `PARin` 重建真实补光状态；
   - 优先读取官方 `PARin` 而非缺失严重的 `PARin_sigrow`；
   - 夏季实验屋顶涂有**白灰遮阳**（全开窗透光率 `0.38 → 0.255`），`EnScr` 为透明节能幕（12% 遮光），半关 `BlkScr` 需拆开光学遮光与热回传；
   - 必须按 `Final Harvest` 表 `B1` 单元格的每队真实采收日截断序列（各队相差 8–11 天）。
4. **第 4 届 (AGC #4)**：
   - 盆栽 3 苗床（31% 面积），固定 0.5m 光照传感器后期受冠层遮挡，动态扩距 `56→42→30→20` 盆/m²，全设备 100% 独立 VIP。

---

## 4. 开发环境与常用命令

- **Python 环境**：主环境为 `c:\Users\kyle\greenhouse simulation\.venv\Scripts\python.exe`（含 `pytest`、`openpyxl`、`py7zr`；注意系统 `python` 才装有 `numpy`、`PIL`、`fitz`）。
- **跑全套测试**：
  ```powershell
  & "C:\Users\kyle\greenhouse simulation\.venv\Scripts\python.exe" -m pytest -q
  ```
- **重算并生成前 3 届网页 JSON**：
  ```powershell
  & "C:\Users\kyle\greenhouse simulation\.venv\Scripts\python.exe" -u tools\build_four_editions_web_data.py
  ```
- **推送 GitHub Pages（Windows 需走本地代理 `127.0.0.1:7890`）**：
  ```powershell
  git -C "C:\Users\kyle\greenhouse-sim-pages" -c http.proxy=http://127.0.0.1:7890 -c https.proxy=http://127.0.0.1:7890 push origin HEAD
  ```

---

## 5. 当前已知短板与建议下一步方向

1. **短时滚动预测（MPC Horizon）评估**：目前重点测了 40–165 天“零重置”开环误差；若用于智能控制研究，建议补充 **24–48 小时滚动预测误差**（更贴合 MPC 真实使用场景）。
2. **前端智能控制策略对比器**：在单温室平台 `greenhouse_platform.html` 中加入「常规策略 vs MPC 经济最优 vs 鲁棒包络控制」在线对比与净收益核算。
3. **生菜干烧心 / 高温胁迫扣减模块**：当前 Van Henten 模型不含干烧心病害折损（导致第 3 届冬季早收队伍产量偏高）。
4. **湿度精度提升**：受限于公开数据缺高压喷雾脉冲耗水量与逐日实测 LAI，湿度 RMSE 目前在 6–13 pp 区间，后续若有喷雾流量或水肥数据可进一步耦合根区与加湿。
5. **Cloudflare Workers 同步**：重新授权 Cloudflare 后同步最新 `docs/site/` 资产。
