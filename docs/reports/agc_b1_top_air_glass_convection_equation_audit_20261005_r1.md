# B1 顶层空气—玻璃显热边方程审计

日期：2026-10-05  
结论状态：`candidate / experimental / hold`  
范围：只审计幕上空气—玻璃显热对流边的方程形式、面积基准、屏幕门控和来源参数；不改物理方程、不校准参数、不晋级模型。

## 摘要结论

本地多节点候选使用固定线性关系 `q = U_floor * screen_closure * (T_top - T_glass)`，其中 `U_floor` 明确按温室地面面积归一；当前合成场景给该边 `3.0 W m-2_floor K-1`。GreenLight 与 Greenhouses Modelica Library 的固定版本均将顶层空气—覆盖层对流写为随温差变化的自然对流幂律，并在热幕关闭时启用该路径。GreenLight 还显式使用覆盖面积/地面面积比；Modelica 示例把 `surface.k=14000` 作为地面面积输入传入该组件。

这证明本地和参考模型的方程结构不同，且本地边在既有路径消融中对候选轨迹有明显影响；**不能证明本地方程错误，也不能证明换成参考幂律会更符合 AGC 温室**。参考数值来自文献基准配置，非 AGC 测量或校准值。建议短期保持本地默认方程，先完成可追溯的显式候选接口和固定输入方程级对照；只有在面积、屏幕状态、玻璃状态和单位均一致后，才进行候选灵敏度及留出验证。

## 本地实现事实

1. 在 `greenhouse_digital_twin/climate/multinode_thermal.py`，`_CONVECTION_LINKS` 将 `top_air_glass` 定义为 `top_air → glass`。
2. `MultiNodeThermalParameters.convection_w_m2_k` 的参数注册使用单位 `W m-2 floor K-1`、面积基准 `floor_area`。通量计算为注册导热系数乘温差；通过 `_oriented_flux` 将符号规范为源到目标，并形成 `SensibleHeatFlux`，不直接修改状态。
3. 对 `top_air_glass`，导热系数乘 `screen_closure`。主空气—玻璃边同时乘 `1-screen_closure`，因此幕布开闭会在两条覆盖换热路径间切换，而不是简单叠加两条完整边。
4. `experiments/run_v2_b1_multinode_timestep_convergence.py` 的合成场景给 `top_air_glass=3.0`。参数绑定器明确写明该值来自显式合成候选场景、未由 AGC 测量或校准，并非运行时默认值。
5. 本地边使用玻璃隐藏状态；当前 AGC 可观测通道不提供玻璃温度。因此该边的残差影响不能单独辨识其换热系数或方程。

## 固定版本参考事实

### GreenLight

- 仓库固定版本：`e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`，来源注册表标为候选参考。
- 文件：`greenlight/models/katzin_2021/definition/vanthoor_2011/greenhouse_vanthoor_2011_chapter_8.json`。
- `hTopCovIn` 定义为 `sensible(cHecIn * abs(tTop-tCovIn)**0.33 * aCov/aFlr, tTop, tCovIn)`，映射到温室覆盖面积/地面面积基准；参考标注为 Vanthoor 2011 Eq. 8.40、Table 8.4。
- 共用 `sensible(hec,t1,t2)=abs(hec)*(t1-t2)`，意为从对象 1 到对象 2 的显热通量。
- 参考配置给 `aCov=18000 m2`、`aFlr=14000 m2`、`cHecIn=1.86`。这些是 GreenLight/Vanthoor Netherlands 示例配置，不是 AGC 实测几何或校准值。
- `cHecIn` 元数据单位标注为 `W m-2 K-1`，而公式又乘以 `|ΔT|^0.33`。按公式维度，幂律系数需有相应的经验幂指数单位才能使结果为热通量；因此注册表单位本身不足以支持直接数值移植，应查原论文表格/方程约定并在本地参数定义中明确采用的单位约定。
- 原始来源追溯：WUR Research Portal 确认 Vanthoor (2011) 博士论文 *A model-based greenhouse design method*，DOI `10.18174/170301`，并链接至 WUR eDepot；本次访问 eDepot PDF 返回 HTTP 403。因此 Eq. 8.40 / Table 8.2 的原论文正文与表格尚未被本次独立核读，GreenLight JSON 的方程/单位映射目前仍是固定版本上游的转录证据，而非经原论文复核的证据。

### Greenhouses Modelica Library

- 仓库固定版本：`89ae0e8097eb0751abce2013d304fa5f9c09b885`，来源注册表标为候选参考。
- 文件：`Greenhouses/Flows/HeatAndVapourTransfer/Convection_Condensation.mo`。
- 对有热幕的覆盖层，幕上空气—覆盖层边为 `HEC_ab = SC * 1.7 * max(1e-9,abs(dT))^0.33 * cos(phi)^(-0.66)`；热流为 `Q_flow=A*HEC_ab*dT`。这里 `SC=1` 表示闭幕，`SC=0` 表示开幕，`A` 参数注释为 floor surface。
- 示例 `Greenhouses/Components/Greenhouse/Unit/Greenhouse_2.mo` 将 `A=surface.k` 传入该流组件，定义 `surface(k=1.4e4)`；同一示例的覆盖、空气、冠层和地面组件也使用这个地面面积缩放量。连线将 `air_Top` 接入流组件 a 端、覆盖层接入 b 端。
- 该组件同时实现凝结质量流，但其凝结路径、状态量和参数必须与显热边分别审计；本报告不据此推断本地玻璃凝结模型等价。

## 差异与含义

| 项目 | 本地候选 | GreenLight 固定版本 | Modelica 固定版本 |
|---|---|---|---|
| 换热律 | 固定 `U·ΔT` | `c·|ΔT|^0.33·(A_cov/A_floor)·ΔT` | `1.7·|ΔT|^0.33·cos(phi)^-0.66·A_floor·ΔT` |
| 屏幕门控 | `screen_closure` | 通过热幕/分区方程进入 | `SC` 直接乘幂律系数 |
| 面积基准 | 每平方米地面面积 | 覆盖面积折算至地面面积 | 组件按地面面积缩放 |
| 隐状态要求 | 顶层空气温度、玻璃温度 | 顶层空气温度、内覆盖温度 | 顶层空气温度、覆盖温度 |
| 参数证据 | 当前数值为显式合成场景 | 文献基准示例值 | 文献/示例组件系数；AGC 未识别 |

幂律的系数不能只因数字看起来相近而与线性 `U` 比较；其维度和面积基准不同。GreenLight 与 Modelica 的系数表达也不应视为完全相同：前者显式包含 `aCov/aFlr`，后者按 `A=floor area` 计量且包含坡度项。两者差异可能来自模型约定、参数定义或参考方程版本，需查原始论文后才能决定是否协调。

## 与 B1 RH 边界路径消融的关系

报告 `agc_b1_reference_top_air_path_ablation_20261005_r2.md` 的同一时点消融显示，移除本地顶层空气—玻璃显热边会明显改变隐藏顶层状态和可观测主空气温湿度残差，并且该窗口内未触发原 RH 越界。其他边移除的结果方向并不一致。这是**代码路径敏感性**证据，不是因果归属或机制有效性证据：所有消融都构造了非物理反事实，隐藏节点初值为先验，通风几何/流量仍有不确定性。

尤其不能从“删除该边后 RH 越界消失/残差减小”推出应删除这条真实物理边。该边也可能只是通过错误初值、其他交换边误差、边界时序或未知通风造成补偿。

## 证据分层

- **事实：** 本地采用固定线性、地面面积归一关系；两个固定参考版本含温差幂律自然对流；本地顶层空气与玻璃温度不可直接观测。
- **解释：** 参考幂律是本地线性边的合理候选替代结构；但现有运行证据无法判定哪种关系更适用于 AGC。
- **待检假设：** 高 RH 边界可能受顶层空气—玻璃热边、隐藏状态初值、幕间交换、通风参数或观测时序共同影响。
- **建议：** 保持本地现有实现为默认候选方程；若新增幂律候选，要求显式选择、完整系数单位、玻璃覆盖面积/地面面积、坡度/几何以及来源版本；不得沿用参考默认值冒称 AGC 校准。

## 建议的下一项可复现实验

1. 固定数据、天气、执行器、初始所有状态、所有非目标通量和积分步长，仅替换 `top_air_glass` 热边方程。
2. 比较当前固定线性律、GreenLight 形式和 Modelica 形式时，先将其统一成 `W m-2 floor` 通量；面积比只在转换一次的位置施加，避免重复缩放。
3. 采用有来源的系数先验范围做敏感性包络，而非把某个参考点当 AGC 最佳值；明确报告原论文单位约定未核实前的临时量纲限制。
4. 检查两个方向的温差、幕布开/闭边界、玻璃/顶层状态能量收支和多步长稳定性。
5. 报告共同时间点的温度、RH、CO₂残差、首次越界时刻、隐藏状态范围和通量账本；所有候选仍为 `experimental / hold`。只有连续时间留出和跨隔间留出均无退化，且参数可辨识性审计支持时，才讨论晋级。

## 可复核来源与文件指纹

路径均相对于当前工作区或固定参考归档根目录；哈希为本次读取到的文件 SHA-256。

| 文件 | SHA-256 |
|---|---|
| 本地 `greenhouse_digital_twin/climate/multinode_thermal.py` | `763D62C10FB850DAA8AA2443127616003645B350A3C31341B2AF0534725317FF` |
| 本地 `experiments/run_v2_b1_multinode_timestep_convergence.py` | `8F15B6EF19FAF16B5EE43E5414DFFB2B32D433DA6ECB7194749ABE91C81ABE8F` |
| GreenLight chapter 8 definition JSON | `55C33C3B068EF3BFCAE3E3683711E7DF46161724332F445FDA58D44F3DB4B129` |
| Modelica `Convection_Condensation.mo` | `6B6A94352E2195B0E83D029EE49E9EEEC5AF99BCFA9AB3D8BDD9F3EDDBFC9166` |
| Modelica `Greenhouse_2.mo` | `DD10C03636E33F17221F7DF7230B4532B1EB6ADCFFEC9AB65EE53753CAE5A733` |

参考版本与许可证状态以 `docs/knowledge_base/source_registry.yaml` 中上述固定提交为准；本次仅审阅方程和示例连线，没有复制上游代码。

原始文献书目记录：[WUR Research Portal：Vanthoor, *A model-based greenhouse design method*](https://research.wur.nl/en/publications/a-model-based-greenhouse-design-method/)；官方全文入口：[WUR eDepot 170301](https://edepot.wur.nl/170301)，本次访问受限（HTTP 403），未用于核定幂律系数单位。
