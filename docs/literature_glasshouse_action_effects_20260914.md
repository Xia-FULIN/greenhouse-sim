# 玻璃温室执行动作—环境响应建模：定向借鉴清单

检索日期：2026-09-14  
当前边界：优先纳入玻璃温室、glasshouse、Venlo 型温室；塑料温室、中国日光温室和 screenhouse 暂列补充，不作为当前主证据。  
目的：确认已有研究中哪些方程、实验设计、辨识方法、执行器接口和开源实现可以借鉴。

## 一、最值得直接借鉴的玻璃温室研究

| 优先级 | 来源 | 玻璃温室证据 | 可以借鉴什么 | 证据边界 |
|---|---|---|---|---|
| 1 | [Natural ventilation of greenhouses: experiments and model, 1999, DOI:10.1016/S0168-1923(99)00041-6](https://www.sciencedirect.com/science/article/pii/S0168192399000416) | 约 960 m²、四跨、全尺寸玻璃温室，种植辣椒，连续屋顶窗 | 开窗后温度和湿度比的瞬态守恒模型；开口高度、风速、太阳辐射参数化；实验拟合 | 主要是屋顶窗、短时响应；没有完整执行器机械动态 |
| 2 | [Quantification of ventilation of a greenhouse with a roof opening, 1995, DOI:10.1016/0168-1923(95)02232-M](https://ir.lib.uth.gr/xmlui/handle/11615/29472) | 现场玻璃温室、连续屋顶开口、N₂O 示踪气体 | 通风率作为开口面积、内外温差、风速和风向的函数；验证风速影响的非线性 | 重点是通风交换率，不是完整温湿度状态模型 |
| 3 | [Analysis of greenhouse ventilation efficiency based on CFD, 2006, DOI:10.1016/j.biosystemseng.2006.05.004](https://www.sciencedirect.com/science/article/pii/S1537511006001747) | 2600 m²、四跨玻璃温室，分为两个隔间 | 屋顶窗配置、风速、气流场、通风率和分布式温度；先用实测通风率校准 CFD | CFD 结果依赖网格、边界和作物冠层参数；不适合直接作为低阶在线模型 |
| 4 | [Measurement and numerical simulation of microclimate in a naturally ventilated large multi-span glasshouse, Acta Hortic. 691.80](https://www.actahort.org/books/691/691_80.htm) | 2500 m² 商业多跨玻璃温室，连续屋顶通风窗 | 现场多点测量与数值模拟；风速、风向、开口大小对温度场和气流场的影响 | 模型低估通风通量，作者指出可能与泄漏和三维循环有关；这是很有用的误差提醒 |
| 5 | [Numerical prediction of vent arrangements in a multi-span glasshouse, 2007](https://www.sciencedirect.com/science/article/pii/S1537511007001705) | 2500 m²、四跨、4 mm 玻璃覆盖，连续屋顶窗和侧窗 | 不同迎风/背风屋顶窗组合对通风和能量传递的影响；双波段辐射模型 | 偏设计/配置分析，主要是数值模拟 |
| 6 | [The effect of insect-proof screens in roof openings, 2001, DOI:10.1016/S0168-1923(01)00280-5](https://www.sciencedirect.com/science/article/pii/S0168192301002805) | 屋顶通风玻璃温室实验 | 将防虫网作为多孔介质，建压降和有效通风阻力；解释“窗已打开但换气不足” | 需将网孔/压降参数替换为本地材料数据 |
| 7 | [Calibration and validation of a greenhouse climate control model, Acta Hortic. 406.4](https://www.actahort.org/books/406/406_4.htm) | 以温室气候控制为对象的动态模型与实验校准 | 由通风口、加热、雾化冷却等执行器状态和室外气象驱动温湿度/蒸腾；在线参数辨识 | 需要全文确认具体玻璃结构和执行器测量方式；方法本身高度可借鉴 |
| 8 | [Experimental and computer performance evaluation of a movable thermal insulation, 1986, DOI:10.1016/S0021-8634(86)80003-8](https://www.sciencedirect.com/science/article/pii/S0021863486000038) | 玻璃温室热工动态研究脉络中的可移动热绝缘/热幕 | 有/无热幕下的温室、作物、土壤、覆盖物和屏幕温度动态；热幕动作的热质效应 | 早期模型，执行器位置/速度等现代设备信息有限 |
| 9 | [Control strategies to enhance the performance of greenhouse thermal screens, 1988, DOI:10.1016/0021-8634(88)90206-5](https://www.sciencedirect.com/science/article/pii/0021863488902065) | 玻璃温室热损失与早期番茄生产模型 | 屏幕关闭条件、太阳辐射、节能收益和光损失之间的权衡 | 重点是屏幕策略仿真，不是现场动作辨识 |
| 10 | [Effect of cyclic heating and a thermal screen, DOI:10.1016/j.biosystemseng.2008.11.013](https://www.sciencedirect.com/science/article/pii/S1537511008003012) | 玻璃温室夜间热损失/微气候实验 | 热幕与周期加热的交互、冠层温度、空气温度和夜间散热 | 可用于拆分“加热动作”和“热幕动作”的交互项 |
| 11 | [Dynamic neural network modeling of thermal curtain positions, 2024, DOI:10.4081/jae.2024.1563](https://www.agroengineering.org/jae/article/view/1563) | 两个相邻单跨实验温室；具体覆盖材料需全文复核 | 热幕位置作为显式输入的 NARX 动态模型；可借鉴时滞、窗口和验证组织方式 | 数据驱动模型的物理解释和跨温室迁移仍需本地检验 |
| 12 | [A practical solution for multivariable control of temperature and humidity, 2024, DOI:10.1016/j.ejcon.2024.100967](https://www.sciencedirect.com/science/article/pii/S094735802400027X) | 使用地中海温室实测扰动，另有初步设施试验 | 由温室数据辨识低阶模型；处理加热、通风、除湿、加湿的交叉耦合、饱和和日夜模式切换 | 主要目标是控制器解耦；可借鉴辨识和约束处理，不应直接当作物理因果证明 |

## 二、玻璃温室动作辨识方法学

### 1. 主动试验：PRBS、阶跃和双位测试

[Identification of Transfer Functions for Control of Greenhouse Air Temperature, 1995, DOI:10.1006/jaer.1995.1093](https://www.sciencedirect.com/science/article/pii/S0021863485710931) 是最值得借鉴的方法学来源之一。它用 PRBS 加热信号降低加热输入与太阳辐射等变量的相关性，并以 2 min 采样识别加热到空气温度的传递函数。该思路可以转化为：

`动作试验设计 → 记录实际动作状态 → 同步记录室外扰动 → 识别动作响应和交叉响应 → 用独立时段验证`

[Ferreira 等，2008, DOI:10.1109/IJCNN.2008.4634310](https://doi.org/10.1109/IJCNN.2008.4634310) 进一步用 PRBS 生成温室执行器输入，建立 RBF/NARX 过程模型。它适合借鉴数据组织和模型训练，但若目标是物理可解释的通量分解，仍需在神经网络之外保留动作—通量层。

[Dynamic Mechanistic Modeling of Air Temperature and Humidity with On-Off Actuators, 2016, DOI:10.12928/TELKOMNIKA.v14i2A.4368](https://doi.org/10.12928/TELKOMNIKA.v14i2A.4368) 则按 on/off 执行器组合划分温室运行子状态，并在玻璃温室中验证温度和 RH 模型。它适合借鉴离散运行模式、动作组合和模式切换的建模方式。

### 2. 被动运行数据：从设定值转向实际执行状态

玻璃温室研究普遍说明，不能只把“通风设定值”或“热幕设定值”直接当成物理作用量。至少需要区分：

- 控制器设定值；
- 控制器输出/命令；
- 窗口实际开度、热幕实际位置；
- 加热实际功率或热水流量；
- 风机实际运行状态和风量；
- CO₂ 实际质量流量；
- 设备响应延迟、速率限制、死区和滞回。

这一点与玻璃温室中的通风率研究直接一致：开口面积只是输入之一，真正决定空气交换的还包括风压、热压、泄漏和开口阻力。[Kittas 等 1995](https://ir.lib.uth.gr/xmlui/handle/11615/29472) 和 [Boulard 等 1999](https://www.sciencedirect.com/science/article/pii/S0168192399000416) 可作为这部分的起始依据。

## 三、整体玻璃/Venlo 温室模型和开源实现

| 来源 | 可以借鉴什么 | 使用建议 |
|---|---|---|
| [Sourisseau 等，2026，PLOS One, DOI:10.1371/journal.pone.0340619](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0340619) | Venlo 型温室的通风、水平热幕/遮阳幕、侧墙热幕、加热管、风管、作物蒸腾、热/水分/CO₂ 流和多区耦合；开放 Modelica 实现和全年数据 | 作为整体架构与通量接口的首要参考；只借鉴结构和方程形式，参数必须本地校准 |
| [Greenhouses Modelica Library, 2019, DOI:10.3384/ecp19157533](https://orbi.uliege.be/handle/2268/233577) / [GitHub](https://github.com/queraltab/Greenhouses-Library) | 开源组件化温室气候、通风、加热、作物和能源系统；独立连接器和热/水汽/CO₂ 流 | 适合借鉴模块边界和 typed flow 思路；注意许可证和本地 Python 架构差异 |
| [A modeling framework for electrical and thermal energy systems, DOI:10.1007/s12273-021-0851-2](https://link.springer.com/article/10.1007/s12273-021-0851-2) | 玻璃温室气候、能源设备、规则控制和热幕策略的系统耦合 | 适合借鉴动作对能源系统的影响表达 |
| [GreenLight, 2020, DOI:10.1016/j.biosystemseng.2020.03.010](https://www.sciencedirect.com/science/article/pii/S1537511020300738) / [GitHub](https://github.com/BartvLaatum/GreenLight) | 开源温室—作物—补光动态模型；HPS/LED 热和辐射耦合 | 适合借鉴模型组合、作物过程和能源通量；不要把默认参数当成本地参数 |
| [Development of a Building Energy Simulation Model for Control of Multi-Span Greenhouse Microclimate, 2020, DOI:10.3390/agronomy10091236](https://doi.org/10.3390/agronomy10091236) | 多跨温室热模型；比较热幕、自然通风和加热控制；有实测验证 | 适合借鉴屏幕/通风/加热在年度能耗模型中的接口 |
| [Energy performance and climate control in mechanically ventilated greenhouses, 2021, DOI:10.1016/j.apenergy.2021.116583](https://www.sciencedirect.com/science/article/pii/S0306261921001288) | 动态热湿—作物模型、机械通风、变速风机、长期验证 | 适合借鉴风机动作到显热/潜热负荷的建模，但属于机械通风场景 |

## 四、当前应该暂缓作为主证据的文献

以下研究仍然有参考价值，但不应与玻璃温室核心文献混在一起：

- 中国日光温室的上下风口 CFD/能量平衡模型：结构和围护边界与 Venlo 玻璃温室不同。
- 塑料温室和 tunnel greenhouse：覆盖材料、透光率、热容、气密性和结构通风特征不同。
- screenhouse：网状围护结构的空气交换机制不同。
- 纯仿真的 MIMO 解耦、MPC、强化学习论文：可以借鉴控制接口或辨识方法，但不能作为动作物理响应已经被实测确认的证据。

## 五、针对你们工作的推荐借鉴路线

1. 以 [Boulard 1999](https://www.sciencedirect.com/science/article/pii/S0168192399000416) 和 [Kittas 1995](https://ir.lib.uth.gr/xmlui/handle/11615/29472) 建立玻璃温室开窗—通风率—温湿度响应的基础层。
2. 以 [Boulard 1996](https://www.actahort.org/books/406/406_4.htm) 和 [1995 PRBS 辨识](https://www.sciencedirect.com/science/article/pii/S0021863485710931) 设计动作辨识与参数估计方法。
3. 以 [热幕研究](https://www.sciencedirect.com/science/article/pii/S0021863486000038)、[2008 年热幕—周期加热研究](https://www.sciencedirect.com/science/article/pii/S1537511008003012) 和 [2024 年热幕位置 NARX](https://www.agroengineering.org/jae/article/view/1563) 建立帘幕的热、辐射、水汽和位置动态。
4. 以 [Sourisseau 2026](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0340619) 和 [Greenhouses Modelica Library](https://github.com/queraltab/Greenhouses-Library) 借鉴多区组件和 typed flow/守恒接口。
5. 最后再参考 2024 逆解耦论文，将已经得到的物理动作响应模型用于控制层，而不是用控制器解耦结果替代物理动作模型。

## 六、采用前必须做的本地核验

- 玻璃覆盖类型、通风窗几何、屏幕材料和安装位置是否与本地温室一致；
- 文献中的动作是设定值、控制器输出，还是实际开度/功率/流量；
- 通风率是否包含泄漏、风压、热压和防虫网压降；
- 热幕是否改变了空间分区、辐射边界和跨幕水汽传递；
- 传感器位置、采样周期和观测延迟是否可比；
- 参数是否来自本地辨识，还是仅为文献/默认值；
- 是否存在独立天气、时段和分区 hold-out 验证；
- 开源代码的许可证是否允许进入本地核心实现。

这些来源可以确认“有研究可借鉴”，但不能自动证明其参数或结构适用于你们的玻璃温室；最终采用仍需通过本地单位、守恒、动作回放和独立验证测试。
