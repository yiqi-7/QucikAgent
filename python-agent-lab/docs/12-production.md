# 12 生产部署与工程化

生产 Agent 需要配置管理、结构化日志、重试、超时、幂等、指标、追踪、限流和回滚。`RetryPolicy` 只示范瞬时故障重试，业务错误不能盲目重试。

入口：`Settings`、`JsonLogger`、`RetryPolicy`。

练习：给每次 run 增加 trace_id，并记录模型、工具和检索耗时。

## 原教程参考

- 原文：[生产部署与工程化](https://www.runoob.com/ai-agent/production-deployment.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
