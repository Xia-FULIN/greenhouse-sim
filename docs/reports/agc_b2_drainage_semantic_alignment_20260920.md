# B2 排液量语义对齐修正

`channel_info.json` 将 `compartment/water_drain/water_volume` 描述为 measured volume，`schema_map.json` 也将其标记为 `measurement`。六团队数据中该序列存在下降，因此当前证据不足以把它当作单调累计计数器。

本次修正将本地语义注册从 `metered_cumulative` 改为 `measurement`，但没有把观测直接转成排液通量。累计差分适配器仍作为显式、回溯性的候选工具保留；只有在调用方明确提供累计计量语义时才可使用。

仍待确认：样本区间边界、是否存在重置、排液量对应的面积分母，以及官方文档版本是否定义了不同时间层。模型状态保持 `experimental`，晋级状态保持 `hold`。
