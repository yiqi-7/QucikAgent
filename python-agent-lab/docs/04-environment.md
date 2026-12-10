# 04 Python 智能体环境配置

学习项目只依赖 Python 标准库，使用 `pyproject.toml` 声明包信息。生产环境应固定 Python 版本、锁定依赖、配置超时和日志级别，并通过密钥管理服务提供凭证。

入口：`Settings.from_env()` 和 `OpenAICompatibleConfig.from_env()`。设置 `AI_API_KEY`、`AI_BASE_URL`、`AI_MODEL` 后可调用 `/chat/completions`；配置读取不会打印或持久化密钥。未设置 key 时默认用 deterministic mock。

练习：设置 `AGENT_MODEL` 和 `AGENT_TIMEOUT`，观察 `Settings.from_env()`。

## 原教程参考

- 原文：[Python 智能体环境配置](https://www.runoob.com/ai-agent/ai-agent-python-setup.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
