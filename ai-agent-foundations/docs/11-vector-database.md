# 11 向量数据库

文档通常先切分，再经过 embedding 生成向量，最后用相似度检索候选片段。生产系统还需要 metadata filter、索引更新、权限隔离和删除一致性。

`InMemoryVectorIndex` 用 token 集合 Jaccard 相似度模拟这个接口，便于学习查询和 top-k 行为。

练习：增加 metadata 过滤参数，并测试空查询。

## 原教程参考

- 原文：[向量数据库](https://www.runoob.com/ai-agent/vector-database.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
