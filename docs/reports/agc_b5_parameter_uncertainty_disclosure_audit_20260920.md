# B5 参数不确定性披露审计

本审计只检查当前参数注册表的边界和证据披露，不进行拟合，也不把先验范围当成后验分布。

当前共登记 78 个参数：78 个都有单位、作用域、来源、证据说明和显式上下界；其中 72 个仍是 `placeholder`，6 个是 `data_initialized`，没有参数被标记为 `calibrated`。这说明当前模型具备可审计的有界先验，但尚未形成经独立留出验证的参数后验。

结果不能证明参数可辨识、因果延迟、跨条件泛化或预测性能。模型保持 `experimental`，`promotion_status=hold`。

机器结果：[agc_b5_parameter_uncertainty_disclosure_audit_20260920.json](../results/agc_b5_parameter_uncertainty_disclosure_audit_20260920.json)
