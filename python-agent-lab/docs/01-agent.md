# 01 Python 实现 AI Agent

从 Python 实现 Agent 时，先定义清晰的数据结构和替换边界，再接入模型。`Agent.run()` 展示最小闭环：输入检查 → 规划 → 检索 → 模型生成 → 记忆写入。

入口：`src/python_agent_lab/core.py` 的 `Agent` 和 `ModelProvider`。

练习：实现一个返回固定 JSON 的 `ModelProvider`，替换 `DeterministicModel`。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![Python 实现 AI Agent 配图1](https://www.runoob.com/wp-content/uploads/2025/12/45e02c98-38e4-449d-bc82-e6645312e614.webp)

![Python 实现 AI Agent 配图2](https://www.runoob.com/wp-content/uploads/2025/12/bd43d684-a6db-4b22-b230-12471eb397b4.png)

## 原教程参考

- 原文：[Python 实现 AI Agent](https://www.runoob.com/ai-agent/python-ai-agent.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
