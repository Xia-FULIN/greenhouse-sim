# AGC V2 B3 集成作物收获边界审计（2026-10-02）

机器结果：[集成审计 r2](../results/v2_b3_integrated_crop_boundary_audit_20261002_r2.json)  
方程参考：[固定 GreenLight 参数交叉核对 r4](../knowledge_base/parameter_evidence/v2_vanthoor_numeric_reference_crosswalk_20261002_r4.json)  
复跑入口：`uv run python experiments/run_v2_b3_integrated_crop_boundary_audit.py --output <new-result-path>`

## 本次修正

固定 GreenLight commit `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 的定义为：

```text
smoothHar(processVar, cutOff, smooth, maxRate)
= maxRate / (1 + exp(-(processVar-cutOff)*2*log(100)/smooth))
mcLeafHar = smoothHar(cLeaf, cLeafMax, 1e4, 1e5)
```

因此叶片平滑宽度是 `1e4 mg CH2O m-2`，最大采收率是 `1e5 mg CH2O m-2 s-1`。本地旧实现把平滑宽度误写成 `1e5`；现已增加单独登记的 `leaf_harvest_smooth_mg_m2`，默认引用值为 `1e4`。该值是固定参考模型数值，不是 AGC 校准值。

## 结果

- 参考平滑模式的 0.25、0.5、1、2、5 秒子步长均完成 3600 秒合成运行；原先记录的 1198 秒负叶碳库失败不再复现。
- 0.5 秒模式终值：叶碳库 `4711.7041 mg m-2`、LAI `0.1253313`；叶片收获积分约 `1.83e-35 mg CH2O m-2`。该极小收获量与叶碳库远低于 `cLeafMax` 的阈值机制一致，不能误读为显著叶片收获响应。
- 0.25–5 秒步长的叶碳库终值约为 `4711.7036–4711.7146 mg m-2`，冠层温度约为 `18.9253–18.9942 °C`。这表明该合成场景下这些终值对本次步长范围较稳定；不能推出所有状态、天气或 AGC 回放均已收敛。
- 库存限幅候选在 0.5、1 秒场景也完成且没有叶池塌陷；它仍是额外的本地边界策略，不是 GreenLight 方程。

## 证据边界与状态

这是基于合成天气、固定 GreenLight 作物初值先验和当前多节点候选链的数值/方程核对。没有证明叶片修剪管理、作物参数、隐藏状态或 AGC 预测性能；也没有完成全 B3 的热湿—作物网络闭合验收。旧的 2026-09-17 结果保持原样，作为修正前历史记录，不应再引用为当前源码行为。

本地模型继续标记 `experimental`，`promotion_status=hold`；候选开关与 V1 默认路径不变。
