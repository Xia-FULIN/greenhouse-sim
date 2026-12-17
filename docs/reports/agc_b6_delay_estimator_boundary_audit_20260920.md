# B6 延迟观测与状态估计边界审计

## 结论

当前 V2 已实现研究性 EKF/UKF、可用时间门控和基于精确历史锚点的迟到观测重传播候选。实现明确拒绝未知可用时间、尚未到达的观测、区间计量量和缺少历史锚点的重传播请求。

这证明的是信息时序和估计器软件合同，不证明 AGC 延迟分布、隐藏状态可观测性或现场滤波性能已经辨识。

## 已核实边界

- 控制器只接收 `available_time <= controller_read_time` 的观测。
- 未知 `available_time` 不按零延迟处理。
- 延迟重传播同时拒绝 `physical_time`、`sample_time` 或计划的 `controller_read_time` 晚于当前 `controller_read_time` 的记录，避免未来物理状态或未来读取计划泄漏到当前估计。
- 即使观测通过 `observations=` 显式传入闭环入口，也会重新执行同一可用时间门控；未知或未来观测只进入拒绝计数，不进入 surrogate 或 EKF/UKF。
- EKF/UKF 对未来、区间观测和超出历史的迟到观测 fail-closed。
- 迟到点观测可在精确历史状态锚点处更新，并按历史分段重传播到当前时刻。
- 隐藏玻璃、顶部空气、幕面、冠层、地面和根区状态保持 proxy/unobserved，不被直接提升为 AGC 观测或已辨识状态。
- 闭环快照保留估计器协方差、已消费观测身份和修正账本。

## 可复现证据

```text
python -m pytest tests/test_v2_air_ekf.py tests/test_v2_air_ukf.py tests/test_delayed_observation_repropagation.py tests/test_b6_delayed_observation_repropagation_candidate.py tests/test_b6_hidden_state_observability.py tests/test_v2_closed_loop_runtime.py -q
```

结果：`27 passed`。

## 仍开放的证据

1. AGC 没有逐记录可用时间，无法从当前数据估计真实延迟分布。
2. 隐藏节点缺少足够直接观测，不能报告数值可观测秩或稳定后验。
3. 尚无独立 AGC 留出集证明滤波前后性能，也不能把滤波结果称为自由运行预测性能。

## 状态判定

`estimator_contract = passed`

`AGC_delay_and_hidden_state_validation = open`

`model_status = experimental`

`promotion_status = hold`
