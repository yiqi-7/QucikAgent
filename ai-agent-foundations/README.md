# AI Agent Foundations

面向初学者的 AI Agent 基础学习项目，对应菜鸟教程 AI Agent 页面中“AI Agent 教程”栏目。项目把概念拆成短文档，并用一个**零依赖、可离线、确定性**的教学 Agent 串起来。

> 本项目不包含页面中的“智能体工具”栏目；Python 工程实践请继续学习同级目录的 `python-agent-lab`。

## 你会学到什么

| 顺序 | 主题 | 项目入口 |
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

## 环境

- Python 3.11+
- 核心代码只使用标准库，无 API Key 也能离线运行
- 设置 `AI_API_KEY`、`AI_BASE_URL`、`AI_MODEL` 后，CLI 会通过 OpenAI 兼容的 `/chat/completions` 调用真实模型
- API key 只从环境变量读取，项目不保存 key；配置模板见 `.env.example`
- 可选地用虚拟环境隔离依赖；本项目没有强制依赖

```powershell
cd ai-agent-foundations
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONPATH = "src"
python examples\run_demo.py
python -m unittest discover -s tests

# 可选：接入 OpenAI 兼容 API（PowerShell）；只在当前终端设置，不保存进仓库
$env:AI_API_KEY = "你的 key"
$env:AI_BASE_URL = "https://你的服务/v1"
$env:AI_MODEL = "你的模型名"
python -m agent_foundations "请解释 RAG"
```

## Demo 做了什么

`examples/run_demo.py` 会依次展示：

1. 用字符近似计数计算 Token 预算；
2. 用安全的 Prompt 模板生成任务；
3. 用简单规划器把问题拆成步骤；
4. 在内存向量索引中检索知识并拼装 RAG 上下文；
5. 截断上下文，避免超过窗口；
6. 通过工具接口执行一个白名单工具；
7. 输出可复现的最终答案。

源码入口是 [`src/agent_foundations/core.py`](src/agent_foundations/core.py)，命令行入口是 [`src/agent_foundations/cli.py`](src/agent_foundations/cli.py)。这些实现用于理解边界，不能替代生产级 tokenizer、向量数据库或模型 SDK。

## 学习方式

每章先读“核心概念”，再运行 demo，最后完成文档末尾的练习。建议每次只改一个变量：例如把 `max_tokens` 调小、增加一条知识、禁用一个工具，观察 Agent 的行为如何变化。

## GitHub 建议

项目已经带有 `.gitignore` 和 `pyproject.toml`，可直接作为独立仓库上传：

```powershell
git init
git add .
git commit -m "feat: add AI agent foundations learning project"
```

## 来源与边界

章节划分参考 [菜鸟教程 AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html) 的导航。这里的文章、代码和练习是为学习而重新编写的示例，不复制原站图片或页面排版。
