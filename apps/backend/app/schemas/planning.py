from datetime import date

from pydantic import BaseModel


class PlanningItem(BaseModel):
    id: str
    initiative: str
    category: str
    budget_usd: float
    start_date: date
    owner: str
    risk_level: str


class PlanningKpi(BaseModel):
    total_planned_spend_usd: float
    total_actual_spend_usd: float
    savings_ytd_usd: float
    initiatives_at_risk: int


class PlanningSpendAnalysisItem(BaseModel):
    period: str
    category: str
    planned_usd: float
    actual_usd: float
    savings_usd: float


class PlanningTrendPoint(BaseModel):
    period: str
    planned_usd: float
    actual_usd: float


class PlanningAlert(BaseModel):
    code: str
    title: str
    severity: str
    status: str
    owner: str


class PlanningProjection(BaseModel):
    scenario: str
    quarter: str
    projected_spend_usd: float
    projected_savings_usd: float


class PlanningRecommendation(BaseModel):
    priority: str
    title: str
    rationale: str
    expected_impact_usd: float


class PlanningInsights(BaseModel):
    recommendations: list[PlanningRecommendation]
