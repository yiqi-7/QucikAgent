# 10 多模态 Agent

## 核心问题：如何表示媒体

多模态 Agent 不是“把图片丢给模型”，而是先把媒体变成**可引用、可审计的 observation**。

```python
MediaInput("img-001", "image/png", "s3://bucket/a.png", width=800, height=600)
```

字段设计要考虑：

| 字段 | 为什么需要 |
|---|---|
| media_id | 引用与去重 |
| mime_type | 决定处理方式 |
| uri | 定位内容（不是内容本身） |
| 尺寸/时长 | 成本估算与降采样依据 |
| 哈希 | 缓存、完整性校验 |
| 来源 | 权限与审计 |

## 处理流水线

```
上传 → 校验（类型、大小、哈希）→ 存储 → 预处理（压缩/抽帧/转写）
     → 生成 observation → 进入规划器 → 仅在需要时送模型
```

## 成本控制

- 图像按分辨率计费，先降采样；
- 视频抽关键帧，而不是逐帧；
- 相同哈希的媒体复用处理结果。

## 安全要点

- 不可信 URL 不能由服务端直接拉取（SSRF）；
- 图片可能含隐私信息，进入外部模型前需评估；
- 多模态输出（生成图/语音）涉及版权与误导风险。

## 本项目中的对应实现

`src/python_agent_lab/multimodal.py` 的 `MediaInput.as_observation()` 输出结构化字典。它有意保持最小：不读取文件、不联网，只负责表示。

上层可以把这个 observation 拼进消息，交给支持多模态的 `ModelProvider`。

## 练习

1. 为音频增加 `duration_seconds`，并设定“超过 10 分钟拒绝处理”的规则。
2. 设计缓存键：用哪些字段组合可以避免重复处理同一张图？

## 原教程参考

- 原文：[多模态 Agent](https://www.runoob.com/ai-agent/multimodal-agent.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
