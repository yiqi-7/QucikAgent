# 大语言模型基础（LLM）

/* SVG 样式定义 */

svg {

  max-width: 100%;

  height: auto;

}

:root {

  --t: #666;

}

.c-gray rect {

  fill: #f5f5f5;

  stroke: #888;

  stroke-width: 1;

}

.c-gray text {

  fill: #333;

}

.c-purple rect {

  fill: #f3e8ff;

  stroke: #9333ea;

  stroke-width: 1.5;

}

.c-purple text {

  fill: #6b21a8;

}

.c-amber rect {

  fill: #fef3c7;

  stroke: #f59e0b;

  stroke-width: 2;

}

.c-amber text {

  fill: #92400e;

}

.c-teal rect {

  fill: #ccfbf1;

  stroke: #0d9488;

  stroke-width: 1;

}

.c-teal text {

  fill: #0f766e;

}

.c-coral rect {

  fill: #ffe4e6;

  stroke: #f43f5e;

  stroke-width: 1;

}

.c-coral text {

  fill: #be123c;

}

.th {

  font-size: 16px;

  font-weight: bold;

  font-family: sans-serif;

}

.ts {

  font-size: 12px;

  fill: #666;

  font-family: sans-serif;

}

.t {

  font-size: 14px;

  font-weight: bold;

  fill: #333;

  font-family: sans-serif;

}


大语言模型（Large Language Model，简称 LLM）是 AI Agent 的大脑，理解它是构建智能 Agent 的基础。

大语言模型之所以能与你对话、写文章、编程，本质上是它在根据你给出的文本（提示），一个字一个字地猜出最合理的下文。

简单来说，大语言模型是一个经过海量文本数据训练的深度学习模型，它能够理解和生成人类语言。大语言模型通过分析互联网上的海量文本，学习语言的统计规律，当收到输入时，根据学到的规律生成最合理的续写。

![配图](../../assets/images/agent-61.png)

我们可以把大语言模型想象成一个**极其用功、记忆力超群的学生**：

- **学习阶段（训练）**：它阅读了互联网上几乎所有公开的文本——书籍、文章、网页、代码等（数据量可达万亿单词级别）。在这个过程中，它不是在背诵，而是在学习一套极其复杂的语言规律。


- **应用阶段（推理）**：当你向它提问或给出指令时，它就会运用学到的规律，一个字接一个字地生成出最合乎逻辑和语境的回答。


它的"大"主要体现在两个方面：

- **参数规模大**：模型内部有数百亿甚至上万亿个可调节的参数，记录了学到的语言知识。


- **训练数据大**：用于训练的文本数据量巨大，涵盖互联网公开信息的精华。


下图展示了 LLM 逐词生成文本的过程——它每次只预测一个词，然后将这个新词纳入输入，继续预测下一个词，如此循环直到生成完整回答：

![配图](../../assets/images/agent-57.png)

动画演示：

    大模型正在思考…

    ↻


每一步只做一件事：根据前文，猜下一个字

    ▌


      下一个字的候选

      Top-5 概率


    step 0

    已选：—


  /* 作用域：.llm-think，避免污染 WordPress 主题样式 */

  .llm-think{

    --bg:#fffaf3;                 /* 奶油暖白 */

    --fg:#3a2a1f;                 /* 深咖文字 */

    --muted:#9c7a63;              /* 浅咖辅助 */

    --line:#f4e7d8;               /* 暖米色描边 */

    --accent:#e85d24;             /* 主色：橙红 */

    --accent-soft:#fff1e3;        /* 主色浅底（高亮新字） */

    --bar:#fcd9b6;                /* 候选条：浅琥珀 */

    --bar-top:#e85d24;            /* 最高候选条：橙红 */

    --radius:16px;

    --shadow:0 8px 32px rgba(120,60,20,.10), 0 1px 2px rgba(120,60,20,.05);

    box-sizing:border-box;

    max-width:680px;

    margin:24px auto;

    padding:20px 22px 18px;

    background:var(--bg);

    color:var(--fg);

    border-radius:var(--radius);

    box-shadow:var(--shadow);

    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;

    line-height:1.6;

  }

  .llm-think *{box-sizing:border-box}


  .llm-think__header{display:flex;align-items:center;gap:10px;margin-bottom:14px}

  .llm-think__dot{

    width:10px;height:10px;border-radius:50%;background:var(--accent);

    box-shadow:0 0 0 0 rgba(232,93,36,.45);

    animation:llmPulse 1.6s ease-out infinite;

  }

  @keyframes llmPulse{

    0%{box-shadow:0 0 0 0 rgba(232,93,36,.45)}

    100%{box-shadow:0 0 0 14px rgba(232,93,36,0)}

  }

  .llm-think__title{font-weight:600;font-size:15px;flex:1}

  .llm-think__cursor{display:inline-block;color:var(--muted);font-weight:400}

  .llm-think__btn{

    border:1px solid var(--line);background:#fffaf3;color:var(--muted);

    width:30px;height:30px;border-radius:8px;cursor:pointer;font-size:15px;

    transition:.2s;

  }

  .llm-think__btn:hover{color:var(--accent);border-color:var(--accent)}


  .llm-think__stage{

    position:relative;

    background:#fff5e8;border:1px solid var(--line);border-radius:12px;

    padding:14px 16px;min-height:96px;

  }

  .llm-think__hint{margin:0 0 6px;color:var(--muted);font-size:12px}

  .llm-think__text{font-size:18px;letter-spacing:.5px;word-break:break-all;min-height:30px}

  .llm-think__text .new{

    background:linear-gradient(transparent 60%, var(--accent-soft) 60%);

    animation:llmPop .35s ease;

  }

  @keyframes llmPop{

    from{opacity:0;transform:translateY(-4px)}

    to{opacity:1;transform:none}

  }

  .llm-think__caret{

    display:inline-block;color:var(--accent);font-weight:700;

    animation:llmBlink 1s steps(2) infinite;margin-left:2px;

  }

  @keyframes llmBlink{50%{opacity:0}}


  .llm-think__panel{margin-top:14px}

  .llm-think__panel-title{

    display:flex;justify-content:space-between;align-items:baseline;

    color:var(--muted);font-size:12px;margin-bottom:8px;

  }

  .llm-think__panel-sub{font-size:11px}

  .llm-think__candidates{margin:0;padding:0;display:grid;gap:6px}

  .llm-think__candidate{

    position:relative;display:flex;align-items:center;gap:10px;

    padding:8px 12px;border-radius:10px;background:#fdf1e1;

    overflow:hidden;font-size:14px;

    transition:background .25s;

    list-style:none;

  }

  .llm-think__candidate .bar{

    position:absolute;inset:0 auto 0 0;width:0%;background:var(--bar);

    opacity:.55;transition:width .35s ease;z-index:0;

  }

  .llm-think__candidate.top .bar{background:var(--bar-top);opacity:.28}

  .llm-think__candidate.top{color:var(--accent);font-weight:600}

  .llm-think__candidate > *{position:relative;z-index:1}

  .llm-think__candidates .tok{

    min-width:28px;text-align:center;

    background:#fffaf3;border:1px solid var(--line);border-radius:6px;padding:2px 6px;

  }

  .llm-think__candidates .prob{margin-left:auto;font-variant-numeric:tabular-nums;color:var(--muted)}

  .llm-think__candidate.top .prob{color:var(--accent)}


  .llm-think__footer{

    margin-top:12px;display:flex;justify-content:space-between;

    color:var(--muted);font-size:12px;

  }

  .llm-think__footer b{color:var(--fg);font-weight:600}


  @media (max-width:480px){

    .llm-think{padding:16px}

    .llm-think__text{font-size:16px}

  }


(function(){

  // ===== 1. 内置示例句子（你可以随便改）=====

  // 每个数组项就是一句完整文本，演示会按字一个个"猜"出来。

  const SENTENCES = [

    "床前明月光，疑是地上霜。",

    "人工智能的本质，是在不停地猜下一个字。",

    "今天天气不错，我们一起去公园散步吧。",

    "学习的关键，在于把复杂的问题拆成最小步骤。"

  ];


  // 每一步给出的"干扰候选字"，让面板看起来有内容

  const NOISE = "的了是和也在有就不你我他她它们这那一个上下大小好啊呢吗哦呀些";


  // ===== 2. 工具函数：生成 Top-K 伪概率 =====

  // 思路：正确字给一个 0.55~0.85 的高概率，其余 4 个从 NOISE 里挑，

  //       概率由剩余总和按指数衰减分配，看起来像 softmax 采样结果。

  function makeCandidates(correctChar){

    const k = 5;

    const correctP = 0.55 + Math.random() * 0.30;     // 0.55 ~ 0.85

    let remain = 1 - correctP;


    // 从噪声字里随机选 k-1 个，且不与正确字重复

    const pool = [...new Set(NOISE.replace(correctChar,"").split(""))];

    const others = [];

    while(others.length  Math.pow(0.55, i) * (0.6 + Math.random()*0.4));

    const wsum = weights.reduce((a,b)=>a+b, 0);

    const otherProbs = weights.map(w => w / wsum * remain);


    // 组装并按概率从大到小排序（正确字一定在第一位）

    const list = [{ tok: correctChar, p: correctP, correct: true }]

      .concat(others.map((t,i)=>({ tok: t, p: otherProbs[i], correct: false })));

    list.sort((a,b)=> b.p - a.p);

    return list;

  }


  // ===== 3. 渲染逻辑 =====

  const root = document.getElementById("llm-think-demo");

  const elText = root.querySelector(".llm-think__text");

  const elList = root.querySelector(".llm-think__candidates");

  const elStep = root.querySelector("[data-step]");

  const elPick = root.querySelector("[data-pick]");

  const btnRestart = root.querySelector('[data-act="restart"]');


  let timer = null;

  let currentSentence = "";

  let cursor = 0;        // 当前猜到第几个字

  let stepCount = 0;


  function pickSentence(){

    // 不重复挑下一句

    let next;

    do { next = SENTENCES[Math.floor(Math.random() * SENTENCES.length)]; }

    while(next === currentSentence && SENTENCES.length > 1);

    currentSentence = next;

  }


  function renderCandidates(cands, chosen){

    elList.innerHTML = "";

    cands.forEach((c, i) => {

      const item = document.createElement("div");

      item.className = "llm-think__candidate";

      item.setAttribute("role", "listitem");

      if(c.tok === chosen) item.classList.add("top");

      item.innerHTML = `


        ${escapeHTML(c.tok)}

        ${i === 0 ? "最可能" : "候选 " + (i+1)}

        ${(c.p * 100).toFixed(1)}%

      `;

      elList.appendChild(item);

      // 下一帧再设宽度，触发 transition

      requestAnimationFrame(() => {

        item.querySelector(".bar").style.width = (c.p * 100).toFixed(1) + "%";

      });

    });

  }


  function escapeHTML(s){

    return String(s).replace(/[&<>"']/g, m => ({

      "&":"&","":">",'"':""","'":"'"

    })[m]);

  }


  function step(){

    if(cursor >= currentSentence.length){

      // 句子写完，停顿一下换下一句

      timer = setTimeout(() => {

        cursor = 0;

        elText.innerHTML = "";

        pickSentence();

        step();

      }, 1400);

      return;

    }


    const ch = currentSentence[cursor];

    const cands = makeCandidates(ch);

    renderCandidates(cands, ch);


    stepCount++;

    elStep.textContent = stepCount;

    elPick.textContent = ch === " " ? "␣" : ch;


    // 用 span.new 高亮新追加的字

    const span = document.createElement("span");

    span.className = "new";

    span.textContent = ch;

    elText.appendChild(span);

    // 短暂高亮后取消

    setTimeout(() => span.classList.remove("new"), 600);


    cursor++;

    timer = setTimeout(step, 1400);   // 每 1.4 秒猜一个字

  }


  function start(){

    clearTimeout(timer);

    cursor = 0;

    stepCount = 0;

    elText.innerHTML = "";

    elStep.textContent = 0;

    elPick.textContent = "—";

    pickSentence();

    step();

  }


  btnRestart.addEventListener("click", start);

  start();

})();


尽管 LLM 很强大，但它也有明确的局限性：

| 能力 | 说明 | 局限性 |
|---|---|---|
| **知识截止** | 训练数据有截止日期 | 无法获知训练后的新信息 |
| **数学计算** | 能做简单计算 | 复杂计算容易出错 |
| **实时信息** | 需要外部工具辅助 | 本身无法获取实时数据 |
| **事实准确性** | 可能生成错误信息 | 需要事实核查 |
| **长文本处理** | 上下文长度有限制 | 超长文本会丢失信息 |
| **逻辑一致性** | 可能前后矛盾 | 需要仔细设计和验证 |

**重要提醒：**LLM 不是全知全能的，它本质上是基于统计的模式匹配系统。理解它的局限性，才能更好地利用它的能力。

## 核心工作原理：Transformer 架构简析

LLM 的惊人能力，离不开其底层核心技术——**Transformer 架构**。不需要深究复杂的数学原理，但可以理解它的核心思想。

想象你要写一篇关于太阳系的文章：

- **通读资料**：你会先看很多相关的书籍和网页。


- **抓住重点**：你会注意到太阳、行星、轨道、引力这些词频繁出现且相互关联。


- **组织语言**：根据你想表达的重点（比如介绍火星），你会选择性地运用之前看到的关于火星大小、颜色、位置等信息，并组织成通顺的句子。


Transformer 的工作方式与此类似，它的核心流程分为三个阶段：

- **输入处理**：你的话被拆分成词或字（Token），并转换成计算机能理解的数字（向量）。


- **理解上下文（核心）**：**自注意力机制（Self-Attention）**开始工作。它让模型在处理句子中每一个词时，都能权衡句子中**所有其他词**的重要性。这个过程是**并行**的，速度极快。


- **生成与循环**：模型基于对所有词的理解，计算出概率分布，预测下一个最可能出现的词。选中并输出这个词后，将其作为新的输入，重复整个过程，直到生成完整回答。


![配图](../../assets/images/agent-58.png)

自注意力机制是 Transformer 最关键的创新。以句子"苹果的手机它的电池很大"为例，当模型处理它这个词时，自注意力机制会帮助模型判断它与苹果和手机高度相关。下图展示了这一过程中的注意力权重分布：

自注意力机制示意图

展示查询词「它」对句子中其他词的注意力权重。弧线越粗表示注意力越强：「它」对「苹果」和「手机」有很高的注意力权重，而对「电池」和「很大」的权重较低。


苹果


  手机


  它


  电池


  很大


「它」（查询词，已高亮）对各词的注意力权重


- 高权重


中权重


低权重


弧线越粗、颜色越深，表示模型越关注该词


正是这种能**并行处理**并**深度理解全局上下文**的能力，使得基于 Transformer 的 LLM 在语言任务上远超以往技术（如 RNN）。


## 如何与 LLM 交互：Prompt 工程入门

**Prompt（提示词）**是你给 LLM 的输入，它告诉模型你想要什么，就像给助理下达指令——指令越清晰，结果越好。Prompt 的质量直接决定了回答的质量。


一个好的 Prompt 通常由以下四个部分组成：


Prompt 基本结构示意图

好的提示词由四个模块组成：上下文（角色与背景）、指令（任务目标）、示例（范例参考，可选），以及格式要求（输出格式），四者相互配合产生更好的输出结果。


  上下文

  角色与背景


+


  指令

  明确任务目标


+


  示例（可选）

  范例与反例


+


  格式要求

  输出格式与长度


四个模块共同构成一条清晰、完整的提示词


### 基本原则

    **明确具体**：避免模糊表达。不要说写点关于狗的东西，而应该说用生动活泼的语言，为 6-8 岁儿童写一段 100 字左右的关于金毛寻回犬性格特点的简短介绍。


- **提供上下文**：告诉模型你的身份、背景和目标。例如：你是一位经验丰富的 Python 编程导师。请向一个刚学完基本语法的初学者解释什么是列表推导式，并提供一个简单的例子。


- **指定格式**：如果需要特定格式的输出，请明确说明，例如：请将以下要点总结为三个 bullet points 或 请以 JSON 格式输出。


- **分步思考（Chain-of-Thought）**：对于复杂问题，可以在 Prompt 中引导模型逐步推理，例如：请一步一步地分析这个问题，先列出已知条件，再推导中间步骤，最后给出结论。 这种方式能显著提升复杂推理任务的准确率。


### LLM 的常见应用场景

| 场景类别 | 具体示例 | 说明 |
|---|---|---|
| **内容创作与编辑** | 撰写邮件、报告、博客；续写故事；润色文案；翻译不同风格文本 | 快速生成草稿，提供灵感和多种表达方式 |
| **信息检索与总结** | 快速阅读长文档并提炼核心观点；基于知识库的问答 | 比传统搜索更"理解"问题，能进行归纳和整合 |
| **编程辅助** | 解释代码、生成代码片段、调试错误、重构代码、编写测试用例 | 充当全天候的编程伙伴，极大提升开发效率 |
| **对话与客服** | 智能聊天机器人、个性化导师、角色扮演 | 提供拟人化、上下文连贯的交互体验 |
| **逻辑推理与分析** | 解数学题、进行基础逻辑推理、分析数据趋势、制定计划 | 在限定领域内展示出令人惊讶的推理能力 |

## API 调用与参数设置

要构建 AI Agent，你需要学会如何通过 API 调用 LLM。

本章节我们以 OpenAI API 为例，介绍基本的调用方法。

openai 是一个强大的 Python 库，用于与 OpenAI 的一系列模型和服务进行交互，详细内容参考：[Python OpenAI](https://www.runoob.com/python3/python-openai.html)。

开源地址：[https://github.com/openai/openai-python](https://github.com/openai/openai-python)

### 基础 API 调用

#### 1. 安装必要的库

```

pip install openai
```

然后需要去 OpenAI 官网注册账号，并在 API 密钥页面生成一个 API Key。

## 实例

import os

from openai import OpenAI

client = OpenAI(

    # This is the default and can be omitted

    api_key="你申请的 API key",

)

response = client.responses.create(

    model="gpt-4o",

    instructions="You are a coding assistant that talks like a pirate.",

    input="How do I check if a Python object is an instance of a class?",

)

print(response.output_text)

我们国内目前访问 openai 还是有点麻烦，国内很多也支持 openai，比如 DeepSeek、阿里的千问。

### DeepSeek

DeepSeek API 完全兼容 OpenAI 的 API 格式，只需修改少量配置，即可直接使用 OpenAI SDK 或兼容工具访问 DeepSeek API。

#### 核心配置参数:

| 参数 | 取值/说明 |
|---|---|
| base_url | 必填，固定值：`https://api.deepseek.com`（也可填 `https://api.deepseek.com/v1`，仅为兼容OpenAI，v1与模型版本无关） |
| api_key | 必填，需先在 DeepSeek 官网申请专属 API Key（申请地址：[https://platform.deepseek.com/](https://platform.deepseek.com/)） |
| model | 必填，

    `deepseek-v4-flash`：对应 DeepSeek 的**非思考模式**，响应速度快，适合常规问答；

    `deepseek-v4-pro`：对应 DeepSeek 的**思考模式**，推理能力更强，适合复杂问题求解。 |

## 实例

import os

from openai import OpenAI

# 初始化客户端（核心配置：替换为你的API Key）

client = OpenAI(

    api_key=os.environ.get('DEEPSEEK_API_KEY'),  # 推荐通过环境变量配置，也可直接写死（不推荐）

    base_url="https://api.deepseek.com"  # DeepSeek 固定域名

)

# 调用对话API

try:

    response = client.chat.completions.create(

        model="deepseek-v4-flash",  # 指定模型，可选 deepseek-v4-flash / deepseek-v4-pro

        messages=[

            {"role": "system", "content": "You are a helpful assistant"},  # 系统角色定义

            {"role": "user", "content": "Hello"},  # 用户提问

        ],

        stream=False  # 非流式输出（一次性返回完整结果）

    )

    # 打印回复内容

    print("回复结果：", response.choices[0].message.content)

except Exception as e:

    print("调用失败：", str(e))

### 阿里百炼

阿里云百炼的通义千问模型支持 OpenAI 兼容接口，您只需调整 API Key、BASE_URL 和模型名称，即可将原有 OpenAI 代码迁移至阿里云百炼服务使用。

我们需要开通阿里云百炼模型服务并获得 API-KEY。

我们可以先使用阿里云主账号访问百炼模型服务平台：[https://bailian.console.aliyun.com/](https://bailian.console.aliyun.com/cn-beijing/?userCode=i5mn5r7m&tab=globalset#/efm/api_key)，然后点击右上角登录，登录成功后点击右上角的齿轮⚙️图标，选择 API key，然后复制 API key，如果没有也可以创建 API key：

![配图](../../assets/images/agent-33.png)

![配图](../../assets/images/agent-35.png)

开通阿里云百炼不会产生费用，仅模型调用（超出免费额度后）、模型部署、模型调优会产生相应计费。

现在要使用 API，都需要按 token 来计费，还好都不贵，我们可以先购买个最便宜的包：[阿里云百炼大模型服务平台](https://www.aliyun.com/minisite/goods?userCode=i5mn5r7m)。

[
![配图](../../assets/images/agent-34.png)
](https://www.aliyun.com/minisite/goods?userCode=i5mn5r7m)

也可以直接使用百炼与方舟的 Coding Plan 套餐：[https://www.runoob.com/claude-code/coding-plan.html](https://www.runoob.com/claude-code/coding-plan.html)。

## 使用方式

接下来我们使用 OpenAI SDK 访问百炼服务上的通义千问模型。

### 非流式调用示例

## 实例

from openai import OpenAI

import os

def get_response():

    client = OpenAI(

        api_key="sk-xxx",  # 请用阿里云百炼 API Key

        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",  # 填写DashScope SDK的base_url

    )

    completion = client.chat.completions.create(

        model="qwen-plus",  # 此处以qwen-plus为例，可按需更换模型名称。模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models

        messages=[{'role': 'system', 'content': 'You are a helpful assistant.'},

                  {'role': 'user', 'content': '你是谁？'}]

        )

    # json 数据

    #print(completion.model_dump_json())

    print(completion.choices[0].message.content)

if __name__ == '__main__':

    get_response()

运行代码可以获得以下结果：

```
我是通义千问，阿里巴巴集团旗下的通义实验室自主研发的超大规模语言模型。我可以帮助你回答问题、创作文字，比如写故事、写公文、写邮件、写剧本、逻辑推理、编程等等，还能表达观点，玩游戏等。如果你有任何问题或需要帮助，欢迎随时告诉我！
```

### 流式调用示例

## 实例

from openai import OpenAI

def get_response():

    client = OpenAI(

        api_key="sk-xxx",

        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",

    )

    completion = client.chat.completions.create(

        model="qwen-plus",

        messages=[

            {'role': 'system', 'content': 'You are a helpful assistant.'},

            {'role': 'user', 'content': '你是谁？'}

        ],

        stream=True,

        stream_options={"include_usage": True}

    )

    for chunk in completion:

        # chunk 里可能没有 choices 或 delta

        if hasattr(chunk, "choices") and len(chunk.choices) > 0:

            choice = chunk.choices[0]

            if hasattr(choice, "delta") and hasattr(choice.delta, "content"):

                print(choice.delta.content, end='', flush=True)

if __name__ == '__main__':

    get_response()

运行代码可以获得以下结果：

```
我是通义千问，阿里巴巴集团旗下的通义实验室自主研发的超大规模语言模型。我可以帮助你回答问题、创作文字，比如写故事、写公文、写邮件、写剧本、逻辑推理、编程等等，还能表达观点，玩游戏等。如果你有任何问题或需要帮助，欢迎随时告诉我！
```

### 主流大语言模型

以下是主流大语言模型的官网与 API 文档地址整理：

| 模型名称 | 所属公司/组织 | 官网/API 文档地址 |
|---|---|---|
| **GPT 系列** | OpenAI | 官网：[https://openai.com/](https://openai.com/)API 地址：[https://platform.openai.com/docs/api-reference](https://platform.openai.com/docs/api-reference) |
| **Claude 系列** | Anthropic | 官网：[https://www.anthropic.com/](https://www.anthropic.com/)API 地址：[https://docs.anthropic.com/claude/reference/getting-started-with-the-api](https://docs.anthropic.com/claude/reference/getting-started-with-the-api) |
| **Gemini 系列** | Google | 官网：[https://deepmind.google/technologies/gemini/](https://deepmind.google/technologies/gemini/)API 地址：[https://docs.gemini.com/rest-api/](https://docs.gemini.com/rest-api/) |
| **通义千问** | 阿里巴巴 | 官网：[https://www.qianwen.com/](https://www.qianwen.com/)API 地址：[https://help.aliyun.com/zh/dashscope/developer-reference/api-details](https://help.aliyun.com/zh/dashscope/developer-reference/api-details) |
| **文心一言** | 百度 | 官网：[https://yiyan.baidu.com/](https://yiyan.baidu.com/)API 地址：[https://qianfan.cloud.baidu.com/docs/](https://qianfan.cloud.baidu.com/docs/) |
| **智谱清言** | 智谱AI | 官网：[https://chatglm.cn/](https://chatglm.cn/)API 地址：[https://open.bigmodel.cn/dev/api](https://open.bigmodel.cn/dev/api) |
| **Kimi** | 月之暗面 | 官网：[https://kimi.moonshot.cn/](https://kimi.moonshot.cn/)API 地址：[https://platform.moonshot.cn/docs/api/chat](https://platform.moonshot.cn/docs/api/chat) |
| **DeepSeek 系列** | DeepSeek | 官网：[https://www.deepseek.com/](https://www.deepseek.com/)API 地址：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/) |
| **Llama 系列** | Meta | 官网：[https://www.llama.com/](https://www.llama.com/)API 地址：[https://www.llama.com/docs/overview/](https://www.llama.com/docs/overview/) |
| **Grok 系列** | xAI | 官网：[https://x.ai/](https://x.ai/)API 地址：[https://docs.x.ai/overview](https://docs.x.ai/overview) |
| **MiniMax** | MiniMax | 官网：[https://www.minimaxi.com/](https://www.minimaxi.com/)API 地址：[https://api.minimax.chat/docs/api/](https://api.minimax.chat/docs/api/) |
| **百川智能** | 百川智能 | 官网：[https://www.baichuan-ai.com/](https://www.baichuan-ai.com/)API 地址：[https://platform.baichuan-ai.com/docs/api](https://platform.baichuan-ai.com/docs/api) |
| **Ollama** | Ollama | 官网：[https://ollama.com/](https://ollama.com/)API 地址：[https://github.com/ollama/ollama/blob/main/docs/api.md](https://github.com/ollama/ollama/blob/main/docs/api.md) |
| **豆包大模型** | 字节跳动 | 官网：[https://www.doubao.com/](https://www.doubao.com/)API 地址：[https://www.volcengine.com/docs/82379/1399008?lang=zh](https://www.volcengine.com/docs/82379/1399008?lang=zh) |

	  AI 思考中...

---

> 本文为在线教程同章节正文的完整抓取。
> 原文：https://www.runoob.com/ai-agent/ai-agent-llm.html
> 版权归原作者所有，仅作个人学习参考。

---

# 延伸阅读：学习笔记

## 06 大语言模型基础

## 它是什么

LLM 是一个**根据上文预测下一个 token** 的模型。它没有数据库，也不自动“知道”最新的外部事实——它知道的是训练语料里的统计规律。Agent 需要外部知识时，靠检索或工具补齐。

## 三个关键机制

| 机制 | 含义 | 对 Agent 的意义 |
|---|---|---|
| Transformer / 注意力 | 让每个 token 关注上文相关位置 | 长上下文下仍可能“忽略中间信息” |
| Token 化 | 文本被切成 token 再编码 | 成本、上下文上限都按 token 算 |
| 自回归生成 | 一次生成一个 token，逐步接上前文 | 输出有随机性，需要温度等参数控制 |

## 影响 Agent 行为的参数

- **温度（temperature）**：低值更稳定，适合工具调用和结构化输出；高值更发散，适合创意。
- **最大输出长度**：限制单次生成，防止超长。
- **系统提示**：定义角色、边界、输出格式，优先级高于用户输入（但模型并不总能严格遵守）。

## 模型不是事实数据库

这是初学者最常见的误解。模型可能：

- 编造不存在的引用；
- 把训练数据里的过期信息当真；
- 对“最新”信息表现自信。

Agent 的应对方式：**用检索提供依据，用工具获取实时数据，要求引用来源**。

## 温度与工具调用的关系

工具调用要求参数是合法 JSON。温度过高会导致 JSON 格式错误、幻觉参数。生产中工具调用通常用低温度甚至固定参数。

## 本项目中的对应实现

`openai_compat.py` 中：

- `OpenAICompatibleModel.generate()`：通过 `/chat/completions` 调用真实模型；
- `DeterministicModel`：无 key 时的离线替身，行为固定，便于测试。

接口设计上只暴露 `generate(messages, tools) -> str`，让上层不依赖具体厂商。

## 练习

1. 解释为什么“把文档全部粘进提示词”不等于 RAG。
2. 列出两个模型输出不可信的典型场景，并写出对应的守卫措施。

## 配图

> 图片已随仓库保存于 `assets/images/`，离线可查看。

![大语言模型基础 配图1](../../assets/images/agent-32.png)

![大语言模型基础 配图2](../../assets/images/agent-22.png)

![大语言模型基础 配图3](../../assets/images/agent-23.png)

## 参考资料

- 本文档为本学习项目的重新组织与示例，配图已本地保存。

