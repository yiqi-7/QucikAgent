"""Python Agent 工程实践：从零实现可替换模型、可测试、默认离线的 Agent。

该子包原为独立项目 ``python-agent-lab``，现已合并进 ``agent_foundations``。
"""

from .config import Settings
from .openai_compat import (
    APIConfigurationError,
    APIRequestError,
    OpenAICompatibleConfig,
    OpenAICompatibleModel,
    build_model_from_env,
)
from .evaluation import EvalResult, evaluate_run
from .multimodal import MediaInput
from .core import (
    Agent,
    AgentConfig,
    Chunk,
    DeterministicModel,
    Guardrails,
    HttpAdapter,
    HttpResponse,
    JsonLogger,
    MemoryStore,
    ModelProvider,
    MultiAgentTeam,
    PlanStep,
    RAGIndex,
    RetryPolicy,
    ToolRegistry,
)

__all__ = [
    "Agent", "AgentConfig", "Chunk", "DeterministicModel", "Guardrails", "HttpAdapter",
    "HttpResponse", "JsonLogger", "MemoryStore", "ModelProvider", "MultiAgentTeam",
    "PlanStep", "RAGIndex", "RetryPolicy", "ToolRegistry", "Settings", "EvalResult",
    "evaluate_run", "MediaInput", "APIConfigurationError", "APIRequestError",
    "OpenAICompatibleConfig", "OpenAICompatibleModel", "build_model_from_env",
]