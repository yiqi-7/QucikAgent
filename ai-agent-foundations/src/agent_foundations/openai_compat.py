"""OpenAI 兼容 Chat Completions API 适配器。

适配器只从环境变量读取配置，绝不把 API key 写入源码或日志。没有 key 时，
调用 ``build_model_from_env`` 会返回离线确定性模型。
"""
from __future__ import annotations

from dataclasses import dataclass, field
import json
import os
from typing import Any, Protocol
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class APIConfigurationError(ValueError):
    """API 配置不完整或不合法。"""


class APIRequestError(RuntimeError):
    """API 请求失败或响应格式不符合预期。"""


class ModelProvider(Protocol):
    def generate(self, messages: list[dict[str, str]], tools: list[dict[str, Any]]) -> str: ...


class DeterministicModel:
    """无 key 时使用的离线模型，便于测试和学习。"""

    def generate(self, messages: list[dict[str, str]], tools: list[dict[str, Any]]) -> str:
        user = next((item["content"] for item in reversed(messages) if item["role"] == "user"), "")
        return f"离线 mock 回答：已收到任务“{user}”。"


@dataclass(frozen=True)
class OpenAICompatibleConfig:
    api_key: str = field(repr=False)
    model: str
    base_url: str = "https://api.openai.com/v1"
    timeout_seconds: float = 60.0

    def __post_init__(self) -> None:
        if not self.api_key.strip():
            raise APIConfigurationError("API key 不能为空")
        if not self.base_url.startswith(("https://", "http://")):
            raise APIConfigurationError("AI_BASE_URL 必须以 http:// 或 https:// 开头")
        if not self.model.strip():
            raise APIConfigurationError("模型名不能为空")
        if self.timeout_seconds <= 0:
            raise APIConfigurationError("timeout 必须为正数")
        object.__setattr__(self, "base_url", self.base_url.rstrip("/"))

    @classmethod
    def from_env(cls) -> "OpenAICompatibleConfig":
        api_key = os.getenv("AI_API_KEY") or os.getenv("OPENAI_API_KEY")
        model = os.getenv("AI_MODEL") or os.getenv("OPENAI_MODEL")
        base_url = os.getenv("AI_BASE_URL") or os.getenv("OPENAI_BASE_URL") or "https://api.openai.com/v1"
        timeout = os.getenv("AI_TIMEOUT_SECONDS") or os.getenv("OPENAI_TIMEOUT_SECONDS") or "60"
        if not api_key:
            raise APIConfigurationError("未设置 AI_API_KEY（或 OPENAI_API_KEY）")
        if not model:
            raise APIConfigurationError("已检测到 API key，但未设置 AI_MODEL（或 OPENAI_MODEL）")
        try:
            timeout_seconds = float(timeout)
        except ValueError as exc:
            raise APIConfigurationError("AI_TIMEOUT_SECONDS 必须是数字") from exc
        return cls(api_key=api_key, model=model, base_url=base_url, timeout_seconds=timeout_seconds)


class OpenAICompatibleModel:
    """调用 /chat/completions 的最小同步适配器，使用 Python 标准库。"""

    def __init__(self, config: OpenAICompatibleConfig) -> None:
        self.config = config

    @property
    def endpoint(self) -> str:
        if self.config.base_url.endswith("/chat/completions"):
            return self.config.base_url
        return f"{self.config.base_url}/chat/completions"

    @staticmethod
    def _format_tools(tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
        formatted = []
        for tool in tools:
            function = {
                "name": tool.get("name", ""),
                "description": tool.get("description", ""),
                "parameters": tool.get("parameters", {"type": "object", "properties": {}}),
            }
            formatted.append({"type": "function", "function": function})
        return formatted

    @staticmethod
    def _content_to_text(content: Any) -> str:
        if isinstance(content, str):
            return content
        if isinstance(content, list):
            return "".join(part.get("text", "") for part in content if isinstance(part, dict))
        return str(content)

    def generate(self, messages: list[dict[str, str]], tools: list[dict[str, Any]]) -> str:
        payload: dict[str, Any] = {"model": self.config.model, "messages": messages}
        if tools:
            payload["tools"] = self._format_tools(tools)
        request = Request(
            self.endpoint,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.config.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.config.timeout_seconds) as response:
                body = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise APIRequestError(f"API 返回 HTTP {exc.code}") from exc
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise APIRequestError(f"API 请求失败：{type(exc).__name__}") from exc
        try:
            message = body["choices"][0]["message"]
            return self._content_to_text(message.get("content", ""))
        except (KeyError, IndexError, TypeError) as exc:
            raise APIRequestError("API 响应缺少 choices[0].message.content") from exc


def build_model_from_env() -> ModelProvider:
    """有 key 时连接真实 API，否则返回 mock；可用 AI_USE_MOCK 强制离线。"""
    if os.getenv("AI_USE_MOCK", "").lower() in {"1", "true", "yes"}:
        return DeterministicModel()
    if not (os.getenv("AI_API_KEY") or os.getenv("OPENAI_API_KEY")):
        return DeterministicModel()
    return OpenAICompatibleModel(OpenAICompatibleConfig.from_env())
