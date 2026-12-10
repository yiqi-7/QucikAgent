# 03 AI Agent 术语

按使用频率整理，每条给出“一句话解释 + 项目里在哪用到”。

## 基础概念

| 术语 | 解释 | 项目位置 |
|---|---|---|
| Agent | 以目标驱动、能调用工具完成任务的系统 | 全项目 |
| LLM | 大语言模型，Agent 的推理核心 | `openai_compat.py` |
| Tool Calling | 模型输出结构化调用，由宿主执行函数 | `ToolRegistry` |
| Prompt | 给模型的指令与上下文 | `PromptTemplate` |
| Context Window | 模型一次能看到的 token 总量 | `TokenBudget` |

## 推理与规划

| 术语 | 解释 |
|---|---|
| ReAct | 推理（Reasoning）与行动（Acting）交替进行 |
| Plan-and-Execute | 先出完整计划，再逐步执行 |
| Reflection | 让模型检查自己的输出并修正 |
| Task Decomposition | 把复杂任务拆成子任务 |

## 检索增强

| 术语 | 解释 |
|---|---|
| Embedding | 把文本映射为向量，用距离表示语义相近程度 |
| Vector Database | 存储和检索向量的数据库 |
| RAG | 检索增强生成：先检索，再把片段放入上下文 |
| Chunk | 文档切分后的片段，检索的基本单位 |
| Rerank | 对初筛结果重新排序，提高相关性 |

## 记忆与上下文

| 术语 | 解释 |
|---|---|
| Short-term Memory | 当前会话的消息与状态 |
| Long-term Memory | 跨会话持久化的偏好、事实 |
| Context Engineering | 决定“此刻给模型看什么”的系统工程 |
| Truncation | 超出预算时截断内容 |

## 多智能体

| 术语 | 解释 |
|---|---|
| Multi-Agent | 多个角色分工协作 |
| Handoff | 把任务交接给另一个 Agent |
| Orchestrator | 负责分配任务的协调者 |

## 工程与安全

| 术语 | 解释 |
|---|---|
| Guardrail | 输入/输出/工具层面的安全约束 |
| Evaluation | 用数据集和指标衡量 Agent 效果 |
| Trace | 一次调用的完整链路记录 |
| Human-in-the-loop | 高风险动作由人确认 |

## 易混淆的三组

1. **上下文 vs 记忆**：上下文是“这次给模型看的”，记忆是“存起来备用的”。
2. **规划 vs 工具调用**：规划决定做什么，工具调用负责怎么做到。
3. **RAG vs 微调**：RAG 改知识来源，微调改模型行为；RAG 更适合频繁变化的事实。

## 练习

用自己的话写 100 字以内的解释：什么是 RAG？它与“把文档粘进提示词”有什么区别？

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![AI Agent 术语 配图1](https://www.runoob.com/wp-content/uploads/2026/06/722b9aa7-350d-46f9-9bd3-5157dd6a0f18.webp)

## 原教程参考

- 原文：[AI Agent 术语](https://www.runoob.com/ai-agent/ai-terminology.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
