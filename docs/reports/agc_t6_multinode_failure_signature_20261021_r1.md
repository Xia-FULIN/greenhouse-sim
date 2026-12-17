# T6 多节点候选顶部空气失败签名 r1

## 结果

在相同 60 个固定窗口和固定参数下，5 秒步长的 M4 有 5 个失败，全部是 `top_air` 相对湿度越过 105% 数值边界；30 秒步长有 25 个失败，其中 15 个是水/CO₂库存正性边界，10 个是相对湿度边界。细步长消除了库存正性错误，但没有消除 RH 失败。

| 5 秒步长的 RH 失败型态 | 数量 | 可直接观测到的诊断 |
|---|---:|---|
| 顶部空气显著降温且净水通量向外 | 3 | RH 超过边界时总水通量仍为负；仅此相关性不能判定热/湿通量的真实错误来源 |
| 温度几乎不变，贴近 105% 上限 | 2 | 温度变化不足 0.1°C、净水通量接近零，RH 仍略超限 |

## 解释限制

- At 5 s, all five retained M4 failures are top_air relative-humidity boundary failures; the run diagnostics show RH exceeds the 105% numerical boundary even though three cases have rapid top-air cooling with net water flux outward.
- Two remaining failures are near-isothermal at approximately the 105% cap with near-zero net water flux; their cause is not identified by these diagnostics.
- At 30 s, 15/25 failures are water/CO2 inventory-positivity boundary errors and 10/25 are RH boundary errors. Reducing the step from 30 s to 5 s removes the recorded inventory failures but leaves all five RH failures.
- These are numerical and coupled-state diagnostics from retrospective conditional replay. They do not establish hidden top-air humidity as observed truth, prove condensation physics, or identify a unique causal source. Do not cure by clipping RH, changing condensation coefficients, or per-window retuning.

逐窗温度、湿度比、饱和湿度比及热/水通量贡献见机器结果。下一步应检查顶部空气控制体初始化、通风/幕间换气和热流是否在同一分母/基准面积下闭合，再用无削顶的单步通量核对；不能用 RH clipping 或调高凝结系数掩盖误差。
