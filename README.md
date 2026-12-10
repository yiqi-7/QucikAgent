# QucikAgent

AI Agent 学习仓库：一个目录、28 章完整教程文档（每章含原文正文 + 学习笔记）、两套可运行代码。

| 板块 | 章节 | 代码 | 内容 |
|---|---|---|---|
| 理论基础 | 01–14 | `src/agent_foundations/` | Agent 概念、架构、LLM、多模态、提示词、Token、推理规划、向量数据库、RAG、上下文工程、Agent 架构 |
| Python 工程实践 | 15–28 | `src/agent_foundations/lab/` | 从零实现 Agent、工具调用、记忆、环境配置、问答、规划、RAG、多智能体、外部集成、多模态、评估安全、生产部署、垂直场景、Transformers |

## 快速开始

需要 Python 3.11+，核心代码只使用标准库。

```powershell
cd ai-agent-foundations
$env:PYTHONPATH = "src"

python examples\run_demo.py          # 理论基础示例
python examples\lab_demo.py          # 工程实践示例
python -m unittest discover -s tests # 21 个测试
```

命令行：

```powershell
python -m agent_foundations "请解释 RAG"
python -m agent_foundations.lab "如何处理退款问题？"
```

## 接入真实模型（可选）

支持 OpenAI 兼容的 `/chat/completions` 接口；不设置 key 时使用离线 mock，不会联网。

```powershell
$env:AI_API_KEY = "你的 key"
$env:AI_BASE_URL = "https://你的服务/v1"
$env:AI_MODEL = "你的模型名"
```

key 只从环境变量读取，不写入仓库；`.env` 已在 `.gitignore` 中忽略。配置模板见 `ai-agent-foundations/.env.example`。

## 学习路线

1. 先读第 01–14 章，建立 Agent、LLM、Token、提示词、推理规划、向量数据库、RAG、上下文工程和架构的整体认知。
2. 再读第 15–28 章，跟着代码依次实现 Agent loop、工具调用、记忆、规划、RAG、多 Agent、评估安全与生产化。

## 目录结构

```
QucikAgent/
├── README.md
├── AI_AGENT_LEARNING_PROJECTS.md      # 项目说明与学习指引
├── assets/images/                     # 文档配图（本地保存，PNG，共 68 张）
└── ai-agent-foundations/
    ├── docs/                          # 01–14 理论，15–28 工程实践
    ├── src/agent_foundations/
    │   ├── core.py                    # Token 预算、Prompt 模板、规划、检索、工具
    │   ├── openai_compat.py
    │   ├── cli.py
    │   └── lab/                       # Python Agent 工程实践
    ├── examples/
    ├── tests/
    └── README.md
```

## 说明

- 每章文档包含原文完整正文，末尾附「延伸阅读：学习笔记」，给出代码入口、易错点与练习。
- 原文正文与配图来自公开在线教程，版权归原作者所有，仅作个人学习参考；如权利人提出异议，可通过 Issue 联系移除。
- 配图已下载到仓库，使用相对路径引用，不依赖外部站点。
- 默认 demo 使用确定性 mock，不等同于生产级 tokenizer、向量数据库或安全方案。

## 开源协议

MIT，见 `ai-agent-foundations/LICENSE`。