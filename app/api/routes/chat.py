from fastapi import APIRouter
from pydantic import BaseModel

from app.ai.chat import handle_user_query

router = APIRouter(
    prefix="/chat",
    tags=["AI Chat"]
)


class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    question: str
    answer: str


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    AI Customer Support Chat Endpoint
    """

    answer = handle_user_query(request.message)

    return ChatResponse(
        question=request.message,
        answer=answer,
    )