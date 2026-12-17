# AGC 玻璃温室 B0–B8 执行状态增补 r52

日期：2026-10-02。承接 r51；本轮重新读取完整目标规格，并对 R2 新增 checkpoint 执行只读完整性审计。

## R2 第二日六队步长矩阵

- 矩阵从 6/12 推进到 9/12。当前完成组合为 TomatoNuts、MuGrow、AgriFusion 的 0.5 s 和 1.0 s，以及 Reference、Ideas、Trigger 的 0.5 s；后三队的 1.0 s 结果仍待计算。
- 对已落盘的 9 个 checkpoint，审计结果为 `all_present_checkpoint_checks_pass=true`、`malformed_checkpoints=[]`。每项均为 completed、288/288 个五分钟区间、24 小时 UTC 边界、288 行轨迹，记录源码哈希匹配。
- 六队窗口异常起始状态计数：Reference=1，其余队伍=0。Reference 0.5 s 轨迹含 288 行，但有效温度观测计分数为 287；异常气候行只保留实际执行器回放，不初始化/评分为有效温度观测。该处理签名中显式记录了 opt-in。
- 计数器字段仍有已知语义问题：`invalid_start_state_actuator_only_row_count` 记录的是全数据集数（各队 13、Reference 14），不是窗口数。完整性审计把它单列为 dataset scope；必须等 R2 完成后再改代码及重放相关回归测试。
- R2 runner/worker 仍活动；六队矩阵未齐，不生成最终六队步长结论。

## 证据边界和后续

- 前三队的 0.5/1.0 s 数值差异见 r49；这次新增的三队只有 0.5 s 单边结果，不能提前比较或推断六队收敛。
- 边审计刷新仍受 r51 记录的 source-manifest 不匹配限制；R2 完成后需重新生成当前版本的边图，再运行 expected-edge 与集成指纹审计。
- 本批属于实测执行器/天气条件回放下的多节点积分步长敏感性，不是自由运行预测、AGC 参数辨识或模型效度证明。模型仍为 `experimental`，晋级仍为 `hold`；B0–B8 继续开放。
