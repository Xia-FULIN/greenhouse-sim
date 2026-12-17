# B1 绝对零度状态边界复核 r5

日期：2026-10-05  
状态：当前 V2 中央求解器与运行器边界通过源文件指纹及定向回归测试复核。

## 结果

- 初态空气及其他热节点、已知管温/兼容储热温度均检查 `T_C > -273.15`。
- 积分后的热节点若触及或低于绝对零度，抛出包含节点、更新前后温度、热通量、热容量和步长的边界错误；不静默裁剪。
- V2 运行器先执行状态预检；非法初态不会调用执行器步进器或通量生成器。
- 定向测试：`81 passed in 0.68s`。

## 结论边界

该结果关闭一个数值可行性缺口，不证明完整 B1 拓扑、方程充分性、AGC 参数校准、预测性能或模型晋级。
V1 未修改；全局模型状态仍为 `experimental / hold`。

## 指纹来源

- `greenhouse_digital_twin/data/physical_state.py`: `cc9052737a481048be42a7cf77f16b7eac57d1cb0bba62456a0bf51570620d86`
- `greenhouse_digital_twin/climate/conservation_solver.py`: `c19a087473d7426fd0873c38afae8c118edd0db778b44b83a1a0c9d8175639d8`
- `greenhouse_digital_twin/audit/v2_run_closure.py`: `af0c1322a2102d8cd5cec46f8d8e474e62449da28c5f1027908c9974f9801880`
- `greenhouse_digital_twin/core/v2_runtime.py`: `07d76e6a3577ed2c9f340f21e0bbbca76cf69b50adaa7e68e39f460fdde2bde4`
- `tests/test_v2_runtime_and_snapshot.py`: `de7aabdc8a32b18a07c3b7c38c98b25cd70b86ef31d07b4e63a826f4541f572a`
- `tests/test_v2_conservation_kernel.py`: `2a9ccc110c4bc60611218b6ece6031e69ce8a92402e5cb521853f933965d269d`
- `experiments/audit_b1_absolute_zero_boundary.py`: `7478ef52c8e4f58d48b5cfe78d72c6d21d9379a5de8e66f151de76347fcbe923`
