# V2 B2 雾化情景候选实施记录

日期：2026-09-17  
实现状态：`candidate / experimental`  
模型晋级：`hold`

## 完成内容

- 新增 `V2FoggingPulseScenarioStepper`：模拟周期脉冲状态、显式相位及每个子步的开启比例；只接受明确标为 simulation-only 的情景 enable 命令。
- 新增 `FoggingActionEffectFluxGenerator`：把喷量分成进入空气的水汽和排出的未蒸发液水，并将蒸发潜热从空气节点移除；通过 `FluxBundle` 输出，中央求解器拥有状态更新权。
- 新增 `fogging` 与 `evaporative_cooling` 两个外部边界名称，并增加单动作、守恒、非法权限和快照续跑测试。
- 设计和证据边界详见 `docs/design/agc_v2_fogging_scenario_candidate.md`。

## 证据区分

**本地官方证据：** 对 `challenge documents/Greenhouse experiment technical document v20240614_2.pdf` 原文及渲染页核验：PDF 第 6 页（印刷页 5），§1.3 记载加压额定能力 660 g m⁻² h⁻¹、每分钟最多开启 20 秒、脉冲约束下实际平均最大能力 220 g m⁻² h⁻¹。`docs/results/agc_b0_gap_matrix_20260917.json` 还记录团队不直接命令雾化、动作间接受湿度亏缺设定影响，且发布数据表没有实际雾化输出。额定上限不等于团队实际流量或实际输出观测。

**实现假设：** 60秒重复周期与起始相位仅用于构造情景；开启比例由仿真内部 scenario command 产生。喷量率、蒸发分数、其范围及初始相位均非 AGC 实测；测试中的数值明确标为 synthetic。

**未声称：** 本候选没有复原 Priva 湿度控制逻辑、没有从湿度残差反演雾化量，也没有校准雾化供水/蒸发参数。实际输出缺失时模块不能生成“观测执行器状态”。

## 验证

**验证：** 雾化/守恒/多节点定向测试 `34 passed`；全量 pytest `275 passed`；`compileall` 和 `git diff --check` 通过。测试情景喷量率为合成值且受官方额定上限约束；这些结果只证明当前 synthetic case 的接口与账本，不代表设备级或 AGC 数据验证。
