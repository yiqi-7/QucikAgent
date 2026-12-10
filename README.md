# QucikAgent

AI Agent 学习仓库：把菜鸟教程 [AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html) 中除“智能体工具”外的两个栏目，整理为可运行、可测试、可扩展的 Python 学习项目。

| 项目 | 对应栏目 | 内容 |
|---|---|---|
| [ai-agent-foundations](ai-agent-foundations/) | AI Agent 教程 | 14 章理论与概念，配套离线教学 Agent |
| [python-agent-lab](python-agent-lab/) | Python 实现智能体 | 14 章工程实践，配套可替换模型、工具、记忆、RAG、多 Agent |

页面中的“智能体工具”整栏（OpenClaw、Dify、n8n、LangChain、CrewAI 等）未收录。

## 快速开始

需要 Python 3.11+，两个项目核心代码只使用标准库。

```powershell
cd ai-agent-foundations
$env:PYTHONPATH = "src"
python examples\run_demo.py
python -m unittest discover -s tests
```

```powershell
cd python-agent-lab
$env:PYTHONPATH = "src"
python examples\run_demo.py
python -m unittest discover -s tests
```

## 接入真实模型（可选）

两个项目都支持 OpenAI 兼容的 `/chat/completions` 接口；不设置 key 时使用离线 mock，不会联网。

```powershell
$env:AI_API_KEY = "你的 key"
$env:AI_BASE_URL = "https://你的服务/v1"
$env:AI_MODEL = "你的模型名"
```

key 只从环境变量读取，不写入仓库；`.env` 已在 `.gitignore` 中。配置模板见各项目的 `.env.example`。

## 学习路线

1. 先读 `ai-agent-foundations`，理解 Agent、LLM、Token、提示词、推理规划、向量数据库、RAG、上下文工程和 Agent 架构。
2. 再进入 `python-agent-lab`，按章节依次实现 Agent loop、工具调用、记忆、规划、RAG、多 Agent、评估安全和生产化。

每章文档都包含核心概念、本项目代码入口、练习，以及原教程图片与原文出处链接。

## 目录结构

```
QucikAgent/
├── README.md
├── AI_AGENT_LEARNING_PROJECTS.md   # 迁移说明与上传指引
├── ai-agent-foundations/
│   ├── docs/                       # 14 章理论文档
│   ├── src/agent_foundations/      # 教学实现与 OpenAI 兼容适配器
│   ├── examples/  tests/
│   └── README.md
└── python-agent-lab/
    ├── docs/                       # 14 章实践文档
    ├── src/python_agent_lab/       # Agent、工具、记忆、RAG、多 Agent 等
    ├── examples/  tests/
    └── README.md
```

## 说明

- 文档与代码是面向学习的重新组织与原创示例，不是原网页的逐字复制。
- 每章“原教程参考”中给出了对应原文页面和配图链接，便于对照阅读。
- 两个项目均为教学骨架，默认 demo 使用确定性 mock，不等同于生产级 tokenizer、向量数据库或安全方案。

## 开源协议

MIT，见各项目目录下的 `LICENSE`。