# 补充设备响应摘要表的实际消费者与数据流复核（r1）

状态：`consumer_uses_row_count_metadata_only_lineage_unresolved_excluded_from_identification`；模型保持 `experimental / hold`。仅检查当前工作区，不改原始文件、不拟合、不运行温室模拟。

## 两份文件的身份边界

| 文件 | 非空数据行 | 列 | Manifest匹配 |
|---|---:|---|---|
| `timeseries/device_response_outdoor_temperature_change.csv` | 7 | Heating_Activity, Vent_Pos, Energy_Screen, Blackout_Screen, Lighting | True |
| `timeseries/device_response_outdoor_temperature_profile.csv` | 8 | TempBin, Tout, Heating_Activity, Vent_Pos, Energy_Screen, Blackout_Screen, Lighting, x, x_label | True |

哈希匹配只确认发布包中的字节身份，不说明这些值是原始观测。两份表仍没有可恢复的生成脚本、统计定义、分母、条件键、时间戳/事件键、单位或不确定度信息。

## 当前脚本到底使用了什么

`experiments/run_actuator_response_validation.py` 打开 profile CSV 并解析成行对象，但静态数据流检查发现该对象只有 1 次读取，且唯一用途是 `len(device_profile_rows)`，写入结果中的 `rows` 元数据字段。室外温度分箱和设备响应数值没有进入该脚本的拟合、动作响应计算或验证指标。

仓库内其他活动 Python 命中均属于清单说明、字段边界审计、B8 注册或测试；没有发现第二个运行消费者。该结论受“当前工作区”范围限制，不推断工作区之外或历史删除文件的使用情况。

## 对先前表述的修正与决定

先前 r2 报告称该 profile 被 actuator-response 报告‘读取’，字面上正确，但容易让人误解为数值被消费。本次将其精确修正为：**只读取行数元数据，不消费响应统计值**。T1–T3 旧审计脚本中的‘consumed’描述因此过宽，应以本次代码级数据流检查为准；历史结果不覆盖。

这进一步确认两份摘要不应作为模型输入、参数拟合、动作响应辨识或验证证据；它们的上游生成 lineage 仍未解决。此决定不是说设备不存在动态响应，而是当前表无法支持那类结论。

## 可复核证据

- 消费脚本 SHA-256：`f28a653caefc9ffc1ac80886510bdb572b91c500a1b4663685ccd27fe0209487`。
- 实际行对象读取位置：`[{'line': 156, 'directly_used_only_as_len_argument': True}]`。
- 活动 Python 源码命中路径与行号、两份 CSV 的 manifest 哈希状态见同目录 JSON。
