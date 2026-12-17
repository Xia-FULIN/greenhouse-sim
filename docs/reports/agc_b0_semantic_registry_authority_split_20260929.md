# AGC B0 发布字段语义类别与控制权限分层

状态：`published_category_classification_complete_authority_and_runtime_adoption_open`；模型保持 `experimental / hold`。

## 本次分类依据

对 83 个字段建立版本化类别视图：官方 `channel_info.type=measurement` 用于确认宽泛的 measurement 类；精确属于官方 setpoints/VIP 工作簿的字段分别归为 setpoint/VIP；其余沿用已存在的本地 canonical kind 或保留 unknown。原始发布字段、旧注册表和 `schema_map.json` 均未修改。

| 类别 | 字段数 |
|---|---:|
| `disturbance` | 5 |
| `measurement` | 39 |
| `metered_cumulative` | 1 |
| `physical_output` | 4 |
| `setpoint` | 10 |
| `unknown` | 14 |
| `vip` | 10 |

按上述证据可赋予类别或已有本地类别的字段 69/83；仍为 `unknown` 的字段 14。其中 32 个未映射字段只确认到宽泛 measurement 类；若其候选角色是执行器回读，仍需逐通道证据确认。

## 仍明确开放的语义

- 17 个字段缺官方描述；不以名称推测补写官方定义。
- 1 个字段存在跨团队元数据冲突，冲突值逐团队保留。
- 83 个字段的逐通道写入权限仍未确认；工作簿归类不等于团队可写权限。
- 83 个字段缺记录级可用时间；不得把行时间等同于控制器读取时间。
- 83 个字段面积基准仍未知；计量字段的累计/区间边界也不由此分类确定。
- measurement 类不代表已区分环境传感器、设备状态传感器或计量通道；候选角色单列，不进入运行映射。

## 验收边界

该版本只关闭“有直接发布证据却在总语义注册表中仍写为 unknown 的宽类别”这一记录缺口。它没有确认控制器行为、观测可用性、面积分母或计量时间粒度，不修改原始数据、运行 schema、V1/V2 默认配置或模型状态。后续需针对具体通道继续核对官方描述、两版技术文档与数据区间语义；证据不足处继续保持 unknown。

机器注册表：`docs/results/agc_b0_published_semantic_registry_20260929_v2.json`。
