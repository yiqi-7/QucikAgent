"""AI Agent 学习项目：理论基础（本包）与 Python 工程实践（``lab`` 子包）。"""

from __future__ import annotations

from .openai_compat import (
    APIConfigurationError,
    APIRequestError,
    OpenAICompatibleConfig,
    OpenAICompatibleModel,
    build_model_from_env,
)
from .core import (
    AgentConfig,
    AgentDemo,
    Document,
    InMemoryVectorIndex,
    PromptTemplate,
    SimplePlanner,
    TokenBudget,
    ToolRegistry,
    build_rag_context,
)

__all__ = [
    "AgentConfig",
    "AgentDemo",
    "Document",
    "InMemoryVectorIndex",
    "PromptTemplate",
    "SimplePlanner",
    "TokenBudget",
    "ToolRegistry",
    "build_rag_context",
    "APIConfigurationError",
    "APIRequestError",
    "OpenAICompatibleConfig",
    "OpenAICompatibleModel",
    "build_model_from_env",
]
