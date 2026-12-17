# AGC Climate Lab 浏览器实时计算交付

日期：2026-10-14，Asia/Shanghai。

网址：https://agc-climate-lab.clean-trail-3385.chatgpt.site

源码提交：`34e0a435535ef35917d35dc91edbc11e54ca2cab`

版本：`appgprj_6acf116aa5b88191ac5741da61afdd80~appgver_7ab0733d7a248191bd49f4780898fefe`

Sites 发布返回 `succeeded`，保持原私有访问方式。此次替代仅能在云端浏览预计算情景的上一版。

## 行为

用户修改设备百分比、天气或气候目标后，浏览器 Web Worker 中的 Pyodide 0.27.7 执行原 Python 模型。300 ms 防抖后自动计算，逐五分钟输出点回传环境状态、实际设备输出与能量累计；不使用预计算插值。

手动模式直接输入物理设备命令。目标模式使用原 RuleBasedController 作为 ClimateComputerSurrogate，产生加热、通风和 CO₂动作；幕布与补光保持用户明确命令。

时间播放、暂停和拖动同步更新温度、RH、CO₂、PAR、VPD、实际窗位、管温、热请求、CO₂请求及曲线游标。每次设置变化从同一配置初始状态重算，播放为计算结果回放。1×为每秒一个五分钟输出点，不是现实时间一比一。

## 核验

- 适配器新增测试：7 passed。
- 三个 JavaScript 入口语法检查通过。
- 模型包包含 128 项 Python 源文件，含完整原模型包与执行适配器。加载检查模型归档 SHA-256，每次结果检查全部源码指纹。
- 默认 6 h / 73 点情景：浏览器与 CPython 温度、RH、含湿比、CO₂、PAR、VPD、管温、幕位逐点差均为零。
- 浏览器窗位由 15 改为 57 后自动计算完成，结果实际窗位为 57%，不属于预置的 55%开窗情景。
- 浏览器目标模式：加热 23°C、通风 26°C、CO₂ 1000 ppm。73 点原始浏览器结果保存至 `docs/results/agc_climate_lab_browser_target_check_20261014.json`，用同配置 CPython 独立重算。
- 目标模式最大温度差 `3.552713678800501e-15 °C`，CO₂差 `1.1368683772161603e-13 ppm`，管温差 `7.105427357601002e-15 °C`，最大设备输出差 `4.547473508864641e-13`；全部 128 项源码指纹一致。
- 拖动模型时间由 +6 h 至 +1 h：指标从约 20.5°C / 951 ppm 更新为 20.1°C / 850 ppm；实际设备读数和曲线游标同步。
- 私有生产网址经现有站点授权的 HTTP 访问：页面、worker、解释器入口、WASM、模型包和清单全部 HTTP 200。JS 为 text/javascript，WASM 为 application/wasm；模型包与本地一致。
- 原生浏览器对生产标签页的读取超时；交互测试在同一份静态输出的本地 HTTP 预览执行。生产发布与资源可达性已确认，不宣称完成生产浏览器全链交互复测。

## 证据边界

原核心物理方程与默认参数未改动，仍为 V1 experimental / hold。输入为人工恒定天气情景；目标控制不声称重建 Bleiswijk 私有控制算法。浏览器与 CPython 一致只证明执行移植等价，不代表 AGC 校准、预测性能或 V2 多节点验证。

运行时未修改；版本固定的发行资产及 MPL/Python 许可通知随站点保存。Python 浏览器线程用法参考：https://pyodide.org/en/0.27.7/usage/webworker.html 。
