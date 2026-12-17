# AGC B2：双屋顶窗命令—通量链状态

日期：2026-09-17  
子项状态：`ROOF_WINDOW_CHAIN_PARTIAL`  
模型状态：`experimental`；晋级：`hold`

工程回归：全量测试 `310 passed`（2026-09-17）；这只证明软件接口测试通过，不构成设备或环境预测验证。

## 完成本轮实现

- 新增纯输入输出 `RoofWindowActuatorStepper`，迎风/背风屋顶窗分别配置速率上限与显式初始开度。
- 命令消费边界固定为约束后的 `CommandAfterConstraints.applied`；实测/先前实际窗位作为动态起点，速率限制后输出 `RealizedActuatorState`。
- V2Runtime 端到端合成试验已覆盖“命令→独立窗位动态→共享通风质量流→显热/水汽/CO2→中央状态更新”。
- 修正共享通风的通量方向表达：每条交换记录的通量值非负，source/target 随温度、水汽或 CO2 梯度反向，signed-to-indoor 值仅作为诊断。
- 新增显式关闭的 `RoofWindowCommandAllocator`：仅在调用方启用时把代理的聚合 `ventilation_opening_pct` 目标等位置映射到背风与迎风屋顶窗两个命令；保留聚合请求、记录映射/饱和理由、纳入配置指纹。它不会把 AGC 的 `minimum_window_position_lee_side_setpoint` 映射为两个执行器目标，也不会将实际窗位回读解释为命令。
- 新增端到端合成路径：可用 RH 观察触发代理的聚合开窗候选，经等位置假设后进入双窗独立速率限制，再由窗实际位置驱动共享通风热、水汽与 CO2交换。测试中分窗状态由动态决定，窗位回放没有被伪装为模型动作。

## 参数及验证边界

AGC 逐窗有效面积与机电速率仍未知；本步进器不内置默认速率。测试速率与等位置分配都是合成夹具，不能作为 AGC 先验或预测参数。当前只验证接口顺序、分窗独立性、速率上限、方向语义及同一 airflow 被三个物理通量共用；未验证真实电机响应、死区、滞后、回差、联锁/故障、资源消耗及现场命令响应。等位置映射不是 GreenLight 单开口方程所能证明的 AGC 策略，candidate/experimental/hold。

## 后续 B2 缺口

1. 取得并语义审计两组屋顶窗的原始控制命令、实际位置、时间戳与联锁字段；数据不足时仍只做情景范围。
2. 补充侧窗（若其 AGC 设备范围确实包含）、幕布、LED、供热管路、CO2施放、雾化和灌排各自的状态动态与通量映射。
3. 当前 roof-window dynamics payload 已纳入 V2 snapshot 运行指纹；未来新增执行器/物理模块必须实现可序列化的配置载荷，否则不允许生成可恢复检查点。控制器/传感器身份仍待接入统一运行配置。
4. 做动作阶跃、故障和留出时段设备输出比较；不能把设备接口测试称为物理预测验证。

本子项不改变 V1 默认路径、冻结回放、原始数据或模型晋级状态。

设计细节：`docs/design/agc_v2_roof_window_command_allocator_candidate.md`。
