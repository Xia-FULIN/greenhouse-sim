# B0 AGC 数据集发布包与本地镜像范围审计 r1

## 结论

本地镜像包含 35 个非缓存文件；数据清单有 24 项，其中 24 项与本地文件匹配。
当前扫描未发现命名为 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT/CITATION 的文件；`Timeseries.zip`=absent, `Canopy_camera.zip`=absent。
因此，本次**没有检查到 WUR 发布的原始压缩包内部**的文件级许可或第三方材料，B0 再分发许可项继续开放。不要把本地离线模型说明书 ZIP 的审计误认为官方数据发布 ZIP 的审计。

## 范围与事实

- 本地扩展名计数：.csv: 14, .ipynb: 2, .json: 1, .md: 1, .pdf: 4, .png: 6, .py: 2, .xlsx: 5。该目录除数据表外还含说明、Python/notebook、PDF 和图像等文件；目录内不同内容不自动共享同一许可结论。
- 本地 `ReadMe.md` SHA-256：`846383812e764a2f0f879181fa0164e6963be43420eb662c11dcc2f250c02555`；README 未出现 license/licence/copyright/rights 字样。
- 来源注册表记录 DOI 级权利：`cc-by-4.0`，URI `https://creativecommons.org/licenses/by/4.0/legalcode`；这是登记的发布级元数据，不是本轮逐文件许可认定。
- WUR 页面列出 `Timeseries.zip` 与 `Canopy_camera.zip` 两个发布物：[WUR 数据集记录](https://research.wur.nl/en/datasets/4th-autonomous-greenhouse-challenge-dwarf-tomato-timeseries-and-i/)。当前本地目录不含这两个 ZIP。
- DataCite 元数据入口：[DOI API 记录](https://api.datacite.org/dois/10.4121/fa102772-32db-4b30-bace-12f2016722ce)。本地来源注册表注明其权利声明来自该 API。

## 边界与下一步

此审计只证明本地镜像的当前清单和文件名扫描结果，不能证明发布 ZIP 内不存在文件级通知，也不能授权把本地 notebooks、分析脚本或图表随数据集一起再分发。需取得官方发布 ZIP（或由发布方确认其文件级许可范围）后，逐项检查成员清单、NOTICE、引用与第三方内容；在此之前保持 `redistribution_cleared=false`。

机器结果：[agc_b0_source_dataset_archive_scope_20261007_r1.json](../results/agc_b0_source_dataset_archive_scope_20261007_r1.json)。
模型状态继续为 `experimental / hold`。
