# 02 工具调用

## 责任划分

模型**提出**调用意图，宿主程序**执行**。这是所有安全设计的前提：模型永远不能直接操作文件系统、数据库或网络。

```
模型输出：{"name": "add", "arguments": {"a": 2, "b": 3}}
宿主校验：工具在白名单？参数符合 schema？调用者是否有权限？
宿主执行：add(2, 3) -> 5
结果回填：作为 tool 消息放回上下文
```

## 工具的三要素

| 要素 | 作用 |
|---|---|
| name | 模型调用的标识，必须稳定 |
| description | 决定模型“会不会选它”，要写清适用场景 |
| parameters | JSON Schema，用于校验与自动生成提示 |

## 参数校验

只靠提示词约束参数是不够的。至少要：

- 类型检查（整数、字符串、枚举）；
- 必填字段检查；
- 范围检查（如页码上限）；
- 拒绝未知字段。

## 工具设计原则

1. **单一职责**：`get_order(order_id)` 比 `process_order(...)` 更安全、更易授权。
2. **幂等优先**：重复调用不应产生重复副作用。
3. **错误可读**：返回结构化错误码和说明，让模型能判断是重试还是放弃。
4. **最小权限**：只给当前任务需要的工具。

## 本项目中的对应实现

`ToolRegistry`：

- `register(name, description, parameters, function)`：注册并校验名称格式；
- `schemas()`：导出给模型的工具描述；
- `call(name, arguments)`：白名单校验后执行。

示例中注册了 `add`。`Agent.run()` 会把 `schemas()` 传给 `model.generate()`。

## 练习

1. 添加 `weather_lookup(city)` mock，并让规划器在问题含“天气”时选择它。
2. 给 `call()` 增加参数校验：缺少必填字段时抛出明确错误。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![工具调用 配图1](https://www.runoob.com/wp-content/uploads/2026/02/runoob-funcall-runoob-scaled.png)

![工具调用 配图2](https://www.runoob.com/wp-content/uploads/2026/02/runoob-funcall-runoob-2-scaled.png)

## 原教程参考

- 原文：[工具调用](https://www.runoob.com/ai-agent/ai-agent-function-calling.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
