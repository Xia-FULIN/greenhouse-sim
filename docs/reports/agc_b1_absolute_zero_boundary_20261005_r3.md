# B1 绝对零度状态边界复核 r3

日期：2026-10-05  
状态：当前 V2 中央求解器与运行器边界通过源文件指纹及定向回归测试复核。

## 结果

- 初态空气及其他热节点、已知管温/兼容储热温度均检查 `T_C > -273.15`。
- 积分后的热节点若触及或低于绝对零度，抛出包含节点、更新前后温度、热通量、热容量和步长的边界错误；不静默裁剪。
- V2 运行器先执行状态预检；非法初态不会调用执行器步进器或通量生成器。
- 定向测试：`74 passed in 0.57s`。

## 结论边界

该结果关闭一个数值可行性缺口，不证明完整 B1 拓扑、方程充分性、AGC 参数校准、预测性能或模型晋级。
V1 未修改；全局模型状态仍为 `experimental / hold`。

## 指纹来源

- `greenhouse_digital_twin/data/physical_state.py`: `cc9052737a481048be42a7cf77f16b7eac57d1cb0bba62456a0bf51570620d86`
- `greenhouse_digital_twin/climate/conservation_solver.py`: `152a34db9c15969866b755948926db2a13cc969a7d87da660e6e87c8e7b11c35`
- `greenhouse_digital_twin/audit/v2_run_closure.py`: `af0c1322a2102d8cd5cec46f8d8e474e62449da28c5f1027908c9974f9801880`
- `greenhouse_digital_twin/core/v2_runtime.py`: `75cb50c40e03acc9599927de84301a3cbf8afb4eca809104ffa62e4db15f0554`
- `tests/test_v2_runtime_and_snapshot.py`: `05c232a46c8f647476e878a9d5ed349b43e8e53d8abf50ff3458b9e447b484f9`
- `tests/test_v2_conservation_kernel.py`: `c9a25c446c1cad64f7f8a58c9f2ea52f59c94f294d9d5e18cc7d645937b2c0f4`
- `experiments/audit_b1_absolute_zero_boundary.py`: `9ede42c37684062f897550af6a193a62a6d6f97dd5154d1ce1e232740e614e2c`
