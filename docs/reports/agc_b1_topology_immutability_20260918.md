# B1 拓扑配置不可变性补强

日期：2026-09-18  
范围：`ControlVolumeTopology` 的输入所有权与运行期配置稳定性。  
状态：`engineering_contract_hardened; B1_acceptance_open`  
模型状态：`experimental / hold`

## 发现

`ControlVolumeTopology` 是 frozen dataclass，但 `thermal_capacities_j_m2_k` 是外部传入的 Mapping，节点集合字段也可传入列表。仅冻结 dataclass 属性并不冻结这些嵌套对象：构造后调用方仍可修改原始字典/列表，从而改变已验证拓扑的容量或节点成员关系。该路径尤其影响直接使用 `CentralConservationSolver` 的调用者；仅依赖 `V2RuntimeConfig` 中的额外复制不足以保护公开拓扑对象的整体契约。

## 修改

- `ControlVolumeTopology.__post_init__` 现在将热容量映射复制为只读映射，并将空气、其他内部、边界及表面水节点字段复制为 tuple。
- 复制后仍由现有拓扑验证逻辑校验节点命名、重叠、容量和必需主空气节点。
- 新测试在构造后改写调用方原始字典/列表，并尝试直接修改拓扑映射；拓扑保持初始值，直接映射写入被拒绝。
- 不改变任何热质方程、积分公式、参数、V1 默认路径或候选晋级标记。

## 验证与边界

定向命令：`python -m pytest tests/test_v2_conservation_kernel.py tests/test_v2_runtime_and_snapshot.py tests/test_v2_config_and_v1_adapter.py -q`，57 项通过。全仓 `python -m pytest -q`，477 项通过（188.99 s）。这些是软件/算例回归，不是 AGC 预测验证。

对 2026-09-17 冻结清单做了只读复核：数据清单中的 24/24 数据文件 SHA-256 匹配；当前可访问的比较版官方 PDF 及其他 7 项保护文件中，6 项与冻结清单匹配，唯一不匹配仍是既已登记的 `schema_map.json`；清单引用的主版 PDF 路径当前不可访问，因此不能在本轮重新核验该文件哈希。冻结清单未被重写。固定参考归档校验 `VERIFY OK`。

这修复了拓扑对象在构造后受外部别名影响的配置可变性问题；不证明拓扑内容已完整覆盖 AGC 温室，也不证明参数来源注册、物理方程、预测性能或 B1 验收门槛已经完成。原始数据、官方文档和历史结果未被此改动触及。模型继续保持 `experimental / hold`。
