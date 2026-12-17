# AGC 玻璃温室 B0/B1 证据刷新 r3

日期：2026-10-01  
状态：B0 `partial`；B1 `acceptance_open`；模型 `experimental`；晋级 `hold`。

## 新增的回归证据

- 全仓测试：`uv run --with pytest --with tzdata --with openpyxl python -m pytest -q`，`976 passed in 604.69s`。结果及其边界见[当前工作区快照 r59](agc_b0_current_snapshot_20261001_r59.md)。
- 发布数据完整性：24 项文件均与既有 `docs/data_manifest.json` 哈希匹配。
- B8 捕获后门禁/捕获器回归，以及 V1 当前回放溯源测试：`14 passed`；参考登记库校验：`VERIFY OK`。当前权威捕获为[B8 r78](agc_b8_authoritative_gate_inputs_20261001_r78.md)，指向 B0 r59，`ready=false`。

## 解释与未关闭项

全仓回归通过说明所覆盖的工程测试通过，不代表模型预测性能、参数可辨识性、真实执行器因果响应或控制收益得到验证。B0 仍有字段语义/权限、时间可用性、来源与回退信息及官方文档冲突待处理；B1 仍需完成目标配置覆盖、所有节点初值/容量证据、动作覆盖、长时与步长稳定性、快照分段一致性及同边界 V1/V2 差异分解。

因此，本刷新不改变 V1 默认对照、不修改发布数据，不将候选方程或隐藏状态晋级；正式预测验收仍未通过。
