from uuid import uuid4

from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class PlanningMonthlySpendModel(Base):
    __tablename__ = "planning_monthly_spend"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    period: Mapped[str] = mapped_column(String(7), index=True)  # YYYY-MM
    category: Mapped[str] = mapped_column(String(120), index=True)
    planned_usd: Mapped[float] = mapped_column(Float)
    actual_usd: Mapped[float] = mapped_column(Float)
    savings_usd: Mapped[float] = mapped_column(Float, default=0)
    year: Mapped[int] = mapped_column(Integer, index=True)
