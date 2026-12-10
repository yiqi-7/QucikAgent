# 04 AI Agent 工作原理

## 基本循环

Agent 的核心是“感知—决策—行动—观察”的持续循环：

```
1. 接收目标
2. 读取状态（历史、工具结果、记忆）
3. 决策：下一步做什么（回答 / 调工具 / 询问用户 / 结束）
4. 行动：执行工具或生成内容
5. 观察：解析结果，更新状态
6. 回到 2，直到满足停止条件
```

## ReAct：推理与行动交替

ReAct 的典型轨迹：

```
思考：需要知道文件里有哪些列
行动：read_csv(path="sales.xlsx")
观察：列 = [地区, 月份, 销售额]
思考：按地区分组求和
行动：run_python(code=...)
观察：华东 1200, 华南 900, ...
思考：信息足够，生成图表并回答
```

关键点是每一步的“观察”会进入下一步的上下文。没有观察，就变成了“一次性生成整个计划”，鲁棒性差得多。

## 停止条件

一个生产级循环至少有五种停止方式：

| 条件 | 作用 |
|---|---|
| 任务完成 | 模型声明结束且结果通过校验 |
| 最大步数 | 防止无限循环 |
| 预算/超时 | 防止成本失控 |
| 工具失败上限 | 防止对同一错误反复重试 |
| 人工升级 | 高风险或不确定时交给人 |

## 确定性 vs 自主性

| 模式 | 适用场景 | 特点 |
|---|---|---|
| 固定工作流 | 流程稳定、合规严格 | 可预测，但不会应变 |
| 工作流 + 模型判断 | 步骤固定、分支受限 | 主流折中方案 |
| 开放式 Agent | 任务边界模糊、步骤未知 | 灵活，但需要更强守卫 |

## 本项目中的对应实现

`AgentDemo.answer()` 是循环的“单轮展开”版本，便于观察：

1. `SimplePlanner.plan()` 产生步骤；
2. `InMemoryVectorIndex.search()` 取证据；
3. `TokenBudget.fit()` 控制上下文长度；
4. `self.model.generate()` 调用模型；
5. 返回 `plan / hits / context / answer`，对应循环里的中间状态。

真实多轮循环需要在上面的基础上加 while 和停止条件，`python-agent-lab` 的 `Agent.run()` 更接近这种结构。

## 练习

1. 给 `AgentDemo` 增加一个 `max_steps` 参数，超过就返回部分结果。
2. 思考：工具返回错误时，应该“重试、换工具、还是询问用户”？给出你的判断标准。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![AI Agent 工作原理 配图1](https://www.runoob.com/wp-content/uploads/2025/12/ai-agent-core-runoob-3-scaled.png)

![AI Agent 工作原理 配图2](https://www.runoob.com/wp-content/uploads/2026/02/68040279-910a-4bf9-8f0b-8b7bd88138c2.webp)

## 原教程参考

- 原文：[AI Agent 工作原理](https://www.runoob.com/ai-agent/ai-agent-working-principle.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
