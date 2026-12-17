# AGC Climate Lab 网站交付记录

交付日期：2026-10-14（Asia/Shanghai）

私有 Sites URL：https://agc-climate-lab.clean-trail-3385.chatgpt.site

Site project：`appgprj_6acf116aa5b88191ac5741da61afdd80`

发布版本：`appgprj_6acf116aa5b88191ac5741da61afdd80~appgver_cbacd21b8ef08191a31b8b7dfba96a08`

源码提交：`70f33c6e9eadd8dad308af4b28bbcf80f3228886`

Sites 原生发布返回：`succeeded`。站点保持新建默认私有权限。

## 实现

- 用户确认的交互：温室剖面图、设备滑杆、即时响应。
- 深绿/暖白研究工作台，原生 SVG 剖面，响应式布局。
- 六种设备物理命令；本机同源接口调用原 `GreenhouseSimulator.step`，滑杆防抖自动重算。
- 温度/RH/CO₂/PAR/VPD 曲线、基准虚线、试验历史、配置与结果 JSON 导入、JSON/CSV 导出。
- Sites 静态版不运行 Python，仅呈现原模型生成的六个情景；自定义命令预览不会改变旧曲线数值。
- 本机启动入口：`sites/agc-climate-lab/Start Climate Lab.cmd`。

## 已核验

- 六个预计算情景全部完成，每个 73 时点（6 h / 300 s）。
- 每个情景登记 128 个当前源码哈希，包含原模型包及本机适配器。
- 本机 GET 页面/health 返回成功；POST 自定义场景计算完成；NaN 被拒绝为 HTTP 400。
- 四类不合法输入被拒绝；24 h 场景完成，289 个递增时点。
- 浏览器真实调节屋顶窗 15 → 55 后自动计算完成，显示末态温度约 19.9 °C；对照曲线保留；湿度标签切换可用。
- 浏览器 DOM 无重复 ID；390 px 视口无横向溢出，六个滑杆均在控制容器内。
- JavaScript 语法检查通过；归档包含完整静态资源与 hosting manifest；远端发布返回成功。

## 限制

- 参考分享页未成功读取；设计按用户明确确认的交互要求实现，不声称准确复刻 Kassim。
- 当前操作接口接 V1，未接 V2 多节点、AGC 历史回放、团队 setpoint/VIP 或真实控制硬件。
- 参数为工程默认值、输入为人工恒定天气情景；模型状态保持 experimental / hold。
- 曲线是该情景下的模型输出，工程接口测试不证明预测性能或 AGC 校准。
- 云端未连接本机 Python。预计算与自定义计算在界面中明确区分。
- 私有站点原生发布成功已确认；独立浏览器加载部署域名发生超时，未据此宣称远端交互测试通过。
