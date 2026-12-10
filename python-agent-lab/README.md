# Python Agent Lab

这是“Python 实现智能体”栏目的独立学习项目：从零实现一个可替换模型、可测试、默认离线的 Agent。项目不包含页面中的“智能体工具”整栏，也不要求 API Key。

## 章节路线

| 顺序 | 主题 | 文档 |
|---|---|---|
| 01 | Python 实现 AI Agent | `docs/01-agent.md` |
| 02 | 工具调用 | `docs/02-tools.md` |
| 03 | 记忆系统 | `docs/03-memory.md` |
| 04 | Python 智能体环境配置 | `docs/04-environment.md` |
| 05 | AI Agent 问答实例 | `docs/05-qa.md` |
| 06 | 推理与规划 | `docs/06-planning.md` |
| 07 | RAG 与知识检索 | `docs/07-rag.md` |
| 08 | 多智能体系统 | `docs/08-multi-agent.md` |
| 09 | 工具与外部集成 | `docs/09-integrations.md` |
| 10 | 多模态 Agent | `docs/10-multimodal.md` |
| 11 | 评估、安全与对齐 | `docs/11-evaluation-safety.md` |
| 12 | 生产部署与工程化 | `docs/12-production.md` |
| 13 | 垂直应用场景 | `docs/13-vertical-apps.md` |
| 14 | Hugging Face Transformers | `docs/14-transformers.md` |

## 快速开始

需要 Python 3.11+。核心实现只使用标准库，默认不会联网，也不需要模型密钥。

设置 `AI_API_KEY`、`AI_BASE_URL`、`AI_MODEL` 后，Agent 会调用 OpenAI 兼容的 `/chat/completions`；API key 只从环境变量读取，不写入项目。配置模板见 `.env.example`。没有 key 时自动使用离线 mock。

```powershell
cd python-agent-lab
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONPATH = "src"
python examples\run_demo.py
python -m unittest discover -s tests
```

也可以直接运行 CLI：

```powershell
$env:PYTHONPATH = "src"
python -m python_agent_lab "如何处理退款问题？"

# 可选：接入 OpenAI 兼容 API；key 只保存在当前终端环境中，不要写入源码
$env:AI_API_KEY = "你的 key"
$env:AI_BASE_URL = "https://你的服务/v1"
$env:AI_MODEL = "你的模型名"
python -m python_agent_lab "请解释 RAG"
```

## 代码地图

- `ModelProvider`：真实模型 SDK 的替换边界；`DeterministicModel` 是离线 mock。
- `ToolRegistry`：带 JSON Schema 描述的白名单工具。
- `MemoryStore`：短期会话记忆与可选 JSON 长期记忆。
- `RAGIndex`：标准库实现的可解释检索示例。
- `Agent`：规划、检索、模型调用、guardrail 和记忆写入的最小 loop。
- `MultiAgentTeam`：研究员、审核员等角色的顺序协作。
- `HttpAdapter`：注入 transport 后才执行外部请求，默认没有网络副作用。
- `RetryPolicy`、`JsonLogger`、`Settings`：生产工程骨架。

## 学习建议

每章先运行 demo，再打开对应源码，最后做文档末尾练习。学习时优先替换一个接口：例如把 `DeterministicModel` 换成自己的 `ModelProvider`，但保留 `Agent` 的测试和安全边界。

代码是教学骨架，不等于生产安全认证方案。真实系统还需要供应商 SDK 的超时、鉴权、限流、密钥托管、审计、数据删除和人工升级流程。

## GitHub

本目录自带 `pyproject.toml`、`.gitignore`、测试和 MIT License，可单独初始化 Git 仓库：

```powershell
git init
git add .
git commit -m "feat: add Python agent learning lab"
```

## 来源

章节范围参考 [菜鸟教程 AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html) 页面中的“Python 实现智能体”导航，文档和代码为面向学习的独立重写示例。
