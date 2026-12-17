# 温室“执行动作 → 环境响应”解耦与建模文献检索

检索日期：2026-09-14（Asia/Shanghai）  
检索范围：Elsevier/ScienceDirect、Springer、Wiley、Taylor & Francis、MDPI、PLOS、IFAC/IEEE、Acta Horticulturae，以及 OpenAlex/Crossref、机构仓储、GitHub、Zenodo/WUR/TU Delft 数据与代码。

## 1. 先界定“相似”的三种含义

文献中的 decoupling 不是一个单一概念，不能把所有“解耦控制”论文直接视为动作机理研究：

1. **物理因果分解**：把开窗、帘幕、加热等动作转换为空气交换、显热、潜热、辐射、CO₂ 和作物蒸腾等通量，再由守恒方程得到温室状态。
2. **系统辨识**：用阶跃、PRBS、双位试验、N4SID、ARX/传递函数、NARX/神经网络，从动作输入和环境输出估计动态响应、时滞和交叉耦合。
3. **控制意义上的输入—输出解耦**：通过动态解耦、反馈线性化、模糊解耦或逆解耦，使温度、湿度、CO₂ 等控制回路互相少干扰；它未必识别了每个物理执行器的真实作用。

## 2. 初步结论

**已有大量相似工作的“组成部分”，但没有发现一篇公开论文完整覆盖你们当前的目标链条**：

`控制意图/设定值 → 隐含控制器 → 约束后的物理命令 → 执行器动态 → 实际执行状态 → 动作耦合/通量 → 中央能量-水分-CO₂ 守恒 → 温室状态 → 延迟观测`

最接近的文献组合是：

- **开窗动作响应**：Boulard 等的瞬态开窗模型、Zhang 等的中国日光温室 CFD—能量平衡耦合、侧窗动力学模型，以及自然通风率/温湿度空间分布 CFD 研究。
- **帘幕动作响应**：热幕传热/辐射/渗透率模型、幕位置 NARX 模型、热幕—加热联合实验和开源 Modelica/PLOS 多物理模型。
- **动作输入辨识**：1995 年 PRBS 加热试验、2008 年 PRBS 神经网络辨识、2016 年按 on/off 执行器状态分区的机理模型。
- **多变量解耦**：2013 动态解耦、2015 模糊解耦、2024 逆解耦；这些工作主要服务于控制器设计，通常不是“独立估计每个动作的因果响应”。

因此，“已有温室模型”不能直接否定你们工作的差异性；更准确的创新判断应放在：**执行器语义和实际状态是否显式建模、动作响应是否可分解、动作间耦合是否通过通量统一表达、是否在真实多区运行数据上做独立验证**。

## 3. 一级文献：最接近“动作 → 环境响应”

| 文献 | 动作/输入 | 输出与方法 | 与本工作的匹配判断 |
|---|---|---|---|
| [Boulard & Baille, 1993, AFM, DOI:10.1016/0168-1923(93)90001-X](https://www.sciencedirect.com/science/article/pii/016819239390001X) | 自然通风、雾化冷却 | 线性化热量/水分平衡，温度—湿度耦合 | 早期低阶物理动作响应基线；没有现代执行器动态层 |
| [Boulard, Draoui & Neirac, 1996, Acta Hortic. 406.4](https://www.actahort.org/books/406/406_4.htm) | 通风口、加热、雾化冷却 | 由执行器状态和室外气象驱动的温湿度/蒸腾动态模型；输入输出在线辨识 | **很接近**；明确把执行器状态作为模型输入，并做了实验校准 |
| [Boulard et al., 1999, AFM, DOI:10.1016/S0168-1923(99)00041-6](https://www.sciencedirect.com/science/article/pii/S0168192399000416) | 屋顶窗开启角度 | 瞬态温度、湿度比、通风交换；全尺寸温室实验校准 | **单动作开窗的代表性基线**；揭示开度、风速、太阳辐射的非线性/情景依赖 |
| [Boulard & Wang, 2002, “The effect of insect-proof screens…”](https://www.sciencedirect.com/science/article/pii/S0168192301002805) | 开窗上的防虫网 | 多孔介质压降、通风阻力、温湿度升高 | 对“开窗实际有效通风面积/阻力”建模非常关键 |
| [Bartzanas, Boulard & Kittas, 2002](https://www.sciencedirect.com/science/article/pii/S0168169901001880) | 开口防虫网 | CFD 多孔屏障；气流、温度梯度、作物—空气交换 | 从“命令开窗”推进到“有效气流/空间效应” |
| [Bartzanas et al., 2004, DOI:10.1016/j.matcom.2003.09.017](https://www.sciencedirect.com/science/article/pii/S0378475403001368) | 通风率/窗口控制 | 多跨温室通风率简化模型，长期实测对比 | 通风动作到交换率的工程低阶模型 |
| [Bartzanas, Boulard & Kittas, 2004, DOI:10.1016/j.biosystemseng.2003.10.006](http://hdl.handle.net/11615/26169) | 不同通风口布置 | 4 种开口配置、通风率、作物区温度和速度场 | 说明“同样开度”不等于同样环境效果 |
| [Bournet & Boulard, 2010, DOI:10.1016/j.compag.2010.08.007](https://www.sciencedirect.com/science/article/pii/S0168169910001511) | 通风器配置 | 实验与 CFD 综述：几何、风向、作物、屏幕对分布式气候的影响 | 通风动作模型的主要综述入口 |
| [Zhang et al., 2019, DOI:10.1016/j.compag.2019.04.024](https://www.sciencedirect.com/science/article/pii/S0168169918301121) | 中国日光温室上下风口开度 | CFD 与能量平衡耦合；湿度/温度随开度非线性下降；缩尺试验验证 | **很接近单动作非线性响应** |
| [He et al., 2018, DOI:10.1016/j.compag.2017.10.001](https://www.sciencedirect.com/science/article/pii/S0168169917303447) | 后墙可拆卸、通风尺寸 | 瞬态 2D CFD，优化开口尺寸 | 适合比较几何参数和动作效果，不是数据驱动执行器辨识 |
| [Revista Mexicana de Física, 2021, DOI:10.31349/RevMexFis.67.100](https://www.scielo.org.mx/article_plus.php?lng=es&pid=S0035-001X2021000100012&tlng=en) | 侧通风窗开/关 | 含地面、加热、水汽、CO₂ 平衡；通风率随开度、风速变化 | **明确面向“侧窗动作模型”**，但模型结构较简化 |
| [Event-triggered control for greenhouse temperature under natural ventilation, 2020, DOI:10.1080/21642583.2020.1833788](https://www.tandfonline.com/doi/full/10.1080/21642583.2020.1833788) | 左右天窗、门的开度 | CFD/热平衡；动作变量为窗口开度和门开闭 | 动作进入方程，但重点仍是事件触发控制 |
| [Liran et al., 2008, DOI:10.17660/ActaHortic.2008.801.108](https://www.actahort.org/books/801/801_108.htm) | 自然通风开口 | 示踪衰减、超声风速与 CFD 对照 | 适合评估通风率和空间气流观测误差 |
| [Analysis of greenhouse ventilation efficiency based on CFD, 2006, DOI:10.1016/j.biosystemseng.2006.05.004](https://www.sciencedirect.com/science/article/pii/S1537511006001747) | 屋顶开口配置、风速 | 2600 m² 四跨温室实测通风率校准 CFD；分析温度/气流均匀性 | 分布式动作效应的强参考 |
| [The effect of vent openings on the microclimate inside multi-span greenhouses, DOI:10.1080/19942060.2015.1061553](https://www.tandfonline.com/doi/pdf/10.1080/19942060.2015.1061553) | 开口尺寸与配置 | CFD+作物蒸腾；分析夏冬季降湿时间、温湿度分布 | 将“开窗动作”连到除湿效能 |
| [Efficacy of greenhouse natural ventilation, 2016](https://www.sciencedirect.com/science/article/pii/S0378778816303759) | 自动全开、不同屋顶通风配置 | 监测校准 CFD；把风向纳入通风控制输入 | 说明外界风向是动作效果的重要混杂/调节变量 |
| [Greenhouse microclimate and dehumidification effectiveness, 2007, DOI:10.1016/j.buildenv.2006.06.020](https://www.sciencedirect.com/science/article/pii/S0360132306003155) | 加热+通风 | CFD 验证速度、温度、湿度分布和除湿效果 | 直接体现动作交互：加热本身与通风除湿不能混为一个动作 |

## 4. 帘幕、遮阳和屏幕动作

| 文献 | 研究对象 | 主要贡献 |
|---|---|---|
| [Experimental and computer performance evaluation of a movable thermal insulation, 1986, DOI:10.1016/S0021-8634(86)80003-8](https://www.sciencedirect.com/science/article/pii/S0021863486000038) | 可移动热绝缘/热幕 | 含温室、作物、土壤、覆盖物、屏幕温度的动态热质模型；比较有/无屏幕 |
| [Bailey, 1988, DOI:10.1016/0021-8634(88)90206-5](https://www.sciencedirect.com/science/article/pii/0021863488902065) | 透明/铝化热幕 | 热损失模型、屏幕动作策略、光损失—节能权衡；重点是控制策略仿真 |
| [Thermal radiation inside a single span greenhouse with a thermal screen, 1991](https://doi.org/10.1016/0021-8634(91)80045-G) | 热幕 | 屏幕对辐射换热的影响 | 支持将热幕建模为辐射边界，而不是简单的开关 |
| [Influence of an aluminized thermal screen on greenhouse microclimate, 2003, DOI:10.13031/2013.15636](https://doi.org/10.13031/2013.15636) | 铝化热幕 | 微气候和冠层能量平衡 | 适合动作—冠层能量通量链条 |
| [Effect of cyclic heating and a thermal screen, DOI:10.1016/j.biosystemseng.2008.11.013](https://www.sciencedirect.com/science/article/pii/S1537511008003012) | 周期加热+热幕 | 夜间热损失、冠层温度和空气温度 | 热幕与加热的交互效应参考 |
| [Vapour removal from the greenhouse using forced ventilation when applying a thermal screen, 2008](https://www.actahort.org/books/801/801_101.htm) | 热幕+强制通风 | 热幕开启时的水汽移除 | 说明帘幕动作可能增加而非简单减少湿度风险 |
| [Analysis of thermal screen effects using a multi-layer screen model, 1985](https://www.actahort.org/books/174/174_17.htm) | 多层热幕 | 多层屏幕对温室环境的分层影响 | 早期层化建模参考 |
| [Shading screens for improvement of night-time climate, 2013, DOI:10.5424/sjar/2013111-411-11](https://doi.org/10.5424/sjar/2013111-411-11) | 遮阳屏/夜间气候 | 夜间温室气候改善 | 偏实验与应用，不是完整动作动力学 |
| [Analysis of shading screens on greenhouse microclimate, 2022, DOI:10.1016/j.buildenv.2021.108691](https://www.sciencedirect.com/science/article/pii/S0360132321010817) | 3 种商业遮阳屏 | CFD 耦合太阳辐射与多孔材料；测量屏幕渗透性并验证温度/速度 | 将光学、传热和通风阻力放入同一动作效果模型 |
| [Dynamic neural network modeling of thermal curtain positions, 2024, DOI:10.4081/jae.2024.1563](https://www.agroengineering.org/jae/article/view/1563) | 两个相邻单跨温室、不同热幕位置 | NARX/动态神经网络预测热环境 | **最接近“帘幕位置作为显式输入”的数据驱动工作之一**；需要注意泛化和物理可解释性 |
| [Optimization of greenhouse thermal screens, 2019, DOI:10.3390/en12193592](https://doi.org/10.3390/en12193592) | 热幕 | 以节能为目标优化热幕 | 重点优化，不等同于独立动作响应识别 |
| [A two-factor thermal screen control strategy, 2023, DOI:10.3390/agronomy13030821](https://doi.org/10.3390/agronomy13030821) | 中国高纬日光温室热幕 | 两因素热幕控制 | 可作为热幕策略与环境变量耦合的补充 |

## 5. 加热、湿度、CO₂、灌溉和照明动作

| 文献 | 动作/输出 | 价值与边界 |
|---|---|---|
| [Identification of transfer functions for greenhouse air temperature, 1995, DOI:10.1006/jaer.1995.1093](https://www.sciencedirect.com/science/article/pii/S0021863485710931) | PRBS 加热 → 空气温度 | 明确用 PRBS 打破加热与天气的相关性；识别约 5 min 和 25 min 两个加热时间尺度；**动作辨识方法学基线** |
| [Ferreira et al., 2008, DOI:10.1109/IJCNN.2008.4634310](https://doi.org/10.1109/IJCNN.2008.4634310) | PRBS 执行器 → 温室气候 | RBF/NARX 神经网络过程模型；用伪随机动作构造辨识数据 | 系统辨识很接近，但动作仍是控制输入，物理通量未显式拆出 |
| [Dynamic mechanistic modeling with on-off actuators, 2016, DOI:10.12928/TELKOMNIKA.v14i2A.4368](https://doi.org/10.12928/TELKOMNIKA.v14i2A.4368) | 加热、通风、加湿/除湿等 on/off 状态 | 按执行器组合划分运行子状态，分别建温度/湿度机理模型 | 对“模式切换/离散动作状态”很有参考价值 |
| [Bartzanas et al., 2005, DOI:10.1016/j.biosystemseng.2005.04.012](https://doi.org/10.1016/j.biosystemseng.2005.04.012) | 管道加热 vs 管道+空气加热 | 实验比较空气温度、RH、露点、凝露和蒸腾 | 说明加热位置是必须保留的执行器属性 |
| [Robust controllers for temperature and CO₂, 1999, DOI:10.1016/S0967-0661(99)00042-8](https://www.sciencedirect.com/science/article/pii/S0967066199000428) | 通风+CO₂ 注入 | 温度控制调通风、CO₂ 控制调注入；考虑通风对 CO₂ 的损失 | 物理交互被承认，但主要服务于控制回路解耦 |
| [Process-based humidity control regime, 2003, DOI:10.1016/S0168-1699(03)00079-6](https://www.sciencedirect.com/science/article/pii/S0168169903000796) | 湿度/VPD 控制 | 以作物过程为基础的湿度控制；评估能源影响 | 将湿度动作与作物过程连接起来 |
| [Evaluation of event-based irrigation control, 2017, DOI:10.1016/j.agwat.2016.08.008](https://www.sciencedirect.com/science/article/pii/S037837741630292X) | 事件式灌溉 → 基质水分/蒸腾 | 作物蒸腾与基质水分模型结合实验/模拟 | 支持把灌溉动作同时分到根区状态和空气水汽通量 |
| [Identification and modelling of drop-by-drop irrigation, 2018, DOI:10.1002/ird.2253](https://doi.org/10.1002/ird.2253) | 压力/流量 → 土壤湿度 | 黑箱输入输出模型 | 适合作为根区动作响应的相邻参考 |
| [CFD crop submodel under water restriction, 2018](https://www.sciencedirect.com/science/article/abs/pii/S0168169916306883) | 灌溉/水分限制 → 蒸腾、叶温、空气 RH | Van Genuchten 基质水分模型+CFD 作物子模型 | 物理链条完整，但空间 CFD 成本高 |
| [GreenLight, 2020, DOI:10.1016/j.biosystemseng.2020.03.010](https://www.sciencedirect.com/science/article/pii/S1537511020300738) | HPS/LED 补光 → 热、辐射、作物 | 开源 MATLAB 模型；明确比较不同灯具的热需求 | 开源且物理过程清晰；照明动作是重点，不是通风解耦 |
| [A greenhouse modeling and control using deep neural networks, DOI:10.1080/08839514.2021.1995232](https://www.tandfonline.com/doi/full/10.1080/08839514.2021.1995232) | 喷雾、帘幕、滑窗、加热器 → 温度/RH | 40 m² 玻璃温室 MIMO 数据驱动模型 | 动作覆盖面广，但黑箱可解释性和迁移性有限 |
| [A physics-based modelling and control of greenhouse air temperature, 2023](https://www.mdpi.com/1996-1073/16/6/2708) | PWM 加热 → 空气温度 | 物理模型+FOPDT/双位试验+IoT 数据校准验证 | 适合作为低阶加热执行器动态建模参考 |

## 6. 多变量解耦和低阶系统辨识

| 文献 | 解耦方式 | 需要避免的误读 |
|---|---|---|
| [Modelling and PIP control of a glasshouse micro-climate, 1994, DOI:10.1016/0967-0661(94)90003-5](https://www.sciencedirect.com/science/article/pii/0967066194900035) | 从非线性仿真/辨识得到低阶 MIMO 模型，PIP 控制 | 主要目标是控制稳定性和设定值跟踪 |
| [Multivariable greenhouse climate control using dynamic decoupling, 2013, DOI:10.3182/20130828-2-SF-3019.00064](https://www.sciencedirect.com/science/article/pii/S1474667015350023) | CO₂、温度、湿度非线性状态模型；动态线性输入输出解耦 | 多为仿真，不能证明物理动作贡献被正确分离 |
| [Fuzzy decoupling control of greenhouse climate, 2015, DOI:10.1007/s13369-015-1719-5](https://iris.polito.it/handle/11583/2627934) | 经验证物理模型+温湿度相关性+模糊解耦 | 重点是控制器效果，不是执行器真实状态重构 |
| [Greenhouse Environmental Control Using Optimized MIMO PID, 2011, DOI:10.3390/s110605792](https://doi.org/10.3390/s110605792) | 通风/冷却、加湿、加热、CO₂ 等 MIMO 输入；低频解耦+GA-PID | 使用收集数据测试，但仍偏控制设计 |
| [A practical solution for multivariable control, 2024, DOI:10.1016/j.ejcon.2024.100967](https://www.sciencedirect.com/science/article/pii/S094735802400027X) | 逆解耦；夜间加热+除湿，白天通风+除湿/加湿；系统辨识低阶线性模型 | 公开、较新、很值得精读；报告称仿真和初步实地测试，但不是完整动作因果分解 |
| [A decoupler assisted optimised controller design, 2022, DOI:10.1504/IJAAC.2022.126081](https://doi.org/10.1504/IJAAC.2022.126081) | 反馈—前馈线性化+GA-PID | 主要是多种负荷下的仿真比较，证据强度低于实测动作辨识 |
| [Model-based predictive control of greenhouse climate, 2007, DOI:10.1016/j.compag.2006.12.001](https://www.sciencedirect.com/science/article/pii/S0168169906001165) | 非线性第一性原理模型+参数识别+MBPC | 是综合控制框架，不是单动作解耦论文 |
| [Constrained temperature and RH predictive control, DOI:10.1016/j.inpa.2023.04.003](https://doi.org/10.1016/j.inpa.2023.04.003) | N4SID 的 MISO 温度/RH 模型；加热、通风输入 | 适合参考低阶动作—状态模型和约束 MPC |

## 7. 整体温室、开源模型和可复用数据

| 资源/文献 | 内容 | 对本工作的用途 |
|---|---|---|
| [Sourisseau et al., 2026, PLOS One, DOI:10.1371/journal.pone.0340619](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0340619) | 开源 Modelica 多物理温室模型；通风、热幕、遮阳幕、加热管、风管、作物蒸腾、CO₂、热/水分/CO₂ 通量；1037 m² Venlo 温室约 11 个月验证 | **目前整体结构上最接近**；特别适合对照“分层、分区、通量和守恒”设计。但论文自己指出 CO₂ 短时动态因注入频率低和传感器少而未充分研究 |
| [Greenhouses Modelica Library, 2019, DOI:10.3384/ecp19157533](https://orbi.uliege.be/handle/2268/233577) | 开源 Modelica 温室气候、作物、通风、加热及能源耦合库 | 可作为开放组件化架构参照；不能直接替代本地校准 |
| [A modeling framework for electrical and thermal energy systems, DOI:10.1007/s12273-021-0851-2](https://link.springer.com/article/10.1007/s12273-021-0851-2) | 开源 Modelica 框架；温室气候、作物、能源设备、规则控制；热幕策略改变可节省热能 | 系统级能量耦合很有价值，但侧重能源系统和控制 |
| [GreenLight, DOI:10.1016/j.biosystemseng.2020.03.010](https://www.sciencedirect.com/science/article/pii/S1537511020300738) / [GitHub](https://github.com/BartvLaatum/GreenLight) | 开源 MATLAB 动态温室—作物—补光模型 | 代码和物理方程可复用，注意其执行器语义和本地设备不一定一致 |
| [GreenLightPlus GitHub](https://github.com/greenpeer/GreenLightPlus) | GreenLight 与 EnergyPlus 集成，GPLv3 | 适合能源耦合与软件架构比较 |
| [GreenLight-Gym2 GitHub](https://github.com/BartvLaatum/GreenLight-Gym2) | 阀门、热幕、屋顶通风、灯、遮光幕等动作空间；5 min 步长；动作映射到物理控制变化率 | 适合比较“直接物理动作接口”；它是仿真基准，不是现场执行器辨识证据 |
| [AGC Second Edition dataset, WUR](https://research.wur.nl/en/datasets/autonomous-greenhouse-challenge-second-edition-2019/) | 六分区樱桃番茄公开数据；气候、灌溉、执行器状态/设定值、资源、产量、品质、根区 | 可做动作—响应辨识；必须严格区分设定值、状态反馈和实际物理执行 |
| [AGC First Edition dataset, Figshare](https://figshare.com/articles/dataset/Autonomous_Greenhouse_Challenge_First_Edition_2018_/12717758) | 六分区黄瓜公开数据，CC0 | 可用于跨季节/跨分区对照，但动作可观测性和真实功率仍需审计 |
| [AGC4 dataset, DOI:10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12299141/) | 矮化番茄、多传感器和智能算法数据 | 可补充多传感器和控制策略场景 |
| [A simulator-based planning framework, ICAPS/AAAI 2021](https://ojs.aaai.org/index.php/ICAPS/article/download/15989/15800/19482) | 基于 AGC 的多模块神经网络模拟器，MDP 动作—状态框架 | 适合作为数据驱动基线；不等于物理动作解耦 |
| [GreenLight-Gym, arXiv:2410.05336](https://arxiv.org/abs/2410.05336) | 开源强化学习温室控制基准，包含直接物理动作空间 | 适合比较动作接口、仿真步长和控制任务定义 |
| [Raw data and source code for a full-scale Chinese solar greenhouse model, DOI:10.17632/x67mw8fwd.2](https://data.mendeley.com/datasets/x67mw8fwd2/2) | 全尺寸中国日光温室原始数据、MATLAB 过程模型；2026 数据记录 | 适合独立复现和比较开窗/热过程模型；需重新审计许可、字段和真实动作含义 |
| [Digital Twins in greenhouse horticulture: a review, DOI:10.1016/j.compag.2022.107183](https://doi.org/10.1016/j.compag.2022.107183) | 数字孪生综述，覆盖传感、执行器、模型和控制 | 用来区分“数字孪生架构”与“动作效果模型”两类论文 |
| [Development and analysis of dynamical mathematical models: a review, DOI:10.17660/eJHS.2018/83.5.1](https://experts.arizona.edu/en/publications/development-and-analysis-of-dynamical-mathematical-models-of-gree/) | 温室动态模型综述：机理、黑箱、ODE、差分、传递函数、守恒 | 适合建立模型谱系和评价标准 |
| [Greenhouse natural ventilation models review, DOI:10.3390/agronomy12091995](https://www.mdpi.com/2073-4395/12/9/1995) | 中国温室自然通风模型综述；风压、热压、示踪、能量平衡、CFD | 对开窗动作的风向、开口和通风率关系很有帮助 |
| [Bot, 1983, Greenhouse climate: from physical processes to a dynamic model, DOI:10.18174/188427](https://research.wur.nl/en/publications/greenhouse-climate-from-physical-processes-to-a-dynamic-model) | 温室气候由物理过程到动态模型的经典基础 | 适合追溯守恒、通风、作物和结构热过程的源头 |
| [Vanthoor et al., 2011, Part 1, DOI:10.1016/j.biosystemseng.2011.06.001](https://cir.nii.ac.jp/crid/1360855570089303936) | 基于模型的温室设计方法；动态气候/作物/能源耦合 | 适合整体系统边界和设计模型对照 |

## 8. 与你们当前工作的差异判断

### 已被文献充分覆盖的部分

- 单个开窗动作影响温度、湿度和通风率；并且受开口几何、风速、风向、太阳辐射和内外温差影响。
- 防虫网/遮阳网不能只当作布尔开关，必须影响有效流阻、辐射或透光。
- 热幕会改变热损失、长波辐射、分区体积/温度和水汽风险；热幕与加热、通风存在交互。
- 加热、通风、雾化、CO₂ 注入、补光和灌溉会同时影响多个状态变量。
- MIMO 控制中的温度—湿度—CO₂ 交叉耦合和解耦控制已有较多研究。

### 仍然相对薄弱、可能形成你们贡献的部分

- **命令和实现分离**：设定值/策略意图、控制器输出、约束后命令、实际开度/功率/流量、执行器响应时滞和速率限制没有统一表达。
- **动作效果可加和但不独立**：把各执行器转化为有单位的热量、水汽、空气交换、CO₂、辐射通量，再在中央守恒层合并。
- **受约束动作的因果辨识**：考虑饱和、滞回、互锁、死区、未观测的气候机控制逻辑和动作之间的竞争。
- **多区/空间效应与低阶模型的衔接**：CFD 能给空间分布，但成本高；低阶模型易部署，却常把空间异质性和幕/网的阻力吞进一个系数。
- **真实运行数据的独立验证**：许多论文是仿真或单温室短期实验，缺少跨季节、跨天气、跨分区的 hold-out 验证和不确定性报告。

## 9. 建议优先精读顺序

1. [Boulard et al. 1996](https://www.actahort.org/books/406/406_4.htm)：看“执行器状态作为输入”的低阶动态模型。
2. [Boulard et al. 1999](https://www.sciencedirect.com/science/article/pii/S0168192399000416)：看开窗单动作的瞬态响应和参数依赖。
3. [Zhang et al. 2019](https://www.sciencedirect.com/science/article/pii/S0168169918301121)：看开度—通风—温湿度的非线性。
4. [1995 PRBS 传递函数辨识](https://www.sciencedirect.com/science/article/pii/S0021863485710931)：看如何主动破除天气与动作的相关性。
5. [2024 逆解耦](https://www.sciencedirect.com/science/article/pii/S094735802400027X)：看系统辨识、执行器饱和、日夜模式切换和控制解耦。
6. [2024 热幕位置 NARX](https://www.agroengineering.org/jae/article/view/1563)：看单动作位置变量的动态数据驱动建模。
7. [Sourisseau et al. 2026](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0340619)：看最新开放多物理、多区、屏幕/通风/热/水分/CO₂ 组件化实现。
8. [Greenhouses Modelica Library](https://github.com/queraltab/Greenhouses-Library)：看可复用的开源组件化建模实现。

## 10. 重要限制和检索后的风险提示

- 这次检索证明的是“公开可检索文献中存在大量相近模块”，不能单凭搜索结果宣称绝对首创；尤其中文数据库、付费全文、学位论文和厂商技术文档还可能包含未公开索引的动作模型。
- “解耦”一词存在概念混淆：控制器的数学解耦 ≠ 物理动作贡献的解耦 ≠ 实际执行状态的重构。
- 温度下降不一定意味着相对湿度下降；开窗的湿度效果取决于室外含湿量、作物蒸腾和凝露。加热可能降低 RH%，但不一定降低绝对含湿量。
- 若只有设定值而没有真实开度、加热功率、CO₂ 质量流量、风机状态、灌溉流量、幕位置和控制器内部逻辑，动作效果识别会遭受严重的混杂、反向因果和不可观测性问题。
- 5 min 采样不自动等于 5 min 执行器响应；需要单独估计采样、命令下发、设备机械响应、空气混合和传感器延迟。

## 11. 建议的后续文献数据库字段

建议将候选文献整理为：

`title, authors, year, publisher, doi, oa_url, greenhouse_type, action, action_observed_as, output_state, fluxes, model_form, spatial_resolution, timestep, identification_design, calibration, validation, holdout, uncertainty, code_data, license, similarity_level, notes`

其中 `action_observed_as` 至少区分：`setpoint / controller output / command / realized position / power / flow / inferred state`；这是判断文献是否真的与你们工作同类的关键字段。
