# B0 参数追溯增量：Vanthoor Chapter 9 作物候选

## 本轮结果

V2 `VanthoorChapter9CropFluxGenerator` 的 31 个参数现已逐项绑定到活动参数注册表行，记录稳定参数 ID、运行字段和值、单位、面积基准、固定 GreenLight 版本、来源说明和 AGC 校准状态。最新机器审计为 [agc_b0_candidate_config_traceability_20260918_r5.json](../results/agc_b0_candidate_config_traceability_20260918_r5.json)；前一版 r4 保留。

本次全候选配置审计中的显式绑定总量由 96 增至 **127**（作物 31、蒸腾 21、短波 21、共享通风 10、多节点热湿 44）。这是 220 个数值配置叶中的显式来源绑定数；并非所有其他叶都属于应绑定的模型参数，情景、求解器派生容量、范围端点和结构元数据仍须分类处理。机器报告的 `unmatched=74` 指无参数名/族匹配的叶，不等于未显式绑定数量。

## 证据与限制

- 本地活动定义及来源行位于 `greenhouse_digital_twin/climate/vanthoor_crop.py` 的 `VanthoorCropParameters.configuration_payload()`；31 项单位、参考出处和面积基准来自该组件已有映射，来源固定为 GreenLight `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`，并保留 Vanthoor (2011) 第 9 章及 Katzin (2021) 相应出处标注。
- 这些是模型参考/候选运行值，不是 AGC 实测、拟合或验证的值。参数注册表没有给出经验证区间，因此没有把单点值改写成统计范围；拟合和敏感性扫描状态仍未完成。
- 作物状态、LAI、碳库和生长过程缺少足够直接观测来独立识别。该追溯闭合不证明生长方程适用于 AGC 比赛品种或当前生产条件。
- 候选仍为 `experimental`，`promotion_status=hold`；方程、运行默认和 V1 路径均未改变。

## 后续缺口

本审计仍有数值叶未获得逐项来源绑定；其中混有情景输入、热网络候选参数、参数范围端点和派生控制体容量。需要先按“模型参数 / 运行情景 / 由状态或几何推导的量”分类，再分别补充来源，不应为追求覆盖率把所有数字都伪装成参数。
