# AI Agent Foundations

一个仓库、两个学习板块，共 28 章：

| 板块 | 章节 | 内容 | 代码 |
|---|---|---|---|
| 理论基础 | 01–14 | Agent 概念、架构、LLM、多模态、提示词、Token、推理规划、向量数据库、RAG、上下文工程、Agent 架构 | `src/agent_foundations/` |
| Python 工程实践 | 15–28 | 从零实现 Agent、工具调用、记忆、环境配置、问答、规划、RAG、多智能体、外部集成、多模态、评估安全、生产部署、垂直场景、Transformers | `src/agent_foundations/lab/` |

## 章节索引

### 理论基础

| # | 主题 | 文档 |
|---|---|---|
| 01 | Agent 简介 | `docs/01-intro.md` |
| 02 | 核心组件 | `docs/02-components.md` |
| 03 | 术语 | `docs/03-terminology.md` |
| 04 | 工作原理 | `docs/04-working-principle.md` |
| 05 | AI 底层架构 | `docs/05-architecture.md` |
| 06 | 大语言模型基础 | `docs/06-llm.md` |
| 07 | 大模型多模态 | `docs/07-multimodal.md` |
| 08 | 提示词工程 | `docs/08-prompt-engineering.md` |
| 09 | Token | `docs/09-token.md` |
| 10 | 推理与规划 | `docs/10-reasoning-planning.md` |
| 11 | 向量数据库 | `docs/11-vector-database.md` |
| 12 | RAG 与知识检索 | `docs/12-rag.md` |
| 13 | Agent 上下文工程 | `docs/13-context-engineering.md` |
| 14 | Agent 架构 | `docs/14-agent-architecture.md` |

### Python 工程实践

| # | 主题 | 文档 |
|---|---|---|
| 15 | Python 实现 AI Agent | `docs/15-agent.md` |
| 16 | 工具调用 | `docs/16-tools.md` |
| 17 | 记忆系统 | `docs/17-memory.md` |
| 18 | Python 智能体环境配置 | `docs/18-environment.md` |
| 19 | AI Agent 问答实例 | `docs/19-qa.md` |
| 20 | 推理与规划 | `docs/20-planning.md` |
| 21 | RAG 与知识检索 | `docs/21-rag.md` |
| 22 | 多智能体系统 | `docs/22-multi-agent.md` |
| 23 | 工具与外部集成 | `docs/23-integrations.md` |
| 24 | 多模态 Agent | `docs/24-multimodal.md` |
| 25 | 评估、安全与对齐 | `docs/25-evaluation-safety.md` |
| 26 | 生产部署与工程化 | `docs/26-production.md` |
| 27 | 垂直应用场景 | `docs/27-vertical-apps.md` |
| 28 | Hugging Face Transformers | `docs/28-transformers.md` |

## 环境

- Python 3.11+
- 核心代码只使用标准库，无 API Key 也能离线运行
- 设置 `AI_API_KEY`、`AI_BASE_URL`、`AI_MODEL` 后，CLI 会通过 OpenAI 兼容的 `/chat/completions` 调用真实模型
- API key 只从环境变量读取，项目不保存 key；配置模板见 `.env.example`

```powershell
cd ai-agent-foundations
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONPATH = "src"

# 理论基础 demo
python examples\run_demo.py
python -m agent_foundations "请解释 RAG"

# Python 工程实践 demo
python examples\lab_demo.py
python -m agent_foundations.lab "如何处理退款问题？"

# 全部测试
python -m unittest discover -s tests
```

## 代码结构

```
ai-agent-foundations/
├── docs/                          # 28 章文档
├── examples/
│   ├── run_demo.py                # 理论基础示例
│   └── lab_demo.py                # 工程实践示例
├── src/agent_foundations/
│   ├── core.py                    # Token 预算、Prompt 模板、规划、检索、工具
│   ├── openai_compat.py           # OpenAI 兼容适配器（理论板块）
│   ├── cli.py
│   └── lab/                       # Python Agent 工程实践
│       ├── core.py                # Agent、工具、记忆、RAG、多 Agent、重试
│       ├── openai_compat.py       # 真实模型适配器
│       ├── evaluation.py          # 离线评估
│       ├── multimodal.py          # 多模态输入
│       ├── config.py              # 环境配置
│       └── cli.py
└── tests/                         # 21 个单元测试
```

## 文档结构

每章文档 = 原文完整正文（保留小节、表格、代码块、配图）+ 文末「延伸阅读：学习笔记」。

配图保存在 `assets/images/`（25 张 PNG + 11 张 SVG）。

## 来源与边界

- 每章文档包含原文完整正文，末尾附「延伸阅读：学习笔记」，给出代码入口、易错点与练习。
- 原文与配图来自公开在线教程，版权归原作者所有，仅作个人学习参考；如权利人提出异议，可通过 Issue 联系移除。
- 代码是教学骨架，默认 demo 使用确定性 mock，不等同于生产级 tokenizer、向量数据库或安全方案。