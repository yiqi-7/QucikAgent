# 09 工具与外部集成

## 外部集成的五道关

```
URL 校验 → 鉴权 → 超时 → 重试（带退避）→ 响应校验与错误映射
```

任何一环缺失，都可能变成线上事故。

## 为什么本项目默认不联网

教学项目如果默认发起真实请求，会导致：

- 测试不可重复；
- 无意中产生费用；
- 泄露测试数据。

因此 `HttpAdapter` 要求**显式注入 transport**，没有注入就抛 `RuntimeError`。测试中用假 transport 验证逻辑。

```python
fake = lambda method, url, payload: HttpResponse(200, '{"ok": true}')
HttpAdapter(fake).request("POST", "https://example.test/events", {"kind": "demo"})
```

## URL 安全

- 只接受 `http`/`https`；
- 生产环境还要防止 SSRF：禁止内网地址、限制重定向次数、解析 DNS 后再次校验。

## 重试策略

`RetryPolicy` 只做最简单的指数退避。生产规则：

| 错误类型 | 是否重试 |
|---|---|
| 连接超时、5xx | 重试 |
| 429 限流 | 重试并遵守 Retry-After |
| 400 参数错误 | 不重试 |
| 401/403 | 不重试，检查凭据 |

盲目重试非幂等操作（如支付）会造成重复扣款。

## 响应处理

- 校验状态码；
- 限制响应体大小；
- 只解析预期字段，不把原始响应整个塞进上下文。

## 练习

1. 注入一个返回 429 的 transport，配合 `RetryPolicy` 写测试。
2. 写出三个必须禁止重试的操作场景。

## 原教程参考

- 原文：[AI Agent 工具与外部集成](https://www.runoob.com/ai-agent/tools-integration.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
