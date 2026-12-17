# AGC B4：灌溉候选调度时钟审计

日期：2026-09-29  
状态：候选代理时钟语义已修正；仍为 `experimental` / `promotion_status=hold`

## 工程问题

在控制器读取时刻已推进、但天气扰动样本仍为旧时间戳时，灌溉间隔是否仍按候选控制器的决策时钟正确计时？

## 证据与判断

- **本地代码事实（修正前）：** `RuleBasedController` 使用 `weather.timestamp` 与上次灌溉时间比较；`V2ClimateComputerSurrogate.decide` 同时拥有显式 `controller_read_time`，且允许已发生但时间较旧的扰动进入当前决策。
- **时间语义判断：** 控制器周期/命令调度是离散的决策事件，天气时间戳表示扰动样本的有效时间；二者可不同。将灌溉计时绑定到旧天气样本会推迟已到期的候选事件。
- **证据边界：** AGC 当前字段不能证明 Priva 的真实灌溉定时状态机、计划触发语义或现场命令时刻。该修正只保证本地透明代理使用其显式控制读取时钟，不代表复原现场算法。

## 修改

- `RuleBasedController.compute` 增加可选、带时区的 `control_time`。
- V2 气候计算机代理将 `controller_read_time` 传给灌溉调度器；直接使用该规则控制器的旧调用不传此值时，仍沿用 `weather.timestamp`，保持旧路径语义。
- 控制器配置清单记录灌溉调度时钟策略，便于运行配置审计。
- 新增回归：首个事件发生后，天气样本时间保持不变，但控制器读取时刻前进到 30 分钟；到期灌溉事件仍按候选时钟触发。

## 验证

```text
python -m pytest -q tests/test_v2_climate_computer_surrogate.py tests/test_v2_closed_loop_runtime.py tests/test_v2_agc_shadow_controller_replay.py
38 passed
```

测试只验证控制器时间语义与历史调用兼容，不验证 AGC 灌溉控制性能、设备响应、灌溉水量或作物收益。晋级状态不变。
