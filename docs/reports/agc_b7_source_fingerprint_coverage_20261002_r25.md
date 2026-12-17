# B7 运行源码指纹覆盖审计

- 运行指纹：`f285081bc46fe64c1195dc3bd9a31a916028678952a32db656e6454f4772170a`
- 检查点 SHA-256：`c155d92f116f1cf44ab39a3aa60180354d5087329f5ef6beb25e36b2677d7593`
- 已声明 Python 源文件：107 个
- AST 保守本地导入闭包：107 个
- 闭包中未列入检查点哈希：0 个（需逐个确认，包含静态过量项）
- 已登记文件与当前工作区哈希不一致/缺失：0 个

## 已确认遗漏

已哈希的 `greenhouse_digital_twin/core/v2_runtime.py` 导入 `audit/v2_run_closure.py` 并调用它生成闭合审计指纹；该审计模块未在当前检查点的源哈希清单中。B7 pilot 还直接导入多个没有登记哈希的通量、执行器、控制器和传感器实现，包括 `composite_flux.py`、`hydronic_pipe.py`、`multinode_thermal.py`、`climate_computer.py` 和 `v2_sensor_model.py`。这构成明确的复现实验来源覆盖缺口；不能仅凭这项审计声称本轮数值已经因此改变。

## 静态闭包未登记文件

AST 导入追踪会保守纳入包初始化文件、重导出和可选模块，因此下列完整集合是待核验候选，不等同于实际运行时加载模块清单：


## 对当前运行的限制

当前 B7 检查点使用固定 `run_fingerprint` 和 `--resume`。现在修改其 `SOURCE_PATHS` 会改变指纹、破坏严格续跑匹配，因此本次只补来源审计，不改运行合同或现行进程。完成当前运行后，下一次 B7 运行应纳入审计后的源依赖清单（或完整源码快照摘要），并用测试保证活动导入实现均可追溯。动态导入仍需单独审查。

机器结果：[agc_b7_source_fingerprint_coverage_20261002_r25.json](../results/agc_b7_source_fingerprint_coverage_20261002_r25.json)
