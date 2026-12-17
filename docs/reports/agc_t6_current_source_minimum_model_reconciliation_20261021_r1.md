# T6 当前源码最小模型回放复核 r1

## 范围与结论

使用同一份现有 AGC 数据、同一组 60 个固定窗口、相同候选参数和 5 秒内部步长，对历史 r1 与当前源码 r3 作匹配配置复核；另列当前源码 30 秒 r2 作为步长敏感性诊断。全部是已暴露数据上的条件回放，不是独立预测验证。

当前运行源文件签名全部匹配工作区；24 个 manifest 数据文件哈希匹配。历史版与当前版源码签名差异 5 项（按运行时已加载文件路径计），见机器结果。模型状态保持 `experimental / hold`。

## 当前源码、5 秒步长：120 分钟汇总

| 模型 | 完成窗/60 | 温度 RMSE °C | RH RMSE 百分点 | CO₂ RMSE ppm |
|---|---:|---:|---:|---:|
| M0 | 60/60 | 1.5478 | 6.0179 | 171.4950 |
| M1 | 60/60 | 1.5478 | 26.4847 | 183.8769 |
| M2 | 60/60 | 1.5479 | 6.0200 | 171.4958 |
| M3 | 60/60 | 1.5479 | 26.4876 | 183.8780 |
| M4 | 55/60 | 3.4089 | 17.8500 | 208.7352 |

## 步长敏感性：当前源码 r2 30 秒 vs r3 5 秒

| 模型 | 完成窗/60（30s → 5s） | M4/失败概览 |
|---|---:|---|
| M0 | 60/60 → 60/60 | 无失败窗 |
| M1 | 60/60 → 60/60 | 无失败窗 |
| M2 | 60/60 → 60/60 | 无失败窗 |
| M3 | 60/60 → 60/60 | 无失败窗 |
| M4 | 35/60 → 55/60 | StateBoundaryError |

## 解释边界

- The matched-step contrast between historical r1 and current r3 uses the same manifested data, fixed windows, model configurations and 5 s internal step; changed runtime source hashes are recorded. It updates a historical internal replay comparison, not an independent test or a causal estimate.
- The current 30 s r2 versus current 5 s r3 contrast is a numerical step-sensitivity diagnostic; it is not evidence of source-change effects.
- The 60 windows use measured future weather and realized actuator outputs and initialize from each window's starting observation. This is retrospective conditional propagation, not an operational forecast or command-response validation.
- Candidate parameter values remain fixed analyst/literature scenarios; no parameter was refit on these evaluation windows. A better score does not identify a unique mechanism or hidden state.
- M4 combines multiple mechanisms and therefore cannot isolate the effect of adding thermal nodes. Failed M4 windows remain in coverage and are not silently dropped.
- All teams and dates have prior project exposure; temporal and compartment partitions are internal evaluation only.

所有期限（15/30/60/120 分钟）、三个输出、逐窗失败和来源签名均保存在机器结果中。
