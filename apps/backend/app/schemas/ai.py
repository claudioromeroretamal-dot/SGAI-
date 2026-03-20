from pydantic import BaseModel


class AssistantQuestion(BaseModel):
    question: str
    module: str | None = None


class ModuleAnswer(BaseModel):
    module: str
    summary: str
    findings: list[str]


class AssistantAnswer(BaseModel):
    answer: str
    module_responses: list[ModuleAnswer]
    detected_risks: list[str]
    detected_expirations: list[str]
    suggested_actions: list[str]
    source: str


class DocumentSummaryRequest(BaseModel):
    title: str
    content: str


class DocumentSummaryResponse(BaseModel):
    title: str
    summary: str
    key_points: list[str]
    risks: list[str]
    actions: list[str]
