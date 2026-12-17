# B0–B8 完成证据清单审计 r185

本次审计读取 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r281.json`，并确认本轮修改后的完整测试套件结果。

- 全仓测试：`uv run --with pytest python -m pytest -q`，**1,385 passed，0 failed，812.31 秒**。
- B8：B7 检查点 24/24；`ready=false`；模型状态 `experimental`；晋级状态 `hold`。
- 缺失批次：0；缺失证据文件：0；不可解析 JSON：0。
- 九个批次仍有开放事项；正式预测验收仍为 `not_passed`；完成证明为 `false`。
- 4TU DOI 记录级 CC BY 4.0 元数据与文件清单已登记；Timeseries ZIP 和发布版 README 在 r9 有界下载时返回 HTTP 503。归档成员、文件级许可和再分发授权仍未核实，大型 Canopy Camera 归档未请求。
- 全套测试通过只证明当前代码回归状态；本轮没有新增独立留出、现场观测或预测性能证据，也没有晋级任何模型。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r185.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r185.json)
