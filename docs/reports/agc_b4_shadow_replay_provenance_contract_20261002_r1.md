# B4 Shadow Replay 来源指纹合同 r1

日期：2026-10-02。目标是让后续候选控制器 shadow replay 的结果可绑定到实际输入与代码版本，不改变控制方程、设定值、延迟情景或模型晋级状态。

## 实现合同

- replay 结果新增 `run_provenance`：运行起止 UTC 时间、Python 版本、哈希范围说明，以及运行前/运行后的 SHA-256 映射。
- 源码范围包含 replay 入口文件和 `greenhouse_digital_twin` 下的全部 Python 源文件；这是保守范围，不声称等同于运行时实际导入追踪。
- 数据范围包含所选团队 CSV、`weather.csv` 和 `docs/data_manifest.json`。
- 运行前后指纹不同时，将设置 `source_changed_during_run=true` 并列出变更文件；该结果应被视为来源不稳定，不能静默归因于单一源码版本。
- 延迟仍是 0/5/10/20/30 分钟显式情景；天气仍为时间戳对齐的实测天气。该回放不推进物理状态、不含执行器动态，不识别命令响应或 Priva 内部实现。

## 验证与边界

`tests/test_v2_agc_shadow_controller_replay.py` 与 B4 气候计算机/闭环测试：**52 passed in 3.57s**。新增测试使用替身决策函数验证来源范围、哈希稳定和输出字段；不是完整六队 replay，也不构成控制行为或预测验证。

在此代码变更前启动的 Reference 长回放不会包含该新指纹字段。必须以其实际启动版本和既有证据边界评估，不能事后声称该运行已被新合同覆盖。下一次从当前代码启动的完整 replay 才可验证实际输出是否含该指纹、前后哈希是否一致。

状态保持：`model_status=experimental`，`promotion_status=hold`；B4 的 AGC 命令—回读和独立响应留出仍开放。
