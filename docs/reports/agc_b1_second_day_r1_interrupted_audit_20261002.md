# B1 第二日长跑 r1 中断与 checkpoint 证据审计

日期：2026-10-02  
状态：r1 中断；checkpoint 保留为诊断材料；不可作为当前源码下的完整六队收敛结果。  
模型状态：experimental；晋级状态：hold。

## 中断原因

r1 启动时使用严格的数据适配器。Reference 的一个气候起始观测异常（室内空气温度 -10 °C）导致该区间被适配器排除，但同一时刻的实际执行器回读有效。下一条执行器记录与模拟区间起点相隔 5 分钟，回放按时间连续性检查 fail-closed。

之后为分离气候测量质量与执行器回读，修改了 replay loader 和调用接口。运行中的 Python 进程仍持有启动时载入的旧实现，而 checkpoint 签名函数会在落盘时读取磁盘源码哈希。继续运行将使“进程内实现”和“checkpoint 记录的源码版本”可能不一致。因此在发现此问题后，经同一进程会话中断 r1，保留已写文件；没有清除、覆盖或重命名 checkpoint。

## 保留文件状态

旧目录：docs/results/agc_b1_multinode_second_day_checkpoints_20261002/

本审计读取目录中 10 个 JSON checkpoint，并检查其中 experiments/run_v2_agc_multinode_airflow_replay.py 哈希是否等于当前文件哈希。10/10 均不匹配当前源码。它们仍是运行历史记录，但不能据其当前签名重建或证明本次运行实际载入的代码版本。

| 队伍 | 0.5 s | 1.0 s | 证据说明 |
|---|---|---|---|
| AgriFusion | 288/288 completed | 288/288 completed | 中间轨迹；当前源码哈希不匹配 |
| MuGrow | 288/288 completed | 288/288 completed | 中间轨迹；当前源码哈希不匹配 |
| TomatoNuts | 288/288 completed | 288/288 completed | 中间轨迹；当前源码哈希不匹配 |
| Reference | 126/288 failed_or_partial | 126/288 failed_or_partial | 两步长均在执行器区间连续性检查处失败 |
| Ideas | 288/288 completed | 未生成 | 只完成一个步长 |
| Trigger | 288/288 completed | 未生成 | 只完成一个步长 |

这里的 completed 只表示该 checkpoint 内的区间模拟返回完成；不等同于两步长收敛门通过，也不消除代码签名漂移造成的可复现性问题。r1 没有生成最终六队结果 JSON 或 Markdown 报告。

## 后续处置

- r1 文件原样保留，作为旧严格适配行为与运行中断的诊断证据；不得拼接成完整矩阵或覆盖历史路径。
- 修复后把异常气候起始行保留执行器字段的行为限定为显式 opt-in。无效气候状态不用于初始化或观测评分。
- 当前六队×两步长重跑使用独立的 20261002_r2 结果与 checkpoint 路径；opt-in 布尔值写入 checkpoint 签名。r2 完成前不报告收敛数值。
- 无论数值收敛结果如何，本实验属于实测执行器与天气条件回放，不构成控制器命令响应辨识、隐藏状态辨识或自由运行预测验证。
