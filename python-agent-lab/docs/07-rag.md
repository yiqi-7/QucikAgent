# 07 RAG 与知识检索

`RAGIndex` 用可解释的 token 集合相似度模拟 embedding 检索。真实系统需要分块、向量模型、metadata 过滤、重排、引用、更新和权限隔离。

入口：`Chunk`、`RAGIndex.add()`、`retrieve()`。

练习：让 retrieve 支持 topic 过滤，并为每个结果返回来源版本。

## 原教程参考

- 原文：[RAG 与知识检索](https://www.runoob.com/ai-agent/python-rag.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
