from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from services.websocket_manager import manager
import logging

logger = logging.getLogger(__name__)

router = APIRouter(tags=["websockets"])

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # We can also receive commands from the frontend via WS if desired
            data = await websocket.receive_text()
            logger.info(f"Received WS message: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
