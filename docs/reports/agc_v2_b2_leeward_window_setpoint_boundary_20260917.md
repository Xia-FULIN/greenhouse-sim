# AGC V2 B2：背风屋顶窗最小开度设定值边界修正

日期：2026-09-17  
状态：`candidate / experimental / hold`  
V1：旧聚合映射保持不变

## 本地问题

检查官方背风窗最小开度设定值是否被错误扩散成双窗相同命令，并在不改变冻结 V1 的前提下修正 V2 控制链。

## 证据与判断

- 本地语义注册把 `minimum_window_position_lee_side_setpoint` 标为可写 setpoint，把 `minimum_window_position_lee_side_vip` 标为只读 VIP；实测 lee 与 wind 两个屋顶窗位是独立实际输出。
- 当前发布数据没有逐记录的迎风/背风独立写入命令。因此证据支持“背风最小开度是独立设定”，但不支持恢复完整气候计算机的双窗目标分配算法。
- 旧 `targets_from_agc_observation` 把背风最小开度纳入聚合 `minimum_ventilation_opening_pct`，符合历史 V1 兼容行为但丢失通道语义。若聚合值再进入等位置分配器，会把 lee-side 下限扩散至迎风窗。

## 实施

- 新增 V2 专用 `v2_leeward_window_intent_from_agc_observation`：setpoint 只进入 `ControlIntent.setpoints.minimum_leeward_window_position_pct`；对应 VIP 留在 `ControlIntent.vip`，不作为回退目标。`available_time` 未知时维持 `None`，代理拒绝在当前决策中使用该 setpoint。
- V2 `ControlTargets` 增加独立 lee-side 最小位置。若观测门控后的通风回路可运行，代理输出完整双窗命令：lee 为 `max(代理聚合需求, lee 最小设定)`；wind 仍为代理聚合需求。命令字段和原因分别记录。
- 直接双窗命令不被等位置分配器覆盖，之后由独立限速屋顶窗步进器产生两个 `RealizedActuatorState`。
- 新增端到端闭环试验实际调用 V2 专用 AGC 窗口意图适配器，并穿过 `V2ClosedLoopRuntime`、代理、等位置分配器（直接命令对被原样保留）、屋顶窗速率步进器、共享空气流量生成器及中央求解器。试验中 lee/wind 目标分别为 40%/25%；给定 lee 初态 35%、wind 初态 0% 和合成速率上限后，实际位置分别为 40%/20%；同一 realized state 随后驱动共享通风热/水汽/CO₂通量。
- V1 的旧目标适配和默认运行未改变。

## 验证

- 当前闭环、控制器、分配器和执行器定向测试 30 项通过；全量测试包含 V1 旧适配回归。
- 全量测试 388 项通过；编译检查通过；参考知识库校验 `VERIFY OK`；结果 JSON 可解析。
- 合成例：代理聚合需求 50%、lee 最小设定 75%，输出 lee 75%、wind 50%。这仅证明实现符合明示候选规则，不代表现场命令或时序验证。

## 限制

迎风窗目标生成仍是功能代理；真实逐窗命令、命令延迟、开度到有效面积映射、限位/回差和完整联锁尚未通过现场记录辨识。需命令日志或可验证配置才能评估双窗命令响应。保持 `model_status=experimental`、`promotion_status=hold`。
