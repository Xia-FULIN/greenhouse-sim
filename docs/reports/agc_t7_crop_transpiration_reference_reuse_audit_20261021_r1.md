# AGC T7 作物蒸腾参考模块复用边界审计（r1）

日期：2026-10-21  
问题：GreenLight 与 Greenhouses Modelica Library 的作物蒸腾/水量模块，能否直接作为 AGC 现有数据下的运行模型或水量真值来源？  
范围：只读检查本地 AGC 数据边界、当前候选实现及两个固定版本上游归档；不运行温室模型、不拟合参数、不改原始数据或默认配置。

## 结论

**没有可直接导入并能由当前 AGC 数据约束的完整作物蒸腾或根区水量模块。**可借鉴的是方程和端口语义，不能把参考实现的输入假设/数值直接当作 AGC 参数或观测。

- Greenhouses `MV_CanopyTranspiration` 是 Modelica 元件，要求冠层温度、LAI、冠层辐射、CO₂及冠层/空气水汽压等输入；其活动方程采用固定边界层阻力 275 s/m，并使用 Stanghellini 阻力结构。它不是可直接接入当前 Python 状态更新器的独立黑盒。
- 固定版 GreenLight 的 Vanthoor 方程登记同样需要叶温、LAI、辐射、CO₂和水汽状态；其记录的 VPD 阻力上限为 5.8，而 Greenhouses 活动实现为 3.8。两套参考的细节并非所有参数/分支完全一致，不能把一个代码默认冒充唯一文献值。
- GreenLight 示例把累计蒸腾乘以 1.1 估算灌溉量，并明确以排液回收为条件。这是示例后处理的水量假设，不是独立测得灌溉量、根区蓄水方程或 AGC 转换系数。
- 本地 V2 候选已采用方程级重写并输出成对水汽/潜热通量，但运行时要求已知根区水库存、冠层温度、LAI 与冠层辐射。现有 AGC 数据没有直接蒸腾/潜热通量、冠温或跨队 LAI 覆盖；灌溉和排液字段语义也未闭合。因此该候选缺少足以验证其质量来源与隐状态的本地约束。

决定：不直接复用外部模块，不增加根区或冠层动态状态进入推荐配置；本地蒸腾候选只保留为显式、可关闭的 `experimental / hold` 情景。V1 默认、现有参数和历史结果不变。

## 来源事实、AGC 证据与解释

| 项目 | 可复核事实 | 对当前接入的含义 |
|---|---|---|
| Greenhouses Modelica | 固定归档 `89ae0e8097eb0751abce2013d304fa5f9c09b885` 的 `MV_CanopyTranspiration.mo` 将冠层端与空气端作为水汽流端口；活动式以 LAI、饱和/实际水汽压差和总阻力生成质量流，并乘汽化潜热得到能量项。活动式固定 `r_bV=275 s/m`，使用日夜平滑状态及 CO₂、辐射、温度、VPD 阻力。 | 可借鉴“一个水汽质量流配对潜热”的端口/守恒结构；输入状态和阻力系数不能由模块本身证明适用于 AGC。Modelica 组件依赖 Modelica 运行环境，不能原样导入 Python 核心。 |
| GreenLight | 固定归档 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 的 Vanthoor Chapter 8 注册了 `mvCanAir`、`vecCanAir`、`rS` 等变量；其 `rfVp` 登记上限为 5.8。示例脚本以 `trans_to_irrig=1.1` 将累计 `mvCanAir` 转为灌溉用水，并注释该比例条件为排液回收。 | 方程注册和文献链可追溯，但灌溉量是示例推算，不是水量观测。不能用这个 1.1 系数补 AGC 缺失的 shot/排液语义或根区库存。 |
| 当前本地候选 | `CanopyTranspirationFluxGenerator.compute` 拒绝缺少 `indoor_air`/`canopy` 温度、根区水库存、LAI、显式 `canopy_radiation_w_m2` 的输入；输出根区耗水到空气水汽的通量及配对潜热通量，由中央守恒器更新。当前源码 SHA-256：`4590b0f0146a058b83b9682f44dea2324cc87c992efd73bdaec6640885ba635c`。 | 这是架构兼容的方程级候选，不是数据已闭合的 AGC 模块；要求的隐藏输入不能用零值或 GreenLight 默认值伪装为测量。 |
| AGC 数据支持 | T7 覆盖审计未发现直接蒸腾/潜热测量；Agrifusion 有 10,190 条同刻微气候 T/RH 与主区 T/RH、PAR、CO₂记录，但其他五队没有同类微气候联合覆盖。根区审计记录供水字段在官方 PDF 与 `channel_info` 间语义冲突，排液序列也不符合简单日累计差分。 | 微气候数据只能作 Agrifusion 局部空气观测检查，不能改名为冠温/蒸腾真值；当前数据不足以校准根区质量输入或跨队蒸腾参数。 |

### 参数和许可证边界

当前候选记录的上游固定版本为 GreenLight `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`、Greenhouses Library `89ae0e8097eb0751abce2013d304fa5f9c09b885`。本次只审阅隔离归档，没有复制上游代码。来源注册表记录 GreenLight 为 Clear BSD，Greenhouses Library 为 Modelica Association 许可；如未来复制任何实现，需按各自许可证保留通知并单独审查。方程级改写和参数值仍标记为文献种子，非 AGC 校准。

本地旧参数交叉表 `v2_canopy_transpiration_binding_reconciliation_20260930.json` 登记的源码哈希与当前实现不同。本次运行现有生成器新建 `v2_canopy_transpiration_binding_reconciliation_20261021_r1.json`，逐条重建 21 个绑定并绑定当前 SHA-256；旧交叉表未覆盖。重建只修复代码—元数据版本对应关系，不改变参数值或其证据等级。相关运行时覆盖测试 12 项通过。

## 来源区分与采用决定

- **来源事实：**两个上游实现都采用有生理/传热依据的冠层蒸腾结构；GreenLight 示例中的灌溉比例是排液回收条件下的示例假设。
- **本地事实：**AGC 缺少直接蒸腾通量、广泛的冠层温度/LAI观测以及已闭合的队别灌溉质量输入；当前本地候选把隐藏输入列为硬前置条件。
- **解释：**外部模块可说明“如何组成方程”，不能说明 AGC 的叶温、根区水库存或灌溉质量是多少；局部微气候观测不能识别这些量。
- **建议：**不直接接入、不增加参数自由度、不用蒸腾乘数反演灌溉。保留一个成对水汽—潜热候选作为已命名情景；不声称该情景通过经验验证。

## 重开门槛（仅使用当前数据）

不再对同一已暴露窗口调参。若重开，只能使用已登记且未参与该候选选参的内部时间块，事先冻结窗口、参数和多输出指标；必须同时保留失败与共同覆盖，并检查 Agrifusion 局部微气候观测而不外推到其他队。若供水语义仍不能确定、目标通量仍无独立观测，或等价参数集合导致输出方向不稳定，则停止增加根区/冠层状态，维持当前简化配置。即便内部检验通过，也只能称为内部证据，不是外部独立验证。

## 复核材料

- 本地蒸腾覆盖停止审计：`docs/reports/agc_t7_crop_transpiration_data_support_stop_audit_20261020_r1.md`
- 根区供水/排液语义审计：`docs/reports/agc_t7_irrigation_rootzone_semantics_audit_20261020_r1.md`
- 根区候选响应停止审计：`docs/reports/agc_t7_rootzone_candidate_response_stop_audit_20261020_r1.md`
- 当前参数绑定交叉表：`docs/knowledge_base/parameter_evidence/v2_canopy_transpiration_binding_reconciliation_20261021_r1.json`
- 机器可读摘要：`docs/results/agc_t7_crop_transpiration_reference_reuse_audit_20261021_r1.json`
- 参考归档验证：`uv run python tools/reference_kb.py verify` → `VERIFY OK`

模型状态维持 `experimental / hold`。本审计没有模拟、参数拟合、原始数据修改或默认配置变更。
