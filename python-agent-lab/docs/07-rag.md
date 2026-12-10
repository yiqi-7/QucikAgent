# 07 RAG 与知识检索

## 本项目实现的检索是什么

`RAGIndex` 用“英文按词、中文按字”的 token 集合，计算查询与片段的 Jaccard 相似度。它不是真正的语义检索，但能完整演示：

1. 写入片段（带 id 和 metadata）；
2. 查询、打分、排序；
3. 只保留分数大于 0 的结果进入上下文。

```python
index = RAGIndex()
index.add(Chunk("refund", "退款需要订单号和退款原因。", {"topic": "support"}))
index.retrieve("如何处理退款？", top_k=2)
```

## 与生产 RAG 的差距

| 环节 | 本项目 | 生产系统 |
|---|---|---|
| 切分 | 手工添加 | 自动切分 + 标题层级 |
| 向量化 | token 集合 | embedding 模型 |
| 索引 | 暴力计算 | HNSW/IVF 等近似索引 |
| 过滤 | 无 | metadata、权限、时间 |
| 重排 | 无 | rerank 模型 |
| 引用 | 返回 id | 精确到页码/段落 |

## 什么时候该用 RAG

- 知识频繁变化，重训模型不现实；
- 需要可追溯的来源；
- 知识属于特定组织，模型没见过。

不适合：需要改变模型“风格/行为”的场景（那是微调或提示词的事）。

## 评估检索质量

只看最终回答好坏不够，要单独评估：

- 检索命中率：期望片段是否在 top-k 中；
- 无答案时是否返回空/低分，而不是硬凑结果。

## 本项目中的对应实现

- `Chunk`：片段数据结构；
- `RAGIndex.add()`：拒绝重复 id；
- `RAGIndex.retrieve()`：返回 `(chunk, score)` 列表；
- `Agent.run()`：把分数 > 0 的结果写入 `evidence`。

## 练习

1. 让 `retrieve` 支持 `topic` 过滤，并补一个测试。
2. 构造一个“没有相关片段”的问题，确认证据为空且回答明确说明信息不足。

## 原教程参考

- 原文：[Python 实现 RAG 与知识检索](https://www.runoob.com/ai-agent/python-rag.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
