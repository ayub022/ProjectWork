from database.chatservice import ChatService
from fastapi import WebSocket


class ConnectionManager:
    """
    Простой менеджер WebSocket-соединений.
    Внутри хранит экземпляр ChatService и проксирует вызовы connect/disconnect.
    """

    def __init__(self, chat_service: ChatService):
        self.cs = chat_service

    async def connect(self, dialog_id: str, websocket: WebSocket):
        """Принять клиента и зарегистрировать его в ChatService."""
        await self.cs.connect(dialog_id, websocket)

    def disconnect(self, dialog_id: str, websocket: WebSocket):
        """Отключить клиента."""
        self.cs.disconnect(dialog_id, websocket)