# AGC 玻璃温室 B0–B8 执行状态增补 r42

日期：2026-10-02。承接 r41；完成 B4 provenance 漂移分支测试并重新绑定权威 B0/B8 快照。

- B4 shadow replay 结果合同新增运行起止源码/数据 SHA-256、Python 版本和漂移检测；范围覆盖入口、整个 `greenhouse_digital_twin` Python 树、所选团队 CSV、天气 CSV、数据 manifest。范围是保守闭包，不声称为 runtime import trace。
- B4 新增测试同时验证稳定指纹与运行期间哈希变化显式报告；B8 捕获 r138 已把实现、测试、合同报告登记到 B4，并记录当前长跑属于新合同启用前的进程。
- 定向联合测试：**81 passed in 5.49s**，包括 B4 provenance/漂移、控制器模式、V2 闭环、B8 捕获/完成审计/权威门禁及 B7 天气时间质量。全仓测试未运行。测试结果只证明这些工程合同。
- 曾有一次测试因当前 B8 指针仍是修改前的测试文件哈希而失败；刷新 B0/B8 捕获后整组重跑通过。该过程保留在 r88/r137 机器记录中。
- B0 r89：720 个源码文件、数据 manifest 24/24 匹配；B8 r138：绑定 B7 24/24 episode 终态，`ready=false`，`model_status=experimental`、`promotion_status=hold`。
- B7 条件性回顾自由运行的结论未变：短时距多项劣于持久性基线，长时距混合/退化；未来实测天气与历史设定值、未知 available-time 不满足运营预测技能验证条件。
- Reference 单队/五延迟旧版本回放 PID 44204 经本轮再次检查仍存活，CPU 时间继续增长，结果目标文件仍未写入。进程未被中断；它完成后也不会自动具有新增 provenance 字段。
- 完成审计 r36：9/9 批次仍开放；登记缺失 0、非法 JSON 0；正式预测验收未通过，整体完成 `false`。

关键证据：[B4 provenance 合同](agc_b4_shadow_replay_provenance_contract_20261002_r1.md)、[B0 快照 r89](agc_b0_current_snapshot_20261002_r89.md)、[B8 捕获 r138](agc_b8_authoritative_gate_inputs_20261002_r138.md)、[完成审计 r36](agc_b0_b8_completion_evidence_audit_20261002_r36.md)。

总体 B0–B8 目标继续开放。B4 来源追溯有所增强；AGC 控制器行为、完整物理闭环、留出预测和虚拟控制均未因此通过。
