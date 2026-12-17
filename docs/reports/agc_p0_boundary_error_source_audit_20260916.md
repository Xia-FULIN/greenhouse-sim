# AGC 玻璃温室 P0 控制边界、数据语义与误差来源审计

状态：P0_PARTIAL_USER_CONFIRMATION_REQUIRED。模型保持 experimental / hold。

## 证据边界

20240614_2 作为优先官方文档，20240628 作为比较版本；版本冲突不自动消解。原始数据只读。

## 控制链

team_algorithm → setpoint_write → LetsGrow → greenhouse_climate_computer → hidden_internal_control_logic → realized_actuator_output → greenhouse_physical_process → sensor_measurement → delayed_writeback → team_read

团队写入值进入 ControlIntent.setpoints；VIP 是气候计算机回读；实际窗位、管温、灯位和幕位进入 RealizedActuatorState；计量字段不作为命令。
已对主文档第15–17页进行视觉核查，确认 Table 3、Table 4 和 Figure 14 作为审计证据；两版文档差异仍保持待确认。

## 数据审计摘要

| 数据集 | 行数 | 中位间隔(s) | 重复时间戳 | 非单调时间戳 | 核心字段覆盖率 |
|---|---:|---:|---:|---:|---:|
| agrifusion | 22621 | 300.0 | 0 | 0 | 0.99943 |
| ideas | 20317 | 300.0 | 0 | 0 | 0.99936 |
| mugrow | 20029 | 300.0 | 0 | 0 | 0.99935 |
| reference | 21181 | 300.0 | 0 | 0 | 0.99939 |
| tomatonuts | 22909 | 300.0 | 0 | 0 | 0.99943 |
| trigger | 22909 | 300.0 | 0 | 0 | 0.99943 |

详细逐字段结果见 agc_p0_confirmation_matrix.json。

## 已确认、部分确认与未知

- clear team_writes_setpoints：control intent boundary
- clear VIP_is_read_only：must not become a team command
- partial VIP_equals_setpoint：must be checked per channel
- clear two_window_outputs：retain lee and wind separately
- unknown climate_computer_internal_logic：use explicit surrogate
- unknown record_level_available_time：use delay scenarios, not causal lag claims
- unknown effective_vent_area：natural-ventilation candidate cannot be calibrated
- unknown fogging_actual_output：humidity residual may be structurally unobservable

## 后续接入边界

V2 统一编排层允许重构内部实现，但保留 V1 可运行对照。候选物理模型只能读取实现后的执行器状态并输出 FluxBundle，不得直接修改物理状态。

在逐记录可用时间、有效通风面积、管道几何、雾化输出和内部温室状态获得前，不引入 EKF/UKF，也不将 GreenLight 默认参数当作 AGC 参数。
