# AGC V2 B3 集成作物碳库边界审查

日期：2026-09-17  
状态：`candidate/experimental`；晋级：`hold`  
机器结果：`docs/results/v2_b3_integrated_crop_boundary_audit_20260917_r2.json`  
可复跑入口：`experiments/run_v2_b3_integrated_crop_boundary_audit.py`

## 发现的问题

把集成链从原有 60 秒延长到 1 小时后，固定 GreenLight 参考 harvest 模式在 0.25、0.5、1、2 秒步长均于约 1198 秒触发 `crop carbohydrate pool crossed zero`；5 秒步长更早在 35 秒触发 CO₂库存非负保护。失败子步回放显示，叶碳库已降至约 `0.367–0.960 mg CH2O m-2`，参考叶片修剪速率仍约 `2.985 mg CH2O m-2 s-1`，按当步显式 Euler 更新会使叶库变负。热湿、通风、短波、蒸腾和作物过程均使用固定合成输入及显式 GreenLight 初态先验；这不证明同一状态会在 AGC 实际温室发生。

固定 GreenLight 表达式为 `smoothHar(cLeaf, cLeafMax, 1e4, 1e5)`。其 `smoothHar` 定义是以平滑宽度和最大速率近似阈值切换，阈值下并非严格零速率；因此本地所见首先是参考平滑 harvest 尾部与非负状态边界之间的已知结构冲突，不是本轮擅自归因于求解器错误。对应 pinned 方程位于 GreenLight 固定归档的 `crop_vanthoor_2011_chapter_9_simplified.json`。

## 显式边界候选对照

新增 `stock_limited_candidate` harvest 边界策略：保留并诊断参考平滑方程给出的请求速率，但把实际叶/果收获率限制在当步可用碳库（含同一步生长与维持变化）内。它不是 GreenLight 原方程，也不是事后把负状态裁成零；其实际速率、参考速率和是否限幅都进入通量诊断。原 `reference_smooth` 保持默认，故既有方程行为不被悄悄替换。

在同一合成 1 小时集成案例中，限幅候选的 0.5 和 1 秒步长均可完成且碳账本非负；但两者都在约 1200 秒把叶库降为零，最终 LAI 也是零。也就是说，库存可行性限制修复了数学越界，却没有解决生物学上不合理的快速全叶修剪；不能据此接受候选或宣称模型更真实。

## 参考与边界

GreenLight 用于确认被移植的 smooth-harvest 方程及其来源；Greenhouses Modelica Library 在此处只提供组件/热质端口和作物模块边界参考，没有相同的该碳库修剪方程，不能被当作第二个独立证据来为此 harvest 规则背书。AGC 目标文档/数据未提供可校准的逐时叶片修剪状态或实测叶库；官方作物是矮生番茄。因此对后续实现更合理的做法是把修剪开关、强度/阶段或不修剪情景作为待证候选，先核实本地作物管理和数据可观测性，而不是选一个能跑完的参数就提升模型。

验证：单元测试检查参考模式仍被中央求解器拒绝、库存可行候选显式限幅且碳收支闭合；集成长时段报告同时保留越界时刻和 LAI 塌缩结果。总体 B3 仍未通过；模型状态继续 `experimental`、晋级 `hold`。
