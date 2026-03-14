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
