# 06 大语言模型基础

LLM 以 token 序列为输入，通过 Transformer 的注意力机制预测后续 token。生成质量受上下文、采样参数、模型能力和提示词共同影响。模型不是事实数据库，外部知识要通过检索或工具提供。

项目默认用确定性 mock；设置 `AI_API_KEY`、`AI_BASE_URL`、`AI_MODEL` 后，`OpenAICompatibleModel` 会通过 `/chat/completions` 调用兼容服务。key 不写在源码或 `.env.example` 中。

练习：列出一个事实性问题和一个需要工具的计算问题，比较二者的证据来源。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![大语言模型基础 配图1](https://www.runoob.com/wp-content/uploads/2026/02/runoob-llm-work.png)

![大语言模型基础 配图2](https://www.runoob.com/wp-content/uploads/2026/02/d689a96f-f89a-4a55-83d7-fe5aa789d836.png)

![大语言模型基础 配图3](https://www.runoob.com/wp-content/uploads/2026/02/llm-runoob-transf-scaled.png)

## 原教程参考

- 原文：[大语言模型基础](https://www.runoob.com/ai-agent/ai-agent-llm.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
