# 12 RAG 与知识检索

RAG 流程是 ingest → chunk → embed → retrieve → rerank（可选）→ assemble context → generate。关键权衡包括召回率、上下文长度、延迟、引用质量和数据新鲜度。

示例函数 `build_rag_context()` 展示检索结果如何受预算截断。

练习：为每个片段附上来源 URL 或文档版本，并要求回答引用 id。

## 原教程参考

- 原文：[RAG 与知识检索](https://www.runoob.com/ai-agent/retrieval-augmented-generation.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
