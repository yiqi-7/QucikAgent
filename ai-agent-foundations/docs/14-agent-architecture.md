# 14 Agent 架构

单 Agent 适合简单任务；工作流适合确定步骤；多 Agent 适合角色隔离和并行，但会增加通信、成本与一致性风险。架构选择应从任务不确定性、工具数量、失败代价、延迟和审计要求出发。

本项目选择单 Agent + 显式组件，方便初学者逐步替换每个部件。

练习：为客服、代码审查、旅行规划三种任务各选择一种架构并说明理由。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![Agent 架构 配图1](https://www.runoob.com/wp-content/uploads/2026/05/d274cacd-ee56-4e65-9330-0c792d33c1a2.webp)

## 原教程参考

- 原文：[Agent 架构](https://www.runoob.com/ai-agent/agent-architecture.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
