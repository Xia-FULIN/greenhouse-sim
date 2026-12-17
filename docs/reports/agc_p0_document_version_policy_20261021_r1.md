# AGC 官方文档版本优先级与冲突保留裁决

本记录只澄清实现时采用哪一版本作为默认语义来源，不把版本优先级误写成事实冲突已被消解。依据用户项目计划，20240614_2 是主证据，20240628 是比较版本。

## 逐项处理

| 差异 | 实现默认来源 | 比较来源 | 事实状态 |
|---|---|---|---|
| irrigation cumulative minutes wording | `20240614_2` | `20240628` | `preserved_unresolved` |
| drainage unit and denominator | `20240614_2` | `20240628` | `preserved_unresolved` |
| Table 4 control channels | `20240614_2` | `20240628` | `preserved_unresolved` |

选择主来源只决定模型/适配器的暂行文档口径；发布 CSV 的实际单位、区间端点、分母和命令语义仍须由字段元数据及数据证据单独支持。在该支持缺失时维持 unknown/ambiguous，不进行单位换算、不补零、不拟合这些边界。

本版没有改动原始数据、schema、物理方程、默认运行路径或模型晋级状态；候选仍为 `experimental / hold`。来源 SHA-256 见同名 JSON。
