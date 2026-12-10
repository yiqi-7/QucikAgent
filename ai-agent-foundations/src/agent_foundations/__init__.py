"""离线 AI Agent 基础教学实现。"""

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
