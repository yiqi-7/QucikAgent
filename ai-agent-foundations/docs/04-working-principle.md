# 04 工作原理

典型循环是：接收目标 → 读取状态 → 决策/规划 → 调工具 → 观察结果 → 判断是否完成。循环必须有停止条件、超时和失败处理。

`AgentDemo.answer()` 是这个循环的简化展开；它把计划、检索、上下文拼装和回答结果全部返回，方便观察。

练习：给循环增加最大步骤数，并思考工具失败时应该重试还是澄清。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![AI Agent 工作原理 配图1](https://www.runoob.com/wp-content/uploads/2025/12/ai-agent-core-runoob-3-scaled.png)

![AI Agent 工作原理 配图2](https://www.runoob.com/wp-content/uploads/2026/02/68040279-910a-4bf9-8f0b-8b7bd88138c2.webp)

## 原教程参考

- 原文：[AI Agent 工作原理](https://www.runoob.com/ai-agent/ai-agent-working-principle.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
