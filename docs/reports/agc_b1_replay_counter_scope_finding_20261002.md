# B1 replay 计数器作用域审计发现

日期：2026-10-02  
状态：发现已确认；运行接口修复待 r2 长跑完整结束后处理。  
模型状态：experimental；晋级状态：hold。

## 证据

r2 第二日实验目录当前首批三个 0.5 s checkpoint 均通过签名检查：TomatoNuts、MuGrow、AgriFusion 均完成 288/288 区间，UTC 时间从 2024-09-03 22:05 到 2024-09-04 22:05，opt-in 标志为 true，checkpoint 中 replay 源文件哈希与当前文件一致。

三份 checkpoint 的 invalid_start_state_actuator_only_row_count 均为 13。但 tests/test_b1_second_day_full_day_scenario.py 从同一 opt-in 数据适配器直接统计所选 288 区间，确认上述三队窗口各有 0 个 invalid start state；Reference 窗口有 1 个，其他队伍为 0。

源码追踪确认，run_team 当前把全数据集的 dataset.exclusion_counts[invalid_start_climate_observation_replayed_actuator_only] 填入这个看似运行窗口计数的字段。它是**全数据集排除计数**，不是本次选中区间的计数。全局 exclusion_counts 可作为数据集诊断保留，但单独命名的窗口计数不得继续复用该值。

## 影响与边界

- 当前物理轨迹、288 个区间的完成状态、时间边界和积分步长比较不受此计数器语义影响。
- 该字段若用于解释某次窗口的异常状态数量，会高估并误导；本报告和六队场景测试明确保留正确窗口计数。
- 这不是数据异常或模型结果失败，而是审计输出字段作用域错误。

## 处置

不在 r2 仍运行期间修改其源码输入，以免后续 checkpoint 记录的源码哈希与进程实际载入代码发生漂移。r2 结束后应把结果拆成明确的全数据集计数与所选回放窗口计数，增加 Reference=1、其他五队=0 的窗口级回归断言，并对既有 r2 checkpoint 做独立后处理审计；不改写已生成 checkpoint。
