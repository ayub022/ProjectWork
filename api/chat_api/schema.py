from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal
import uuid


class WSMessage(BaseModel):
    event: Literal["send_message", "typing", "read", "join", "leave"]
    payload: dict


class ChatMessage(BaseModel):
    dialog_id: int
    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    sender_id: int
    text: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    is_read: bool = False

    class Config:
        from_attributes = True
        