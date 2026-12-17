# B7 Mugrow 固定配置：实测执行器回放 vs 自由运行配对审计

状态：`paired_comparison_blocked_by_unobserved_actuator_boundary`。自由运行臂完成，但实测输出回放臂未完成；本结果不是模型误差比较。

窗口：2024-09-11T05:50:00+00:00 至 2024-09-11T06:05:00+00:00；请求 3 个五分钟间隔；回放臂在第 1 个间隔失败。

失败：`FluxContractError: flux component 'candidate_hydronic_pipe' failed: hydronic pipe candidate requires one realized heating_valve_position_pct output`。

## 为什么不补一个阀位

当前管路候选以 `heating_valve_position_pct` 驱动供热，但 AGC 发布字段只有管温及其与室温公式派生的供热能耗代理；没有独立阀位输出。由 setpoint/VIP 推阀位、把缺失阀位设为零，或从派生热量反推阀位，都会把未观测控制/设备关系伪装成回放实测。故按失败关闭原则中止，不计算配对误差。

另外，候选 CO₂执行器请求不能由发布的 `co2_actuation_state` 唯一还原；本次仅在回放臂改用逐行剂量并明确写入区间边界及 100% 保留率情景。雾化没有实测输出，回放臂显式用零值情景，不称为现场零雾化。即使解决加热阀位缺口，CO₂边界仍是跨臂不同的表达，不能将差值归因于某个单一动作。

## 复杂度裁决

不继续用先验阀位完成此配对，不拟合供热阀位或 CO₂执行器关系。保留已有实测供热代理回放与候选自由运行结果为不同问题的证据；本次配对标记为不可比。若研究目标限定为现有数据支持的历史物理回放，采用能直接读入发布边界的较简洁路径；闭环控制器响应验证在当前字段下停止，保持 `experimental / hold`。

机器结果：`docs/results/agc_b7_mugrow_fixed_config_replay_vs_free_run_20261020_r1.json`。源脚本 SHA-256：`bbd77b3b3c674bc069211a2e42cf26cc5efa5e74033f8cd199ff8f1c2907d2e5`。团队 CSV SHA-256：`ef49f8065f5220e31e6697f467ca985b6c938c72c4a5ee2d533beb274ee4598d`。
