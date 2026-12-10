# 迁移说明

本仓库把菜鸟教程 [AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html) 页面中除“智能体工具”外的两个栏目，整理为两个独立学习项目。

| 项目 | 对应栏目 | 说明 |
|---|---|---|
| [ai-agent-foundations](ai-agent-foundations/) | AI Agent 教程（14 章） | 概念与原理，配套离线教学 Agent |
| [python-agent-lab](python-agent-lab/) | Python 实现智能体（14 章） | 工程实践，配套可运行 Agent 骨架 |

“智能体工具”整栏（OpenClaw、Dify、n8n、LangChain、CrewAI、GraphRAG 等）不在本次范围。

## 每章结构

每章文档包含三部分：

1. **核心概念**：该主题的定义、关键权衡与项目内代码入口；
2. **练习**：最小改动实验；
3. **原教程配图与参考**：原站配图链接、对应原文页面和栏目入口。

## 学习顺序

1. 先读 `ai-agent-foundations`，建立 Agent、LLM、Token、提示词、推理规划、向量数据库、RAG、上下文工程与架构的整体认知。
2. 再进入 `python-agent-lab`，按章节依次实现 Agent loop、工具调用、记忆、规划、RAG、多 Agent、评估安全与生产化。

## 本地运行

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

建议 Python 3.11+。两个项目核心代码只使用标准库，不需要 API Key 即可运行。

## 接入真实模型（可选）

两个项目都支持 OpenAI 兼容的 `/chat/completions` 接口；未设置 key 时使用离线 mock，不会联网。

```powershell
$env:AI_API_KEY = "你的 key"
$env:AI_BASE_URL = "https://你的服务/v1"
$env:AI_MODEL = "你的模型名"
```

key 只从环境变量读取，不写入仓库；`.env`、`.env.*` 已在 `.gitignore` 中忽略，只保留 `.env.example` 模板。

## 许可与来源

- 代码与文档为面向学习的重新组织与原创示例，采用 MIT License。
- 原教程标题、章节划分与配图版权归菜鸟教程所有，仓库中仅以链接方式引用，未复制图片文件。