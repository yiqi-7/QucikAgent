# 10 多模态 Agent

多模态接口需要记录媒体 id、MIME 类型、地址和尺寸，并把媒体内容转换成可审计 observation。不要把 URI 当作可信内容；真实系统还需权限和病毒扫描。

入口：`MediaInput.as_observation()`。

练习：为音频加入 duration，为图片加入 hash，并设计超大媒体的拒绝条件。

## 原教程参考

- 原文：[多模态 Agent](https://www.runoob.com/ai-agent/multimodal-agent.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
