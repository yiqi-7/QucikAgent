# 09 工具与外部集成

外部集成要隔离 transport、鉴权、重试、超时和错误映射。`HttpAdapter` 要求调用者显式注入 transport，因此 demo 不会意外联网，也便于测试 mock。

练习：注入一个返回 429 的 transport，配合 `RetryPolicy` 做退避测试。

## 原教程参考

- 原文：[工具与外部集成](https://www.runoob.com/ai-agent/tools-integration.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
