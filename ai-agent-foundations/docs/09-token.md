# 09 Token

Token 是模型处理文本的基本单位；不同 tokenizer 的切分不同，因此字符数只能做粗略估算。输入、输出、工具结果和检索片段共同消耗上下文预算。

`TokenBudget` 用 CJK 字符与非 CJK 字符的简单规则演示预算检查和截断。

练习：把 demo 的预算从 120 调到 30，记录哪些内容被保留。

## 原教程参考

- 原文：[Token (词元)](https://www.runoob.com/ai-agent/token-intro.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
