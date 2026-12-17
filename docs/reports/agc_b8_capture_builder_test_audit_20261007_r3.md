# B8 捕获器全量测试审计 r3

记录时间：2026-10-07 14:38:24 UTC  
命令：`uv run python -m pytest -q --tb=short tests/test_b8_capture_builder.py`

## 结果

| 通过 | 失败 | 预期拒绝 | 跳过 | 总数 |
|---:|---:|---:|---:|---:|
| 94 | 0 | 20 | 0 | 114 |

20 个历史 B1 数值记录的来源签名已过期或不完整。相应回归检查现在明确要求注册器以 `RuntimeError` 拒绝接纳；它们使用严格 `xfail`，因此任何意外接纳会成为 XPASS 并使套件失败。非预期错误仍会作为真正测试失败报告。

这次测试整理没有改动物理模型或放宽来源校验。要让相应证据可接纳，必须在当前源版本下重新运行数值实验，或按规则明确归档旧记录。完整预期拒绝测试名称见 JSON 结果。

## 证据边界

- `model_status=experimental`
- `promotion_status=hold`
- `predictive_validation=not_passed`
- 工程测试结果不是 AGC 预测性能验证。
