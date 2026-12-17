# AGC B0 当前工作区快照 r2

日期：2026-09-30  
机器清单：[agc_b0_current_snapshot_20260930_r2.json](../results/agc_b0_current_snapshot_20260930_r2.json)

## 本次更新

- 从 r1 当前快照派生，没有覆盖冻结 V1 基线或既有快照。
- 当前运行、实验、工具和测试源文件共 695 个；24 个发布数据文件与 `docs/data_manifest.json` 全部匹配。
- 完整 pytest：889 项通过，742.51 秒；本次全量工程回归不代表预测验收。
- B7 多起点运行器新增逐 episode checkpoint、来源/配置指纹校验、原子写盘和匹配输入下的续跑；新增模拟中断恢复集成测试。
- 六团队×四起点的真实数据批次曾以无检查点版本运行超过 100 分钟后停止。该批次未完成，没有生成真实数据多起点结果或报告；不可据此声称多起点预测验证通过。

## 验收边界

24/24 数据哈希和参考知识库校验（`VERIFY OK`）是数据完整性与来源检查，不证明物理模型精度。B7 正式预测验收仍为 `not_passed`；B5 参数验证未通过、B6 仍为研究候选，因此 B8 预测控制继续由当前权威状态门禁拒绝。模型保持 `experimental`，晋级保持 `hold`。

## 重现

```powershell
py -3.11 -m pytest -q
py -3.11 -m pytest tests/test_v2_b7_multi_origin_free_run_screen.py -q
```

完整多起点回放可用新 checkpoint 运行；若进程中断，必须以相同代码、来源数据和配置传入 `--resume`。源指纹不匹配时，运行器会 fail closed，不复用旧 episode。
