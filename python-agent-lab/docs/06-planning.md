# 06 推理与规划

规划器把目标变成可审计步骤。确定性业务流程应优先使用显式工作流；开放问题可由模型逐步决定，但必须设最大步骤数、超时和停止条件。

入口：`Planner.plan()` 和 `AgentConfig.max_steps`。

练习：让规划器为“计算并解释”分别产生检索、工具、回答步骤。

## 原教程参考

- 原文：[推理与规划](https://www.runoob.com/ai-agent/python-reasoning-planning.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
