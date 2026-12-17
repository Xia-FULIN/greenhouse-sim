# 温室模型参考知识库

本目录是本地 AGC 温室模型的参考与审查层，不是第三方代码的合并目录。

## 优先级

1. `agc-local`：官方比赛文档、字段定义、实测数据和本地验证结果。
2. GreenLight 与 Greenhouses-Library：物理模型、组件边界和方程组织参考。
3. GreenLight-Gym2：控制接口、观测、奖励和基准实验参考；受 AGPL 隔离边界约束。
4. GreenLightPlus：几何、EnergyPlus 和 RL 集成观察对象；受 GPL 隔离边界约束。
5. Modelica Buildings / IBPSA：组件化物理建模、连接器和基础库设计参考。
6. BOPTEST：控制点、观测、执行回执、时间推进和标准化测试参考。
7. FMI：模型边界、变量元数据、状态交换和跨模块时间推进参考；当前只观察，不强制引入 FMU。
8. Priva、Hoogendoorn：只用于公开需求和系统集成证据，不推断私有算法。

## 文件布局

- `source_registry.yaml`：来源、固定版本、许可证、用途边界和入口。
- `capability_matrix.csv`：来源与子系统能力矩阵。
- `cards/`：来源卡和子系统能力卡。
- `decisions/`：采用、改造、拒绝或暂缓的决策记录。
- `validation/`：快照、验证结果和上游差异报告。
- `indexes/`：可扩展的检索索引。

注册表使用 JSON-compatible YAML，便于在没有额外 YAML 依赖时进行确定性校验。完整第三方镜像位于项目外的 `C:/Users/kyle/greenhouse-reference-archive`，不进入项目 Git。

使用 `python tools/reference_kb.py search|verify|refresh` 进行检索、完整性校验和只读上游检查。`refresh` 不会自动改写固定版本或知识卡。

新增的三个项目及 FMI 规范的完整代码/规范档案位于：

- `C:/Users/kyle/greenhouse-reference-archive/modelica-buildings`
- `C:/Users/kyle/greenhouse-reference-archive/ibpsa-modelica`
- `C:/Users/kyle/greenhouse-reference-archive/boptest`
- `C:/Users/kyle/greenhouse-reference-archive/fmi-standard`

其中前三个是固定 commit 的完整工作树快照，但 Git 历史为 shallow clone；FMI 档案保留完整 Git 历史。知识库不会自动将这些代码复制进本地模型核心。
