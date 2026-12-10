# QucikAgent

AI Agent 学习仓库：围绕 AI Agent 的基础理论与 Python 工程实践，整理为可运行、可测试、可扩展的两个学习项目。

| 项目 | 定位 | 内容 |
|---|---|---|
| [ai-agent-foundations](ai-agent-foundations/) | 理论与概念 | 14 章，配套离线教学 Agent |
| [python-agent-lab](python-agent-lab/) | 工程实践 | 14 章，配套可替换模型、工具、记忆、RAG、多 Agent |

两个项目互相独立、各自可运行，也可以按顺序连起来学：先理解原理，再动手实现。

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

每章文档都包含核心概念、本项目代码入口、练习和配图；配图已随仓库保存在 `assets/images/`，离线可查看。

## 目录结构

```
QucikAgent/
├── README.md
├── AI_AGENT_LEARNING_PROJECTS.md   # 项目说明与使用指引
├── assets/images/                  # 文档配图（本地保存）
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

- 文档与代码是面向学习的重新组织与示例，不是任何外部网页的逐字复制。
- 文档中的配图已下载到仓库，使用相对路径引用，不依赖外部站点。
- 两个项目均为教学骨架，默认 demo 使用确定性 mock，不等同于生产级 tokenizer、向量数据库或安全方案。

## 开源协议

MIT，见各项目目录下的 `LICENSE`。