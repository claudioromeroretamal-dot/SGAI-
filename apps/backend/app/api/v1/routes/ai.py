from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.ai import (
    AssistantAnswer,
    AssistantQuestion,
    DocumentSummaryRequest,
    DocumentSummaryResponse,
)
from app.services.assistant_service import AssistantService

router = APIRouter()
service = AssistantService()


@router.post("/ask", response_model=AssistantAnswer)
def ask_assistant(payload: AssistantQuestion, db: Session = Depends(get_db)) -> AssistantAnswer:
    return service.ask(db=db, question=payload.question, module=payload.module)


@router.post("/summarize-document", response_model=DocumentSummaryResponse)
def summarize_document(payload: DocumentSummaryRequest) -> DocumentSummaryResponse:
    return service.summarize_document(title=payload.title, content=payload.content)
