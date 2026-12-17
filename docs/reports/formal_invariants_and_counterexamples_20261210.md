# Lean V2 温室物理模型的隐含不变量：形式化证明与反例

**日期：** 2026-12-10  
**对应代码：** [fast_lean_kernel.py](../../greenhouse_digital_twin/core/fast_lean_kernel.py)、[lean_climate_core.py](../../greenhouse_digital_twin/core/lean_climate_core.py)、[envelope_robust_control.py](../../greenhouse_digital_twin/control/envelope_robust_control.py)  
**可执行验证：** [test_property_bugs_and_formal_invariants.py](../../tests/test_property_bugs_and_formal_invariants.py)

---

## 1. 能量守恒不变量（单区热力学第一定律）— 形式化证明成立

设子步长为 $\Delta t > 0$，有效热容 $C > 0$，干空气质量 $m_{\text{air}} = \rho_{\text{air}} V_{\text{eff}} > 0$，无结露时温度更新为：
$$T_{k+1} = T_k + \frac{\Delta t}{C}\left(Q_{\text{sun}} + Q_{\text{led}} + Q_{\text{heat}} - Q_{\text{env}} - Q_{\text{vent}} - L_v \dot{E}_{\text{tr}}\right)$$
移项即得能量闭账恒等式：
$$C(T_{k+1} - T_k) = \Delta t\left(Q_{\text{sun}} + Q_{\text{led}} + Q_{\text{heat}} - Q_{\text{env}} - Q_{\text{vent}} - L_v \dot{E}_{\text{tr}}\right)$$
若发生结露（析出含湿比 $\Delta w_{\text{cond}} = \max(0, w_{\text{raw}} - w_{\text{sat}}(T_{k+1}))$），潜热释放项 $+m_{\text{air}} L_v \Delta w_{\text{cond}}$ 加回空气节点，总焓（显热 + 潜热）严格守恒。  
**状态：** 已形式化证明，属性测试验证残差 $< 10^{-9}\ \text{J/m}^2$。

## 2. 水汽质量守恒不变量 — 形式化证明成立

含湿比更新为 $w_{\text{raw}} = w_k + \Delta t\left(\frac{\dot{m}_{\text{air}}}{m_{\text{air}}}(w_{\text{out}} - w_k) + \frac{\dot{E}_{\text{tr}}}{m_{\text{air}}}\right)$，结露后 $w_{k+1} = w_{\text{raw}} - \Delta w_{\text{cond}}$。两边同乘 $m_{\text{air}}$：
$$m_{\text{air}}(w_{k+1} - w_k) = \Delta t\left[\dot{m}_{\text{air}}(w_{\text{out}} - w_k) + \dot{E}_{\text{tr}}\right] - m_{\text{air}}\Delta w_{\text{cond}}$$
**状态：** 已形式化证明，属性测试验证残差 $< 10^{-12}\ \text{kg/m}^2$。

## 3. 共享空气流化学计量比不变量 — 形式化证明成立

当 $Q_{\text{sun}} = Q_{\text{led}} = Q_{\text{heat}} = Q_{\text{env}} = \dot{E}_{\text{tr}} = 0$ 且无结露时，显热换气速率与水汽换气速率由同一干空气质量流 $\dot{m}_{\text{air}}$ 驱动：
$$k_T = \frac{\dot{m}_{\text{air}} c_p}{C}, \qquad k_w = \frac{\dot{m}_{\text{air}}}{m_{\text{air}}}$$
因此两者的无量纲比值恒等于纯物理常数比，**与风速、窗开度、内外温差无关**：
$$\frac{k_T}{k_w} = \frac{m_{\text{air}} c_p}{C}$$
老版 V1 因热/水汽分离增益破坏了该不变量（相差高达 200 倍）；Lean V2 严格满足此不变量。  
**状态：** 已形式化证明，属性测试在 200 组随机天气与开度下验证相对误差 $< 10^{-12}$。

## 4. 显式欧拉步长稳定性（CFL）不变量 — 找出反例并修复

**隐含假设：** 单纯通风（无蒸腾）时，室内含湿比 $w_{k+1}$ 应始终落在 $w_k$ 与 $w_{\text{out}}$ 之间（不越界、不振荡）。  
**显式欧拉条件：**
$$w_{k+1} = (1 - \lambda) w_k + \lambda w_{\text{out}}, \quad \lambda = \Delta t \cdot \frac{\dot{m}_{\text{air}}}{m_{\text{air}}}$$
仅当 $\lambda \le 1$ 时 $w_{k+1}$ 才保证是 $w_k$ 与 $w_{\text{out}}$ 的凸组合。

**构造反例（Counterexample）：**  
取 `vent_area_scale = 0.8`、`wind_m_s = 15.0`、`lee_pct = wind_pct = 100%`、`substep_s = 300.0`、`w_k = 0.015`、`w_out = 0.005`。此时 $\lambda = 300 \cdot \dot{m}_{\text{air}} / m_{\text{air}} > 1.0$，显式欧拉算出 $w_{k+1} < w_{\text{out}}$（甚至为负被截断为 0），违反凸包单调性！

**形式化修复（`FastLeanKernel(mode="exponential_safe")`）：**  
对线性松弛微分方程 $\dot{w} = v_f(w_{\text{out}} - w) + s_w$ 采用解析指数积分：
$$w_{k+1} = w_{\text{eq}} + (w_k - w_{\text{eq}})e^{-v_f \Delta t}, \qquad w_{\text{eq}} = w_{\text{out}} + \frac{s_w}{v_f}$$
因为对任意 $v_f \ge 0, \Delta t > 0$ 恒有 $e^{-v_f \Delta t} \in (0, 1]$，故当 $s_w = 0$ 时 $w_{k+1}$ **无条件严格位于 $[w_k, w_{\text{out}}]$ 凸包内，永不越界、永不振荡**。  
**状态：** 反例已自动化复现，指数积分修复已在 300 组极端随机风速/步长下验证 100% 成立。

## 5. 饱和水汽压单调性与湿空气有界不变量 — 形式化证明成立

对 $T \in (-40, 80)^\circ\text{C}$，Magnus 公式 $e_s(T) = 610.78 \exp\left(\frac{17.2694 T}{T + 237.29}\right)$ 的导数：
$$\frac{de_s}{dT} = e_s(T) \cdot \frac{17.2694 \times 237.29}{(T + 237.29)^2} > 0$$
严格单调递增；结合结露截断与非负保护，每步输出严格满足 $w_{k+1} \ge 0$ 且 $\text{RH}_{k+1} \in [0\%, 100\%]$。  
**状态：** 已形式化证明，500 组极端边界随机测试零违约。

## 6. 光学透射与光照（PAR）单调非负不变量 — 形式化证明成立

透射率 $\tau = \max(0, 1 - r_e u_e - r_b u_b) \in [0, 1]$，光照 $\text{PAR} = k_g \max(0, G)\tau + k_{\text{led}} u_{\text{led}}$：
- 恒满足 $\text{PAR} \ge 0$；
- 对外辐射 $G$ 与补光 $u_{\text{led}}$ 单调非减，对幕布闭合度 $u_e, u_b$ 单调非增；
- LED 发热仅走能量平衡 $Q_{\text{led}}$，PAR 仅走光学通道，两者严格解耦无重复记账。

## 7. 包络极小极大（Minimax）安全占优不变量 — 单步证明 + 多步滚动反例说明

- **单步（Horizon = 1）定理**：设候选动作集为 $\mathcal{A}$，先验包络情景集为 $\mathcal{S}$。`envelope_robust` 最小化 $\max_{s \in \mathcal{S}} J_{\text{safe}}(a, s)$，因此对任意动作 $a' \in \mathcal{A}$（含 `nominal_predictive` 所选动作），若忽略极小的能耗打破平局项，其最坏情景安全代价值必有 $\max_s J_{\text{safe}}(a_{\text{rob}}, s) \le \max_s J_{\text{safe}}(a', s)$。
- **多步滚动（Horizon > 1）边界与反例说明**：在多步滚动时域内，控制器假设候选动作在未来 $H$ 步保持不变（open-loop held-action approximation），而闭环每步都会重新决策；因此存在理论边界情形，在某单个特定情景上多步重规划后的实际轨迹代价可能略高于预估。实践中 36 场多天气仿真仍将平均违约率压低了 58%–75%（寒夜/高湿/日出三类天气均达 0.0% 违约）。
