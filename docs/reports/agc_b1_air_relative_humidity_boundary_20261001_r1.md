# B1 V2 空气相对湿度状态边界审计

生成时间（UTC）：`2026-10-01T13:39:13.265477+00:00`；状态：`passed_no_clipping_fail_closed_candidate_boundary`。

## 结果

- 初态 105.1% RH：求解器拒绝，诊断 RH=105.100000%，上限=105.0%；库存未裁剪。
- 105.0% RH 边界：通过预检；比较使用 1e-12 的数值舍入容差，不改变状态库存。
- 99% RH 经 1 秒加水通量推至候选 106% RH：求解器拒绝；诊断 RH=106.000000%，原库存保留且没有返回部分更新状态。
- 同一湿度比的气压情景：90 kPa `{'accepted': True, 'diagnosed_relative_humidity_pct': None}`；101.325 kPa `{'accepted': False, 'diagnosed_relative_humidity_pct': 110.00000000000003}`。气压因此进入拓扑与配置指纹。

这是一项软件/物理边界工程验证，所用空气状态和通量均为合成探针，不是 AGC 观测、参数校准或预测验证。RH 超限时采用 fail-closed，而非静默冷凝或裁减水库存。未配置气压时显式使用标准大气压假设；AGC 气压若可用，应在运行拓扑中传入。

## 复现与来源

- 复现：`uv run python experiments/audit_b1_air_relative_humidity_boundary.py --json-output docs/results/agc_b1_air_relative_humidity_boundary_20261001_r1.json --report-output docs/reports/agc_b1_air_relative_humidity_boundary_20261001_r1.md`
- 定向测试：`tests/test_v2_conservation_kernel.py`、`tests/test_v2_config_and_v1_adapter.py`。
- 机器记录：[审计 JSON](../results/agc_b1_air_relative_humidity_boundary_20261001_r1.json)。

模型仍为 `experimental`，晋级状态仍为 `hold`。
