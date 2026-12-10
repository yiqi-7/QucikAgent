"""不读取密钥值的最小配置对象；真实部署请使用密钥管理服务。"""
from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    model_name: str = "deterministic-demo"
    timeout_seconds: float = 10.0
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            model_name=os.getenv("AGENT_MODEL", cls.model_name),
            timeout_seconds=float(os.getenv("AGENT_TIMEOUT", cls.timeout_seconds)),
            log_level=os.getenv("AGENT_LOG_LEVEL", cls.log_level),
        )
