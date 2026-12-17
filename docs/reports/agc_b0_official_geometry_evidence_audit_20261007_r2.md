# B0 官方几何证据复核：通风结构、网孔与图纸边界

## 核实结果

两版官方文档均记载隔间屋顶设迎风和背风通风口，并说明通风口装有网孔尺寸为 0.40 × 0.45 mm 的防虫网。该网孔尺寸不是孔隙率或压降系数，不能据此计算通风流量。图纸经 350 dpi 视觉复核后，仍无法将小型结构标注可靠归属为通风净开口尺寸，因此有效开口面积和流量系数继续保持未知。

主文档 v20240614_2 和对照版 v20240628 的 PDF 第 5 页（印刷页 4）图 3 文字并非完全相同：对照版新增“evaluation field (50 pots)”以及蓝色相机标记；主文档只有评价区域绿框说明。该补充不能推导整舱植物总数、评价区精确面积或温室有效面积。

## 事实与来源

- 隔间平面：9.6 m × 10 m = 96 m²；三张桌每张 1.62 m × 6.12 m；正文桌高 0.8 m（两版 PDF 第 4 页，印刷页 3）。
- 檐口以下高度：图示 4.130 m；乘总平面面积可得 396.48 m³ 的檐口以下几何体积，不代表带屋脊的完整体积或有效混合体积。
- 两版官方正文均记录屋顶迎风/背风通风口及 0.40 × 0.45 mm 网孔；图纸视觉检查未找到可明确归属到通风净开口的面积、角度或行程标注。防虫网压降系数、覆盖/幕布有效面积及管道数量/直径/长度仍未知。

## 审计记录

更正前事实：`documented_facts.table_height_m = 0.90 m`；更正后 `0.80 m`。原因：Both official PDF body texts on physical page 4 (printed page 3) state 0.8 m; page 5 drawing gives no conflicting table-height dimension.

对照版独有图注：Within the green box the evaluation field (50 pots). In blue the camera.

图纸复核结论：只确认屋顶通风结构存在；不从未标明归属的小尺寸或示意图比例推算有效开口。网孔宽度不能替代网阻/压降参数。

机器结果：[JSON](docs/results/agc_b0_official_geometry_evidence_audit_20261007_r2.json)。源 PDF SHA-256：主文档 `785423fbe8b1244a00af56b362461dcdbd621c87567b0c9847b5731e323e1ebf`；对照版 `d887bc419761579d59f76192c5282dfad5833afd01fd8162d929c7d9c93bf9c7`。

模型仍为 `experimental`，`promotion_status=hold`。
