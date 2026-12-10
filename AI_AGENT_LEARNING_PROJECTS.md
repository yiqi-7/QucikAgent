# 项目说明

本仓库是一个合并后的 AI Agent 学习项目：28 章文档 + 两套可运行代码，全部位于 `ai-agent-foundations/` 一个目录下。

| 板块 | 章节 | 代码位置 | 定位 |
|---|---|---|---|
| 理论基础 | 01–14 | `src/agent_foundations/` | 概念与原理，配套离线教学 Agent |
| Python 工程实践 | 15–28 | `src/agent_foundations/lab/` | 工程实现，配套可运行 Agent 骨架 |

## 每章结构

每章文档由两部分组成：

1. **原文正文**：完整教程内容，保留原站的小节、表格、代码块和配图；
2. **延伸阅读：学习笔记**：本项目的代码入口、关键权衡、易错点与练习。

配图保存到 `ai-agent-foundations/assets/images/`，文档使用相对路径引用，离线可读。

## 学习顺序

1. 先读 01–14 章，建立 Agent、LLM、Token、提示词、推理规划、向量数据库、RAG、上下文工程与架构的整体认知。
2. 再读 15–28 章，按章节依次实现 Agent loop、工具调用、记忆、规划、RAG、多 Agent、评估安全与生产化。

## 本地运行

```powershell
cd ai-agent-foundations
$env:PYTHONPATH = "src"
python examples\run_demo.py
python examples\lab_demo.py
python -m unittest discover -s tests
```

建议 Python 3.11+。核心代码只使用标准库，不需要 API Key 即可运行。

## 接入真实模型（可选）

支持 OpenAI 兼容的 `/chat/completions` 接口；未设置 key 时使用离线 mock，不会联网。

```powershell
$env:AI_API_KEY = "你的 key"
$env:AI_BASE_URL = "https://你的服务/v1"
$env:AI_MODEL = "你的模型名"
```

key 只从环境变量读取，不写入仓库；`.env`、`.env.*` 已在 `.gitignore` 中忽略，只保留 `.env.example` 模板。

## 许可与来源

- 代码与文档为面向学习的重新组织与示例，采用 MIT License。
- 文档配图保存至 `assets/images/`，以便仓库离线可读；图片版权归原作者所有，仓库仅作学习引用。
- 若权利人认为引用方式不妥，可通过仓库 Issue 联系移除。