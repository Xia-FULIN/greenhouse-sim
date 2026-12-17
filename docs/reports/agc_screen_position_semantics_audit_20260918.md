# AGC 顶部幕 position 语义审计

状态：`partial_official_zero_endpoint_plus_cross_team_operational_triangulation`。本地热幕模型仍是 `candidate/experimental`，`promotion_status=hold`。

## 结论

目前不应把幕位方向写成完全未知，也不应声称两个端点都已由官方文件明确定义。发布的 `channel_info.json` 对 energy 与 blackout 两种幕的 `screen_position` 均注明：`0 means not used`。官方技术文档规定夜间开灯时遮光幕必须 deployed/closed；Table 4 将 Energy screen 与 Blackout screen 的 VIP/setpoint 列为 0-100%，但没有明说 100% 对应全闭位置。六队伍夜间实测关系强烈支持高 blackout 数值代表部署/使用，不构成端点几何的直接测量。

按官方文档中的 Bleiswijk 日出/日落示例将时间转换为当地昼夜后，六队共有 37,496 条夜间灯位非零记录；其中 blackout position ≥90% 约占 98.05%。分类与每队数据哈希、原始计数保存在配套 JSON。

## 六队交叉检查

| 团队 | 夜间灯开 n | blackout 中位数 | blackout ≥90% | 日间灯开时 blackout 中位数 |
|---|---:|---:|---:|---:|
| tomatonuts | 4,324 | 99.9% | 95.1% | 0.2% |
| mugrow | 6,144 | 99.9% | 99.7% | 0.2% |
| agrifusion | 5,576 | 99.9% | 99.4% | 0.2% |
| reference | 7,562 | 99.9% | 98.7% | 0.2% |
| ideas | 6,895 | 99.9% | 99.8% | 0.2% |
| trigger | 6,995 | 99.9% | 94.9% | 0.2% |

## 可采纳语义与模型影响

- **官方事实：** 位置单位为 percent；channel_info 对两幕的 position 都写明 `0 means not used`。两版官方技术文档均说明夜间照明时遮光幕须闭合/部署，并在控制表列出 0-100% 屏幕通道。
- **数据支持的解释：** 按官方日照时间示例分类后，约 95%-100% 的各队夜间开灯记录处于 blackout ≥90%；这与“较大值=更多部署/使用”相符。低比例异常和未部署记录仍存在，不能由此断言无延迟/违规。
- **仍未确定：** 官方元数据没有定义 100% 必然是物理全闭/全展开端点，也没有说明数字对有效幕面积、漏缝、光学衰减或传热阻力呈线性。对 energy screen 的高端 deployment 方向主要由 0=not used 和通道结构支持，缺少与 blackout 同等强度的单一强制规则交叉验证。
- **本地模型决策：** 维持当前候选方向（position/100 作为 deployed/closed fraction）作为可运行假设是合理的，但需在配置和参数审计中标为 `official_zero_endpoint_plus_observational_direction_inference`；不能把该比例直接称为已知有效覆盖面积。无证据时不反转符号，也不提升模型状态。

## 复跑与来源

运行：`python experiments/audit_screen_position_semantics.py`。脚本读取六队原始 CSV、channel_info.json，并调用文档日照时间复写函数；不修改原始数据。

官方主文档：Greenhouse experiment technical document v20240614_2，§1.5.1/1.5.4（印刷 pp.5-6）、Table 4（印刷 pp.15-16）；20240628 版本在所审相关内容上方向一致。发布元数据：`autonomous_greenhouse_challenge4_timeseries/channel_info.json`。
