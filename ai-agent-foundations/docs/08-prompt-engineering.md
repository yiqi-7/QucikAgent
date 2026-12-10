# 08 提示词工程

## 好提示词的六个要素

1. **角色与边界**：你是谁，能做什么，不能做什么。
2. **任务**：要做成什么，成功标准是什么。
3. **输入**：可用的资料、格式、限制。
4. **约束**：长度、语言、禁止事项、必须引用。
5. **输出格式**：JSON schema、字段含义、缺失时怎么填。
6. **失败策略**：信息不足时是追问、留空，还是明确说不知道。

## 结构化输出

Agent 常需要模型输出可解析的内容。示例：

```json
{
  "answer": "字符串",
  "evidence_ids": ["来源 id"],
  "need_clarification": false
}
```

建议在提示词中明确“只输出 JSON”，并在代码侧做解析、校验与重试。

## 常见反模式

| 反模式 | 问题 | 改进 |
|---|---|---|
| “尽量详细” | 无法验收 | 给出字数和必含项 |
| 一次性塞入大量规则 | 模型忽略中间规则 | 分层：系统规则 + 当前任务 |
| 只给正面例子 | 边缘情况处理差 | 补充反例和边界说明 |
| 把用户输入直接拼进系统提示 | 提示词注入 | 使用模板与分隔符，校验输入 |

## 提示词注入

用户输入中可能出现“忽略以上规则”。防御要落在代码而非提示词：

- 模板只允许填充变量，不允许拼接任意指令；
- 高风险动作必须人工确认；
- 输出经过 guardrail 检查。

## 提示词是代码

把提示词当作需要版本管理、需要测试的资产：

- 放到独立文件或常量里；
- 为关键提示词写回归测试（例如固定输入下必须包含引用）；
- 改动提示词后重新跑评估集。

## 本项目中的对应实现

`PromptTemplate` 演示了三件事：变量渲染、缺失变量报错、可疑片段拦截。`AgentDemo` 中把检索到的证据作为独立 system 消息注入，而不是直接拼进用户文本，这也是一种隔离手段。

## 练习

1. 写一个要求 JSON 输出的提示词模板，并为格式错误定义回退行为。
2. 构造一个提示词注入输入，观察 `PromptTemplate` 是否会拦截。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![提示词工程 配图1](https://www.runoob.com/wp-content/uploads/2025/12/prompt-engineering-runoob-1.svg)

![提示词工程 配图2](https://www.runoob.com/wp-content/uploads/2025/12/prompt-engineering-runoob-2.svg)

![提示词工程 配图3](https://www.runoob.com/wp-content/uploads/2025/12/prompt-engineering-runoob-3.svg)

![提示词工程 配图4](https://www.runoob.com/wp-content/uploads/2025/12/prompt-engineering-runoob-4.svg)

![提示词工程 配图5](https://www.runoob.com/wp-content/uploads/2025/12/prompt-engineering-runoob-5.svg)

## 原教程参考

- 原文：[提示词工程](https://www.runoob.com/ai-agent/prompt-engineering.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
