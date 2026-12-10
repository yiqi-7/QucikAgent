# 02 AI Agent 核心组件

## 六个部件

| 部件 | 职责 | 缺失时的症状 |
|---|---|---|
| 模型（LLM） | 理解目标、生成判断、选择下一步 | 无法处理开放语言输入 |
| 规划器 | 把目标拆成可执行步骤 | 一步失败就卡死 |
| 工具层 | 与外部世界交互（读写、查询、执行） | 只会“说”，不会“做” |
| 记忆/状态 | 保存进度、中间结果、偏好 | 重复劳动、上下文爆炸 |
| 观察器 | 解析工具返回、判断成败 | 盲目重试或忽略错误 |
| 守卫（Guardrails） | 权限、白名单、人工确认、预算 | 越权操作、成本失控 |

## 组件之间如何连接

```
用户目标
   │
   ▼
[规划器] ──步骤──▶ [模型] ──工具调用──▶ [工具层] ──结果──▶ [观察器]
   ▲                                              │
   └──────────── [状态/记忆] ◀────────────────────┘
```

[守卫] 横切所有环节：输入检查、工具白名单、输出过滤、步数与成本上限。

## 为什么要拆开

- **可测试**：每个部件可以单独测试。规划器输出计划，工具层输出结果，都不需要真实模型。
- **可替换**：换模型不改变工具协议，换工具不改变规划逻辑。
- **可观测**：每一步都有结构化记录，出错能定位到具体部件。

## 各组件的取舍

- **规划器**：规则式规划可预测但僵硬；模型规划灵活但不可控。折中是“宏观由工作流固定，微观由模型决策”。
- **记忆**：全存最省心但会撑爆上下文；只存摘要省 token 但可能丢关键细节。常见做法是短期窗口 + 长期事实分离。
- **工具粒度**：一个大工具（“处理订单”）简单，但难授权；很多小工具（“查订单”“改地址”）灵活，但组合成本高。

## 本项目中的对应实现

| 组件 | 代码 |
|---|---|
| 模型 | `openai_compat.py` 的 `OpenAICompatibleModel`（或离线 `DeterministicModel`） |
| 规划器 | `core.py` 的 `SimplePlanner` |
| 工具层 | `core.py` 的 `ToolRegistry`（白名单 + 描述） |
| 记忆/知识 | `core.py` 的 `InMemoryVectorIndex` |
| 守卫 | `PromptTemplate` 的安全片段拦截、`TokenBudget` |

## 练习

1. 画出一次 `AgentDemo.answer()` 调用中，上述六个部件各自被触发的顺序。
2. 假设去掉 `ToolRegistry` 的白名单，会发生什么？请写出两个风险。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![AI Agent 核心组件 配图1](https://www.runoob.com/wp-content/uploads/2025/12/agent-components.webp)

![AI Agent 核心组件 配图2](https://www.runoob.com/wp-content/uploads/2025/12/AI-runoob-2333Agent.png)

![AI Agent 核心组件 配图3](https://www.runoob.com/wp-content/uploads/2025/12/ai-agent-core-runoob-2.png)

## 原教程参考

- 原文：[AI Agent 核心组件](https://www.runoob.com/ai-agent/ai-agent-core.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
