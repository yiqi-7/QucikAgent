# 03 记忆系统

## 三个层次

| 层次 | 生命周期 | 存放 | 例子 |
|---|---|---|---|
| 工作记忆 | 一次调用内 | 变量/上下文 | 当前步骤的中间结果 |
| 短期记忆 | 一个会话 | 消息窗口 | 最近若干轮对话 |
| 长期记忆 | 跨会话 | 文件/数据库 | 用户偏好、已确认事实 |

三者不能混为一谈。把所有历史都塞进短期窗口，是最常见的成本与效果双输。

## 短期记忆：窗口与摘要

- **滑动窗口**：只保留最近 N 条，简单可预测；
- **摘要压缩**：把早期对话压成要点，保留语义但丢细节；
- **结构化状态**：把任务进度写成 JSON，比自然语言历史更省 token。

## 长期记忆：事实与检索

长期记忆的写入要克制。值得存的通常只有：

- 用户明确的偏好（语言、格式）；
- 已确认的事实（订单号、项目名）；
- 不该重复询问的信息。

不推荐直接存“全部对话”，那本质上是日志，不是记忆。

## 记忆的治理

| 问题 | 处理 |
|---|---|
| 过期 | 带时间戳，定期清理 |
| 冲突 | 新的覆盖旧的，并保留来源 |
| 隐私 | 用户可查询、可删除 |
| 投毒 | 外部内容不能直接写进长期记忆 |

## 本项目中的对应实现

`MemoryStore`：

- `messages`：短期消息，`max_messages` 控制窗口；
- `facts`：键值长期事实；
- `remember / recall`：显式读写事实；
- `save / load`：JSON 持久化。

`Agent.run()` 会写入用户目标与模型回答，但不会把任意外部内容自动写入 `facts`。

## 练习

1. 为 `facts` 增加时间戳字段，并在 `recall` 时返回是否过期。
2. 设计“用户要求删除记忆”的接口与测试。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![记忆系统 配图1](https://www.runoob.com/wp-content/uploads/2026/02/ai-agent-memory-system-design-runoob-1.svg)

![记忆系统 配图2](https://www.runoob.com/wp-content/uploads/2026/02/ai-agent-memory-system-design-runoob-2.svg)

![记忆系统 配图3](https://www.runoob.com/wp-content/uploads/2026/02/ai-agent-memory-system-design-runoob-3.svg)

## 原教程参考

- 原文：[记忆系统](https://www.runoob.com/ai-agent/ai-agent-memory-system-design.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
