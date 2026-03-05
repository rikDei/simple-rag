from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.models.chat_models import UserMessage
from app.services.agent_service import agent_service

agent_router = APIRouter(prefix="/model", tags=["Model"])


@agent_router.post("/chat",)
async def invoke_model(service: agent_service, payload: UserMessage):
    return StreamingResponse(service.chat(payload), media_type="text/event-stream")
