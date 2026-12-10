"""多模态输入的轻量抽象：先描述媒体，再交给模型适配器。"""
from dataclasses import dataclass


@dataclass(frozen=True)
class MediaInput:
    media_id: str
    mime_type: str
    uri: str
    width: int | None = None
    height: int | None = None

    def as_observation(self) -> dict[str, object]:
        return {"media_id": self.media_id, "mime_type": self.mime_type, "uri": self.uri,
                "width": self.width, "height": self.height}
