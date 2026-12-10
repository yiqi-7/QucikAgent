# 14 Hugging Face Transformers

Transformers 库可加载本地或远程模型、tokenizer 和 pipeline。接入时应把具体模型 SDK 隔离在 `ModelProvider` 适配器中，避免业务 Agent 与模型库强耦合。

本项目不下载模型，使用 `DeterministicModel` 保证离线可运行。接入 Transformers 时要额外处理模型文件、显存、量化、许可、批处理和 tokenizer 预算。

练习：设计 `TransformersProvider.generate()` 的输入输出契约，并为没有 GPU 的环境提供 fallback。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![Hugging Face Transformers 配图1](https://www.runoob.com/wp-content/uploads/2026/05/runoob-cf08ae6f-a6fc-4a1b-8977-364df.png)

## 原教程参考

- 原文：[Hugging Face Transformers](https://www.runoob.com/ai-agent/hugging-face-transformers.html)
- 栏目：[AI Agent 教程](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
