# 01 Python 实现 AI Agent

## 先说清楚边界

本章实现一个**教学 Agent**：结构完整、可测试、默认离线，但不追求生产可用。它存在的意义，是让“Agent = 循环 + 工具 + 状态 + 模型”这句话变成能跑、能改的代码。

## 最小骨架

```
接收目标
  → 输入守卫（Guardrails）
  → 规划（Planner）
  → 检索（RAGIndex）
  → 组装消息（含证据）
  → 调用模型（ModelProvider）
  → 写回记忆（MemoryStore）
  → 返回结构化结果
```

## 关键接口：ModelProvider

```python
class ModelProvider(Protocol):
    def generate(self, messages: list[dict[str, str]],
                 tools: list[dict[str, Any]]) -> str: ...
```

为什么要抽象这一层：

- 单元测试可以用 `DeterministicModel`，不消耗额度；
- 换供应商只改适配器；
- 业务逻辑（规划、守卫、记忆）不依赖任何 SDK。

本项目提供两个实现：`DeterministicModel`（离线 mock）与 `OpenAICompatibleModel`（真实接口）。

## 结构化返回

`Agent.run()` 返回字典而不是字符串：

```python
{
  "session_id": ...,
  "goal": ...,
  "plan": [...],
  "evidence": [...],
  "answer": ...
}
```

好处是每一步都可记录、可测试、可展示。生产系统会在此基础上加 trace id、耗时、token 用量。

## 为什么先做“单轮”而不是循环

单轮版本容易理解、容易测试。真正的多轮循环（含工具结果回填、停止条件）会在后续章节引入。先保证每一块正确，再把它们串成 loop。

## 运行

```powershell
$env:PYTHONPATH = "src"
python examples\run_demo.py
```

## 练习

1. 写一个 `ModelProvider` 实现，返回固定 JSON 字符串，替换 `DeterministicModel`。
2. 给 `run()` 增加 `latency_ms` 字段并写测试。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![Python 实现 AI Agent 配图1](https://www.runoob.com/wp-content/uploads/2025/12/45e02c98-38e4-449d-bc82-e6645312e614.webp)

![Python 实现 AI Agent 配图2](https://www.runoob.com/wp-content/uploads/2025/12/bd43d684-a6db-4b22-b230-12471eb397b4.png)

## 原教程参考

- 原文：[Python 实现 AI Agent](https://www.runoob.com/ai-agent/python-ai-agent.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
