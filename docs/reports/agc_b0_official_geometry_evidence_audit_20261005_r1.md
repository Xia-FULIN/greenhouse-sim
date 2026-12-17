# B0 官方几何证据复核：桌高更正与版本图注差异

## 核实结果

两版官方文档的正文均记载桌面尺寸为 1.62 m × 6.12 m、**高 0.8 m**。原 2026-09-20 审计将桌高记录为 0.90 m，属于审计转录错误；原 JSON 保留未覆盖，本次结果明确更正为 0.80 m。对应高度并未作为运行时参数新增。

主文档 v20240614_2 和对照版 v20240628 的 PDF 第 5 页（印刷页 4）图 3 文字并非完全相同：对照版新增“evaluation field (50 pots)”以及蓝色相机标记；主文档只有评价区域绿框说明。该补充不能推导整舱植物总数、评价区精确面积或温室有效面积。

## 事实与来源

- 隔间平面：9.6 m × 10 m = 96 m²；三张桌每张 1.62 m × 6.12 m；正文桌高 0.8 m（两版 PDF 第 4 页，印刷页 3）。
- 檐口以下高度：图示 4.130 m；乘总平面面积可得 396.48 m³ 的檐口以下几何体积，不代表带屋脊的完整体积或有效混合体积。
- 仍未找到有效迎风/背风窗面积、窗开度几何、流量系数、防虫网压降系数、覆盖/幕布有效面积及管道数量/直径/长度。此更正不关闭共享通风或换热校准缺口。

## 审计记录

更正前事实：`documented_facts.table_height_m = 0.90 m`；更正后 `0.80 m`。原因：Both official PDF body texts on physical page 4 (printed page 3) state 0.8 m; page 5 drawing gives no conflicting table-height dimension.

对照版独有图注：Within the green box the evaluation field (50 pots). In blue the camera.

机器结果：[JSON](docs/results/agc_b0_official_geometry_evidence_audit_20261005_r1.json)。源 PDF SHA-256：主文档 `785423fbe8b1244a00af56b362461dcdbd621c87567b0c9847b5731e323e1ebf`；对照版 `d887bc419761579d59f76192c5282dfad5833afd01fd8162d929c7d9c93bf9c7`。

模型仍为 `experimental`，`promotion_status=hold`。
