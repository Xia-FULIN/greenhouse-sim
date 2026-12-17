# 现有数据复杂度停止规则与运行入口核对 r4

日期：2026-10-20（Asia/Shanghai）  
状态：r4 在 r3 全量静态盘点基础上，关闭 B7 AGC 候选 pilot 的调用方覆盖口；r1–r3 保留。候选仍 `experimental / hold`。

## 本轮发现与修正

r3 发现 `run_v2_b7_free_run_agc_pilot._make_loop` 虽默认采用 `require_candidate_closure`，但仍允许调用方把参数覆盖为 `report_only`。该入口会使用当前 AGC 发布序列做候选自由运行状态推进，因此可被静默降级为仅报告闭合问题。

已移除 `_make_loop` 的 `closure_policy` 参数，并在函数内固定使用 `require_candidate_closure`。新增测试验证调用接口不再暴露该覆盖参数；原有 pilot 测试继续检查生成配置中的严格策略、闭合域覆盖，以及 checkpoint 恢复后续跑一致性。

## 当前入口边界

- AGC 候选状态推进：多节点/共享通风回放、共享通风集成、B7 自由运行 pilot 均固定或默认使用 `require_candidate_closure`；B7 pilot 不允许调用方降级。
- 合成数值/软件 smoke：B1 数值收敛、P1 集成步长和 B4 命令—通量边界测试显式使用 `report_only`，用途是检验算法/接口，不代表 AGC 物理运行。
- experiments 下直接 `V2Runtime(...)` 调用由 `tests/test_v2_experiment_runtime_policy_declarations.py` 静态检查，必须显式选择策略。
- 通用 `V2Runtime`/`V2RuntimeConfig` API 仍兼容 `report_only`，故仓库外部调用及间接工厂不受 experiments 静态检查约束；不能宣称全局 fail-closed。

## 验证结果

- B7 自由运行 pilot 测试：`12 passed in 60.66s`，包含严格策略、试运行、checkpoint 恢复/续跑及场景边界。
- r3 入口策略、共享通风严格闭合、通风物理通量、闭合审计、B4/B1/P1 合成 smoke 测试：`49 passed in 16.57s`。
- 这些均为代码合同、单间隔或数值/恢复测试，不是独立预测验证、现场有效性或隐藏状态辨识。

## 复杂度结论

本次只修运行入口约束，不增加模型自由度。V1 仍为默认；共享空气流和隐藏结构节点仍是候选/情景。闭合门通过不改变“数据能否约束状态、候选是否稳定改善多输出预测或决策”的停止判断。全局状态保持 `experimental / hold`。

## 依据

- `experiments/run_v2_b7_free_run_agc_pilot.py`
- `tests/test_v2_b7_free_run_agc_pilot.py`
- `tests/test_v2_experiment_runtime_policy_declarations.py`
- `docs/reports/agc_existing_data_complexity_runtime_gate_audit_20261020_r3.md`
- `docs/reports/agc_t7_candidate_state_advance_closure_enforcement_20261020_r2.md`

