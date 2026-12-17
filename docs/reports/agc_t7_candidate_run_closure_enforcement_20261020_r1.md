# T7 多节点共享通风候选入口：严格运行闭合门（r1）

日期：2026-10-20  
范围：V2 `run_v2_agc_multinode_airflow_replay._runner` 的候选配置边界；只改候选入口，不改 V1、原始数据、物理方程或既有结果。  
状态：接口门通过；候选模型仍 `experimental / hold`，闭合审计仍可为 `review_required`。

## 发现与修正

**原状事实：** 多节点共享通风回放入口配置为 `require_parameter_evidence`，并以 `CompositeFluxGenerator(tuple(bindings))` 创建组合器，没有登记 `required_flux_domains`。对 Reference 队首个现有观测状态的只读闭合审计，strict candidate blocker 返回 `required_flux_domains_not_declared`。该路径能检查部分参数证据，却不能证明声明的候选网络覆盖了其所声称的必要通量域，与架构卡和总计划要求不符。

**代码修正：**

- 为该候选组合显式登记 74 个必需通量域，覆盖多节点热/相变/幕间交换、共享通风、短波、蒸腾、作物碳交换和管道换热；LED光子/热/资源域只在 LED 候选打开时加入。
- 将该 V2 研究入口的闭合策略切换为 `require_candidate_closure`。此门允许明确登记的 scenario/prior，不把它们升级为 AGC 校准值；对缺失 required domain 或活动结构契约问题则在状态推进前拒绝。
- 在回放结果中记录实际 `closure_policy`，避免后续结果只凭入口代码推断当次使用了哪个门。

## 验证

- Reference 队现有首时刻的静态闭合检查：策略为 `require_candidate_closure`；74/74 required flux domains 覆盖完整；strict blockers 为0。完整审计仍有219条发现并保持 `review_required`，说明这不是参数/几何证据全部消失或模型已验证。
- 聚焦回归：`tests/test_v2_agc_multinode_airflow_replay.py` 与 `tests/test_agc_multinode_reference_initialization.py` 共27项通过。实际短区间回放（含 LED 候选开启和关闭）完成，测试核对运行时使用严格策略且 required-domain coverage 完整；没有运行全天模拟。
- 扩展回归：再合并运行 `tests/test_v2_run_closure_audit.py` 与 `tests/test_action_effect_models.py`，四个测试文件合计59项通过。
- 原始数据与 V1 默认路径未改；既有 T6/T7 JSON 没有重写。

## 解释边界

这是候选**运行配置/通量域声明门**，不是方程完整性、隐藏状态辨识、AGC 参数校准或预测验证。`review_required` 中仍包含未测几何、作物状态及文献/工程先验。较早保存的候选运行结果产生于旧入口策略，不能追溯性地说它们当时通过了本次 strict gate；它们仍可作为原版本的历史条件传播证据，但不能等同于更新入口后的闭合证据。V1 冻结基线保持不变。
