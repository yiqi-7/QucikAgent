# 13 Agent 上下文工程

上下文工程管理“此刻给模型看什么”：系统规则、用户目标、最近消息、工具结果、检索证据和摘要。应设预算、优先级、去重、过期策略和敏感信息处理。

`TokenBudget.fit()` 是最小的预算控制；真实项目还应按消息粒度压缩而不是简单按字符截断。

练习：设计三档优先级：安全规则、当前目标、历史闲聊，并写出淘汰顺序。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![Agent 上下文工程 配图1](https://www.runoob.com/wp-content/uploads/2026/05/7b17136f-4dd7-4e53-9713-d2d86df536ac.webp)

## 原教程参考

- 原文：[Agent 上下文工程](https://www.runoob.com/ai-agent/agent-context-engineering.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
