# Token (词元)

  :root {

    --ink: #0f0e17;

    --cream: #fffcf2;

    --warm: #ff8906;

    --accent: #f25f4c;

    --teal: #0abfbc;

    --muted: #a7a9be;

    --surface: #e8e4d9;

    --deep: #1a1a2e;

  }


  /* ─── TOKENIZER DEMO ─── */

  .demo-section {

    background: var(--ink);

    color: var(--cream);

    padding: 20px 10px;

    margin: 0;

  }


  .demo-section h2 { color: var(--cream); }

  .demo-section p { color: var(--muted); }

  .demo-section .section-num { color: var(--warm); }

  .demo-section .section-num::after { background: rgba(255,137,6,0.2); }


  .demo-section h2 { color: var(--cream); }

  .demo-section p { color: var(--muted); }

  .demo-section .section-num { color: var(--warm); }

  .demo-section .section-num::after { background: rgba(255,137,6,0.2); }


  .token-display {

    margin-top: 8px;

    display: flex;

    flex-direction: column;

    gap: 12px;

  }


  .token-row {

    background: rgba(255,255,255,0.04);

    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 16px;

    padding: 28px 32px;

  }


  .token-label {

    font-family: 'Space Mono', monospace;

    font-size: 11px;

    color: var(--muted);

    letter-spacing: 0.2em;

    margin-bottom: 16px;

    text-transform: uppercase;

  }


  .token-sentence {

    font-size: 20px;

    font-weight: 500;

    color: var(--cream);

    margin-bottom: 20px;

    font-family: 'Noto Serif SC', serif;

  }


  .token-pieces {

    display: flex;

    flex-wrap: wrap;

    gap: 8px;

    align-items: center;

  }


  .token-chip {

    padding: 6px 14px;

    border-radius: 8px;

    font-family: 'Space Mono', monospace;

    font-size: 14px;

    font-weight: 700;

    transition: transform 0.2s;

    cursor: default;

    animation: popIn 0.4s ease backwards;

  }

  .token-chip:hover { transform: translateY(-3px) scale(1.05); }


  .tc-1 { background: rgba(255,137,6,0.2); color: #ffb347; border: 1px solid rgba(255,137,6,0.4); }

  .tc-2 { background: rgba(10,191,188,0.15); color: #0abfbc; border: 1px solid rgba(10,191,188,0.35); }

  .tc-3 { background: rgba(242,95,76,0.15); color: #f25f4c; border: 1px solid rgba(242,95,76,0.35); }

  .tc-4 { background: rgba(167,120,218,0.15); color: #bf9fef; border: 1px solid rgba(167,120,218,0.35); }

  .tc-5 { background: rgba(80,200,120,0.15); color: #6bcf8f; border: 1px solid rgba(80,200,120,0.35); }


  .token-count {

    margin-top: 16px;

    font-family: 'Space Mono', monospace;

    font-size: 12px;

    color: var(--muted);

  }

  .token-count span {

    color: var(--warm);

    font-weight: 700;

    font-size: 16px;

  }


  .arrow { color: var(--muted); font-size: 20px; }


  @keyframes popIn {

    from { opacity: 0; transform: scale(0.8) translateY(8px); }

    to   { opacity: 1; transform: scale(1) translateY(0); }

  }


  /* ─── COMPARISON TABLE ─── */

  .compare-section { padding: 100px 0; background: var(--surface); }


  .compare-grid {

    display: grid;

    grid-template-columns: repeat(3, 1fr);

    gap: 0;

    border-radius: 20px;

    overflow: hidden;

    margin-top: 48px;

    box-shadow: 0 20px 60px rgba(0,0,0,0.1);

  }


  .compare-col { background: white; }

  .compare-col.featured { background: var(--ink); }


  .compare-header {

    padding: 32px 28px 24px;

    border-bottom: 1px solid rgba(0,0,0,0.06);

  }

  .compare-col.featured .compare-header { border-bottom-color: rgba(255,255,255,0.08); }


  .compare-header-label {

    font-family: 'Space Mono', monospace;

    font-size: 10px;

    letter-spacing: 0.2em;

    color: var(--muted);

    text-transform: uppercase;

    margin-bottom: 10px;

  }

  .compare-col.featured .compare-header-label { color: var(--warm); }


  .compare-header h3 {

    font-family: 'Noto Serif SC', serif;

    font-size: 22px;

    font-weight: 700;

    color: var(--ink);

  }

  .compare-col.featured .compare-header h3 { color: var(--cream); }


  .compare-row {

    padding: 18px 28px;

    font-size: 14px;

    color: #555;

    border-bottom: 1px solid rgba(0,0,0,0.04);

    display: flex;

    flex-direction: column;

    gap: 4px;

    min-height: 72px;

    justify-content: center;

  }

  .compare-col.featured .compare-row { color: rgba(255,252,242,0.7); border-bottom-color: rgba(255,255,255,0.06); }

  .compare-row .row-label {

    font-size: 11px;

    color: var(--muted);

    font-family: 'Space Mono', monospace;

    letter-spacing: 0.1em;

    text-transform: uppercase;

    margin-bottom: 2px;

  }

  .compare-col.featured .compare-row .row-label { color: rgba(255,137,6,0.7); }

  .compare-row .row-value { font-weight: 500; color: var(--ink); }

  .compare-col.featured .compare-row .row-value { color: var(--cream); }


你有没有好奇过，当你向 Deepseek、豆包、千问、ChatGPT 或 Claude 提问时，AI 是怎么读懂你的文字的？

答案的核心，就是一个叫做 Token，中文称之为 词元的概念。理解 Token，是走进 AI 世界的第一步。

### 什么是 Token (词元)？

```
Token (词元) = AI 能理解的最小文本单位
```

我们可以把它理解成：AI 世界里的文字碎片或者 AI 世界的燃料。

就像人类阅读时以词语为单位来理解意思，AI 也不会逐个字母地处理文字——它会先把文本切割成一块一块的碎片，每一块就叫做一个 Token（词元）。

- INPUT TEXT


          "ChatGPT is amazing"


          TOKENS


          Chat


          G


          PT


          is


          amaz


          ing


          共 6 个 Token


**

一个好用的比喻：**

把一篇文章想象成一块比萨，你不会整块吞下去，也不会把它碾成粉末——而是切成一块一块，每块就是一个 Token。AI 就是这样吃进文字的：切块、理解、消化。


Token 比单词更细，比字母更粗，是一种灵活的中间单位。


## Token 长什么样？

不同的文本，切分方式大相径庭。常见词是一个 Token，复杂词会被拆开，标点也算 Token。


        英文句子

        "Hello, world!"


          Hello

          →

          ,

          →

           world

          →

          !


        共 4 个 Token


        复杂英文单词

        "unbelievable"


          un

          believ

          able


        共 3 个 Token  —— 长词会被拆分


        中文句子

        "你好，世界！"


          你好

          ，

          世界

          ！


        共 4 个 Token  —— 中文每字约消耗更多 Token


## Token 和 字、 词 有什么区别？

很多人会以为 Token = 单词，但其实**并不完全是**。

Token 的划分遵循一套特殊的算法（比如 BPE，字节对编码），结果有时候很直觉，有时候却出人意料：


| 文本 | Token 数量 | 说明 |
|---|---|---|
| `cat` | 1 | 常见词，直接一个 Token |
| `unbelievable` | 4 | `un` + `believ` + `able` + … |
| `ChatGPT` | 3 | `Chat` + `G` + `PT` |
| `你好` | 约 2～3 | 中文通常比英文消耗更多 Token |

**结论：** Token 比单词更细，比字母更粗，是一种灵活的中间单位。


          最细粒度


### 字符 / 字母

          粒度

          单个字母或汉字


          示例

          H, e, l, l, o


          AI 是否使用

          ❌ 太细，信息密度低


          类比

          把比萨碾成粉末


          ✦ AI 实际使用


### Token（词元）

          粒度

          词根、短词、字符组合


          示例

          Hello / Chat·G·PT / un·believ·able


          AI 是否使用

          ✅ 高效，平衡信息密度


          类比

          把比萨切成合适的一口大小


          最粗粒度


### 单词 / 句子

          粒度

          完整单词或句子


          示例

          Hello, unbelievable


          AI 是否使用

          ❌ 太粗，处理不灵活


          类比

          整块比萨一口塞进去


## Token 为什么重要？

### 1. 它决定了 AI 能读多少

每个 AI 模型都有一个 **上下文窗口（Context Window）**，也就是它一次能处理的最大 Token 数量。比如：


    GPT-3.5：约 4,000 Token


- GPT-4 Turbo：约 128,000 Token


- Claude 3.5：约 200,000 Token


超过这个限制，AI 就会记不住之前说的话，就像一个人的短期记忆装满了一样。

### 2. 它影响 API 的使用费用

调用 AI 接口（API）时，费用通常按 Token 数量计费。**输入的文字 + AI 回复的文字**，都会消耗 Token，所以写得越长，花费越多。

### 3. 它影响 AI 的回复速度

AI 生成文字时，是**一个 Token 一个 Token 地输出**的，所以回复越长，等待时间越久。

## Token 的小知识

- **1,000 个 Token ≈ 750 个英文单词**，是一个常用的估算比例。


- **中文、日文、韩文**等亚洲语言通常比英文消耗更多 Token，因为这些字符在编码上更复杂。


- **空格和标点**也算 Token！不要以为只有文字才计数。


- **代码**的 Token 消耗一般比自然语言少，因为编程语言结构紧凑。


## 总结

| 概念 | 一句话解释 |
|---|---|
| Token | AI 处理文本的最小单位，介于字符和单词之间 |
| 上下文窗口 | AI 一次能处理的最大 Token 数 |
| Token 计费 | API 调用按输入+输出的 Token 总量收费 |
| Token 生成 | AI 回复是逐 Token 产生的，越长越慢 |

	  AI 思考中...

---

> 本文为在线教程同章节正文的完整抓取。
> 原文：https://www.runoob.com/ai-agent/token-intro.html
> 版权归原作者所有，仅作个人学习参考。

---

# 延伸阅读：学习笔记

## 09 Token（词元）

## 定义

Token 是模型处理文本的基本单位。它不是字符，也不是单词，而是 tokenizer 按自己的规则切出来的片段：

- 英文常见词可能是一个 token，生僻词会被拆成多个；
- 中文在不同 tokenizer 下可能 1 个字 = 1 token，也可能 2 个常见词 = 1 个 token；
- 标点、空白、代码符号都会消耗 token。

## 为什么 Agent 必须关心 token

| 原因 | 说明 |
|---|---|
| 上下文上限 | 输入 + 输出不能超过窗口 |
| 成本 | 按 token 计费，长上下文很贵 |
| 延迟 | token 越多，生成越慢 |
| 效果 | 过长上下文中，模型容易忽略中段信息 |

## 预算分配

一次 Agent 调用常见预算划分：

```
系统提示 10%  +  用户目标 10%  +  检索证据 40%  +  工具结果 20%  +  预留输出 20%
```

比例不是固定的，但**必须显式分配**，否则检索片段会挤掉输出空间。

## 截断策略

| 策略 | 适用 | 风险 |
|---|---|---|
| 从头截断 | 流水日志 | 可能切掉关键结论 |
| 从尾保留 | 对话历史 | 可能丢掉任务目标 |
| 按片段截断 | 检索结果 | 需要先按相关性排序 |
| 摘要压缩 | 长文档 | 摘要本身可能失真 |

## 估算 vs 精确计数

不同模型 tokenizer 不同，精确计数需要对应库。教学中可以近似：

- CJK 字符约 1 token/字；
- 英文约 4 字符/token。

近似值只能用于预算控制，不能用于计费核对。

## 本项目中的对应实现

`TokenBudget`：

- `estimate(text)`：CJK 字符与非 CJK 字符分别估算；
- `fit(text)`：超预算时逐字符截断，并保证结果满足预算；
- `require(text)`：超预算直接抛 `BudgetExceeded`，用于“必须完整”的场景。

## 练习

1. 把 `AgentConfig.max_context_tokens` 从 120 改成 30，观察截断后回答依据是否还完整。
2. 设计一个“证据优先、历史可丢”的截断策略，并用文字描述实现步骤。


