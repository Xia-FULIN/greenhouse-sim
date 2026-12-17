# B0 参数追溯增量：管道显热候选

V2 的可选实测管温显热组件现在将其 4 个活动配置值分别绑定到管道参数注册条目：单位、面积/方程基准、值来源、固定上游版本、校准/可辨识状态及范围未知状态均随运行配置导出。最新机器审计见 [agc_b0_candidate_config_traceability_20260918_r7.json](../results/agc_b0_candidate_config_traceability_20260918_r7.json)；r5 与 r6 均保留。

本次绑定值是当前候选运行情景，不是 AGC 管道几何或效率的测量/校准。特别是长度和直径在 AGC 发布资料中尚未明确；注册表行提供参数定义和缺口，而非运行数值来源。对流换热系数按固定 GreenLight / Greenhouses Library 方程形式引用，但候选数值仍未由 AGC 数据识别。每项先验范围明确为不可用，未把单点运行值伪装成区间。

候选的 `measured_pipe_temperature_exclusive` 边界语义、实际方程、V1 默认路径和晋级状态均未改变。`experimental / hold` 保持不变；来源绑定测试通过不等于热量预测验证。
