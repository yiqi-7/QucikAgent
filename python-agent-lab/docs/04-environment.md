# 04 Python 智能体环境配置

## 最小环境

- Python 3.11+（本项目使用了 `X | None` 等语法）
- 无需第三方依赖即可运行核心代码
- 可选虚拟环境隔离

```powershell
cd python-agent-lab
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONPATH = "src"
python examples\run_demo.py
```

## 为什么用 PYTHONPATH 而不是先 pip install

教学项目希望“下载即可运行”。设置 `PYTHONPATH=src` 不需要构建安装。正式使用时再：

```powershell
pip install -e .
python-agent-lab "问题"
```

## 配置项与来源

| 变量 | 作用 | 默认 |
|---|---|---|
| `AI_API_KEY` | 模型密钥 | 空（使用 mock） |
| `AI_BASE_URL` | 接口根地址 | `https://api.openai.com/v1` |
| `AI_MODEL` | 模型名 | 空（有 key 时必填） |
| `AI_TIMEOUT_SECONDS` | 请求超时 | 60 |
| `AI_USE_MOCK` | 强制离线 | 空 |

## 密钥处理

- 只从环境变量读取，不写进代码、不写进 `.env` 提交到仓库；
- `.gitignore` 忽略 `.env`、`.env.*`，只保留空的 `.env.example`；
- 配置对象的 `api_key` 字段设置了 `repr=False`，避免日志打印时泄露；
- 生产环境应使用密钥管理服务，而不是开发者本机环境变量。

## 配置校验

`OpenAICompatibleConfig.from_env()` 会检查：

- 有 key 但没配模型名 → 明确报错，而不是静默失败；
- `AI_BASE_URL` 不是 http/https → 报错；
- 超时非数字或非正数 → 报错。

## 运行模式

| 场景 | 方式 |
|---|---|
| 学习/测试 | 不设置 key，走 `DeterministicModel` |
| 本地调试真实模型 | 设置三个变量 |
| 强制离线 | `AI_USE_MOCK=true` |

## 练习

1. 设置 `AI_MODEL` 但不设置 key，观察 CLI 的行为并解释原因。
2. 写出你会如何把密钥从环境变量迁移到密钥管理服务。

## 原教程参考

- 原文：[Python 智能体环境配置](https://www.runoob.com/ai-agent/ai-agent-python-setup.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
