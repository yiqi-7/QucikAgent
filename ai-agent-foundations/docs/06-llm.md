# 06 大语言模型基础

## 它是什么

LLM 是一个**根据上文预测下一个 token** 的模型。它没有数据库，也不自动“知道”最新的外部事实——它知道的是训练语料里的统计规律。Agent 需要外部知识时，靠检索或工具补齐。

## 三个关键机制

| 机制 | 含义 | 对 Agent 的意义 |
|---|---|---|
| Transformer / 注意力 | 让每个 token 关注上文相关位置 | 长上下文下仍可能“忽略中间信息” |
| Token 化 | 文本被切成 token 再编码 | 成本、上下文上限都按 token 算 |
| 自回归生成 | 一次生成一个 token，逐步接上前文 | 输出有随机性，需要温度等参数控制 |

## 影响 Agent 行为的参数

- **温度（temperature）**：低值更稳定，适合工具调用和结构化输出；高值更发散，适合创意。
- **最大输出长度**：限制单次生成，防止超长。
- **系统提示**：定义角色、边界、输出格式，优先级高于用户输入（但模型并不总能严格遵守）。

## 模型不是事实数据库

这是初学者最常见的误解。模型可能：

- 编造不存在的引用；
- 把训练数据里的过期信息当真；
- 对“最新”信息表现自信。

Agent 的应对方式：**用检索提供依据，用工具获取实时数据，要求引用来源**。

## 温度与工具调用的关系

工具调用要求参数是合法 JSON。温度过高会导致 JSON 格式错误、幻觉参数。生产中工具调用通常用低温度甚至固定参数。

## 本项目中的对应实现

`openai_compat.py` 中：

- `OpenAICompatibleModel.generate()`：通过 `/chat/completions` 调用真实模型；
- `DeterministicModel`：无 key 时的离线替身，行为固定，便于测试。

接口设计上只暴露 `generate(messages, tools) -> str`，让上层不依赖具体厂商。

## 练习

1. 解释为什么“把文档全部粘进提示词”不等于 RAG。
2. 列出两个模型输出不可信的典型场景，并写出对应的守卫措施。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![大语言模型基础 配图1](https://www.runoob.com/wp-content/uploads/2026/02/runoob-llm-work.png)

![大语言模型基础 配图2](https://www.runoob.com/wp-content/uploads/2026/02/d689a96f-f89a-4a55-83d7-fe5aa789d836.png)

![大语言模型基础 配图3](https://www.runoob.com/wp-content/uploads/2026/02/llm-runoob-transf-scaled.png)

## 原教程参考

- 原文：[大语言模型基础](https://www.runoob.com/ai-agent/ai-agent-llm.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
