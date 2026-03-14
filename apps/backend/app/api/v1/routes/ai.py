from fastapi import APIRouter

from app.schemas.ai import AssistantAnswer, AssistantQuestion
from app.services.assistant_service import AssistantService

router = APIRouter()
service = AssistantService()


@router.post("/ask", response_model=AssistantAnswer)
def ask_assistant(payload: AssistantQuestion) -> AssistantAnswer:
    return service.ask(payload.question)
