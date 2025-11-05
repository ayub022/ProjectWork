import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from database.chatservice import
from .schema import WSMessage, ChatMessage
from fastapi import APIRouter

chat_router = APIRouter(prefix="/chat", tags=["Chat API"])

service = ChatService()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(title="chat_pi", lifespan=lifespan)


@app.websocket("/ws/{dialog_id}")
async def websocket_endpoint(ws: WebSocket, dialog_id: str):
    await service.connect(dialog_id, ws)
    if dialog_id not in service._queues:
        asyncio.create_task(service._local_listener(dialog_id))

    try:
        while True:
            raw = await ws.receive_text()
            ws_msg = WSMessage.parse_raw(raw)

            if ws_msg.event == "send_message":
                msg = ChatMessage(
                    dialog_id=int(dialog_id),
                    sender_id=ws_msg.payload["sender_id"],
                    text=ws_msg.payload["text"],
                )
                await service.publish_message(dialog_id, msg)

            elif ws_msg.event == "typing":
                await service._broadcast_json(
                    dialog_id,
                    {"event": "typing", "payload": ws_msg.payload},
                    skip_ws=ws,
                )
    except WebSocketDisconnect:
        service.disconnect(dialog_id, ws)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)