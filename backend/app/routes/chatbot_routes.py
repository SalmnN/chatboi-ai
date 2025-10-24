from fastapi import APIRouter
from pydantic import BaseModel
from app.services.chatbot_service import get_bot_response

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/")
async def chat(request: ChatRequest):
    reply = get_bot_response(request.message)
    return {"reply": reply}
