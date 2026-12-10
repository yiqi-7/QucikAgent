# 14 Hugging Face Transformers

## 它是什么

`transformers` 是加载预训练模型（tokenizer + 权重）的 Python 库，提供 `pipeline`、`AutoModel`、`AutoTokenizer` 等接口。它本身不是 Agent 框架，而是“模型层”的一种实现。

## 在 Agent 架构中的位置

```
编排层（Agent loop）
   → 模型层（ModelProvider）
        ├─ OpenAICompatibleModel（远程 API）
        └─ TransformersProvider（本地模型）  ← 本章
```

把本地模型隔离在适配器里，业务代码就不需要知道模型是远程还是本地。

## 适配器契约

```python
class TransformersProvider:
    def generate(self, messages, tools) -> str:
        prompt = self.tokenizer.apply_chat_template(messages, tokenize=False)
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        output = self.model.generate(**inputs, max_new_tokens=self.max_new_tokens)
        text = self.tokenizer.decode(output[0][inputs["input_ids"].shape[-1]:], skip_special_tokens=True)
        return text.strip()
```

要点：

- 用 `apply_chat_template` 保证格式与模型训练时一致；
- 截断输入以适应上下文窗口；
- 只解码新生成的 token；
- 设 `max_new_tokens` 上限。

## 资源与许可

| 问题 | 注意 |
|---|---|
| 显存 | 7B 模型通常需要 14–16 GB（fp16），可量化 |
| 许可 | 模型有各自的 license，商用前确认 |
| 下载 | 首次加载需要网络与磁盘空间 |
| 离线 | 可设置 `HF_HOME` 与离线模式 |

## 为什么本项目不默认加载它

下载大模型会让“下载即运行”失败，也让测试变慢。因此默认用 `DeterministicModel`，Transformers 作为可选扩展。

## 练习

1. 写一个 `TransformersProvider` 的输入输出契约测试（用假 tokenizer/model）。
2. 设计无 GPU 时的降级方案。

## 原教程配图

> 图片托管在原教程站点，若无法加载请直接打开下方原文链接查看。

![Hugging Face Transformers 配图1](https://www.runoob.com/wp-content/uploads/2026/05/runoob-cf08ae6f-a6fc-4a1b-8977-364df.png)

## 原教程参考

- 原文：[Hugging Face Transformers](https://www.runoob.com/ai-agent/hugging-face-transformers.html)
- 栏目：[Python 实现智能体](https://www.runoob.com/ai-agent/ai-agent-tutorial.html)
- 说明：本文档为本学习项目的重新组织与示例，不是原站逐字复制。
