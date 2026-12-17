# B1 V1/V2 状态更新路径隔离回归 r1

日期：2026-10-01  
状态：`experimental`；晋级：`hold`。

## 检查问题

确认 `V2Runtime.step_interval` 是否把每个 V2 子步的 `FluxBundle` 交给 `CentralConservationSolver`，而不是回退到 V1 `GreenhouseSimulator` 或 `update_climate_state`。

## 当前证据

新增回归测试在一次合成五秒运行中，将内部步长设为 2 秒，并把 V1 simulator `step` 与其 V1 物理 updater 替换为立即失败的探针；同时记录中央 solver 调用。运行通过，中央 solver 恰好消费三个子步 bundle，步长为 `(2, 2, 1)` 秒，生成的空气温度与该合成热通量手算结果一致。

定向回归命令：`PYTHONPATH=. uv run pytest tests/test_v2_runtime_and_snapshot.py tests/test_v2_conservation_kernel.py tests/test_b1_v1_default_replay_current_audit.py -q`；结果 **70 passed**。

## 证据边界

这是针对通用 `V2Runtime` 子步编排的路径隔离工程测试，不证明所有 V2 runner 的每种配置均已端到端验证，也不证明方程适当、隐藏参数可辨识或 AGC 预测有效。V1 冻结回放独立审计继续由当前工作树 V1 replay artifact 证明；不得将其解释为 V2 等价。
