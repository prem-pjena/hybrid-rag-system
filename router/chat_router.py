from fastapi import APIRouter
from pydantic import BaseModel

from service.llm_service import LLMService

router = APIRouter()
service = LLMService()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(payload: ChatRequest):
    result = service.generate_reply(payload.message)
    return result