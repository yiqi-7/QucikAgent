# 02 工具调用

工具调用应包含名称、描述、参数 schema 和执行函数。模型只提出调用意图，宿主程序负责白名单、参数校验、权限、超时和结果回写。

入口：`ToolRegistry.register()`、`schemas()`、`call()`。

练习：添加一个 `weather_lookup` mock，并拒绝未注册的 shell 工具。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![工具调用 配图1](https://www.runoob.com/wp-content/uploads/2026/02/runoob-funcall-runoob-scaled.png)

![工具调用 配图2](https://www.runoob.com/wp-content/uploads/2026/02/runoob-funcall-runoob-2-scaled.png)

## 原教程参考

- 原文：[工具调用](https://www.runoob.com/ai-agent/ai-agent-function-calling.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
