# AGC 玻璃温室 B0–B8 执行状态增补 r41

日期：2026-10-02。承接 r39；推进 B4 shadow replay 来源可追溯性合同，并由 B8 权威捕获和定向回归登记。

- **B4 实现进展：** replay 输出新增运行前/运行后的来源指纹：入口脚本、`greenhouse_digital_twin` 全部 Python 源文件、所选团队 CSV、天气 CSV、数据 manifest 和 Python 版本。运行期哈希变化会显式列出。此为保守源码范围，不冒称运行时精确导入追踪。
- **验证：** 包含新增来源合同、B4 模式/闭环和 B8/B7 审计的定向联合测试 **80 passed in 5.23s**；全仓测试未运行。测试用替身决策函数验证 provenance 字段，不是控制行为或预测验证。
- **当前长回放边界：** Reference 单队/五延迟进程 PID 44204 仍在运行，输出尚未写入；它于新 provenance 合同之前启动，完成后也不能被追溯性标为带新哈希字段的运行。未中断、未覆盖其目标文件。
- **B0/B8：** B0 r87 延续一致的 720 个源码文件清单，发布数据 manifest 24/24 匹配。B8 权威捕获 r136 已登记 B4 provenance 代码、测试和合同，绑定 B7 的 24/24 终态；门禁仍 `ready=false`，`model_status=experimental`、`promotion_status=hold`。
- **B7 总体判断未变：** 24 个团队—起点端点的条件性回顾结果，短时距多项显著劣于持久性基线，较长时距混合/退化；未来实测天气与历史设定值、未知 available-time 不支持运营预测或因果响应结论。
- **完成审计 r35：** 9/9 批次开放；缺失证据 0、非法 JSON 0；预测验收 `not_passed`；整体完成 `false`。

关键证据：

- B4 provenance：[合同报告](agc_b4_shadow_replay_provenance_contract_20261002_r1.md)、[replay 实现](../../experiments/run_v2_agc_shadow_controller_replay.py)、[回归测试](../../tests/test_v2_agc_shadow_controller_replay.py)。
- B0：[快照报告 r87](agc_b0_current_snapshot_20261002_r87.md)；B8：[权威捕获 r136](agc_b8_authoritative_gate_inputs_20261002_r136.md)。
- 预测筛查：[B7 多起点结果 r48](agc_v2_b7_multi_origin_progress_20261002_r48.md)；完成状态：[审计 r35](agc_b0_b8_completion_evidence_audit_20261002_r35.md)。

总体 B0–B8 目标继续开放。当前进展补强的是 B4 运行可追溯性合同，不改变任何控制规则、物理方程或模型晋级状态。
