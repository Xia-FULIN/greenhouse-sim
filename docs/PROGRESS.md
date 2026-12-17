# V2-R 进度

## 已完成

- 已读取并采用 V2-R Goal 的范围、冻结规则、比较模式和晋级条件。
- 已确认工作区没有可用 Git 提交；不能声称可通过 Git 恢复历史版本。
- 已建立实际内容基线快照：`docs/results/v2r/runs/baseline_20260913/`。
- 已新增独立短窗回放入口 `experiments/run_v2r_baseline_short_replay.py`，输出必须写入 V2-R 独立目录。
- 已冻结 V2-R 实验协议 `docs/design/agc_greenhouse_v2r_protocol.md`。
- 已实际重跑短窗基线：`trigger`、`tomatonuts` 各 300 个观测点，298 个有效回放步，结果见 `docs/results/v2r/runs/baseline_20260913/baseline_short_replay.json`。
- 已记录解释器、命令、参数入口、关键文件哈希和实际内容快照，见同目录 `baseline_manifest.json`。
- 已完成第一轮数据语义审计：六个 CSV 的文件级隔间映射、时间、关键字段覆盖和类型区分已固化；故意构造的无时区、缺少 time、非法数值输入均被拒绝，结果见 `docs/results/v2r/data_semantics_audit.json`。
- 已完成默认物理调用链核对：命令驱动路径由执行器动态进入 `update_climate_state`，每个 300 秒外部步长使用 30 秒内部子步；观测输出和 typed-flux 路径均被识别为显式实验/边界路径，结果见 `docs/results/v2r/physical_path_audit.json`。
- 已执行 V2-R 独立数值物理验证：库存保持、恒定热输入、通风趋近、CO₂质量注入、根区灌溉、动作裁剪、加热速率/延迟、屏幕光热方向、LED 延迟与能量分账、作物光响应、子步敏感性和极端输入有限性共 13/13 通过，结果见 `docs/results/v2r/runs/baseline_20260913/physical_validation.json`。
- 已实现并运行统一 A/B/C/D 六隔间短窗比较入口 `experiments/run_v2r_fair_modes.py`；四种模式覆盖全部六个隔间，每个隔间均有 298 个有效评分步，并使用相同天气、初始化、300 秒步长、缺口规则和结果字段，见 `docs/results/v2r/runs/baseline_20260913/fair_modes_short.json`。
- 公平比较现已按 5 分钟、1 小时和 24 小时三个预测时长分别报告指标；A 与 B/C/D 使用同一 horizon 字段，避免只看短期或全窗平均误判长期漂移。
- A/B/D 的短窗命令/边界响应量级相近；C 的校正后误差明显下降，但已标为状态估计诊断，不作为预测或模型晋级证据。
- 已执行一轮单因素有效空气体积结构筛选，并在起始窗口与后 30% 窗口分别运行；后段较大体积改善 RH 但恶化部分温度，未满足无退化晋级条件，结果见 `docs/results/v2r/runs/baseline_20260913/structure_screen_short.json` 和 `structure_screen_late_short.json`。
- 已完成一轮带硬样本上限的六折共享参数迁移资格检查：每个留出隔间均未参与参数选择，训练使用其余五个隔间的限定前段，留出评估为连续观测输出回放；结果见 `migration_qualification_capped.json`。短窗中不同隔间仍有明显温度漂移差异，且该数据已被历史分析查看，因此结论是“划分隔离得到验证、全新独立迁移未得到证明”。
- 已形成 V2-R 默认提升决策：保持当前 V1 兼容默认路径，所有结构候选不晋级；决策依据见 `docs/results/v2r/promotion_decision.json`。
- 交付完整性检查通过：5 个 V2-R 新实验入口编译通过，V2-R 结果 JSON 可解析，历史 V1/V2-B 关键结果文件仍存在且未覆盖。
- 修正快照测试发现范围后，项目配置解释器中的完整测试套件通过：168 passed；该结果是工程回归测试，不等同于现场预测验证。
- 已在综合报告中加入独立复核最小操作单，固定物理验证、六隔间 A/B/C/D 比较、六折迁移复跑、测试和复核判定点；执行方不得将自身复跑称为独立验收。

## 当前证据

- 旧 V2-B 正式门禁仍为 `hold`，模型晋级状态为 `experimental`。
- V2-B 合成微验证为 10/10，通过的是契约/守恒算例，不是现场预测验证。
- 当前 AGC 数据缺少逐记录观测可用/读取时间、CO₂实际质量流量、有效通风边界、根区真值、LAI、屏上空气证据等关键字段。

## 尚未完成

- 独立复核尚未完成，不能把当前内部审计视为第三方/未参与实现者验收。
- 需要新增具备逐记录边界时间、有效通风/CO₂流量、根区和冠层观测的数据，才能完成严格命令响应识别和模型晋级。

## 状态

- `execution_status = stage7_promotion_decision_complete_independent_review_pending`
- `independent_review_status = pending`
- `model_promotion_status = experimental / hold`
