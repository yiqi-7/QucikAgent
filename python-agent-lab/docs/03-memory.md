# 03 记忆系统

短期记忆服务于当前会话，长期记忆保存跨会话事实。记忆要有容量、来源、过期和删除策略，不能把所有历史无限塞进上下文。

入口：`MemoryStore.messages`、`remember()`、`save()` 和 `load()`。

练习：为事实增加时间戳，并设计“用户要求删除记忆”的 API。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![记忆系统 配图1](https://www.runoob.com/wp-content/uploads/2026/02/ai-agent-memory-system-design-runoob-1.svg)

![记忆系统 配图2](https://www.runoob.com/wp-content/uploads/2026/02/ai-agent-memory-system-design-runoob-2.svg)

![记忆系统 配图3](https://www.runoob.com/wp-content/uploads/2026/02/ai-agent-memory-system-design-runoob-3.svg)

## 原教程参考

- 原文：[记忆系统](https://www.runoob.com/ai-agent/ai-agent-memory-system-design.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
