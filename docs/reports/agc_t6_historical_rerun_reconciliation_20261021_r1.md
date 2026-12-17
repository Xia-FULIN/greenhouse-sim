# T6 历史结果与当前源码重跑逐窗口核对

状态：`current_source_exactly_reproduces_saved_window_metrics_historical_runtime_still_unproven`；模型 `experimental / hold`。

历史 T6 r7 的运行时源码身份未记录；当前源码在相同7个输入哈希、相同60个预先固定窗口和5 s步长下重新运行。核对 300 个模型×窗口状态，及 3540 个完成窗误差统计单元。

状态/覆盖差异：0；RMSE/MAE/bias/max-absolute/n 差异：0；逐字段精确复现：`True`。

这意味着当前源码产生了与已保存历史结果完全相同的统计摘要，但不能倒推历史运行一定使用相同源码；该核对也不验证物理模型或隐藏状态。

## 限制

- 当前源码重跑精确复现了历史统计摘要，但不能追溯证明历史运行使用了相同源码。
- 这只确认相同固定窗口与输入上的汇总数值一致，不证明方程正确或隐藏状态真实。
- 所有窗口均有既往开发暴露；未来天气与实测执行器是条件输入，不是独立验证、运行期预测或动作因果辨识。
- RMSE/MAE/偏差/最大绝对误差等统计量不恢复逐时残差，不能支撑正式剖面似然。
- M4仍是非嵌套的集成模型，五个状态边界失败均保留。

历史结果：`agc_minimum_model_frozen_windows_t6_20261020_r7.json`；当前源码结果：`agc_minimum_model_frozen_windows_t6_20261021_r1.json`。机器结果：`agc_t6_historical_rerun_reconciliation_20261021_r1.json`。
