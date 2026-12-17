# AGC B0 当前工作区快照 r134

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261003_r134.json)，文件 SHA-256：`0ae593f4ee02bb4259a2f8c00c6796750839632b9466082c745a2b77acff3249`。共记录 744 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 天气预报时序补充审计：两版 AGC 技术文档均说明预报为未来 7 天、逐小时有效值、气候计算机每日更新 2–4 次且新值覆盖旧值；文档没有给出各版本的确切 issue-time。
- 发布 CSV 没有 forecast vintage 或逐记录 available-time；其 `radiation_sum` 虽覆盖 5 分钟网格，官方表列出的预报间隔仍是 hourly。不得把行密度当作预报更新频率。
- 本次天气审计与 B8 捕获 helper 定向测试 35 passed；两项依赖新 B8 当前指针的断言在捕获生成后复测。全套仓库测试未在本次源码变更后重跑。
- `model_status=experimental`、`promotion_status=hold`；运营预报技能和预测门槛仍未通过。
