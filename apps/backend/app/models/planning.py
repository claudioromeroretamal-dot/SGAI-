from datetime import date
from uuid import uuid4

from sqlalchemy import Date, Float, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class PlanningItemModel(Base):
    __tablename__ = "planning_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    initiative: Mapped[str] = mapped_column(String(255))
    category: Mapped[str] = mapped_column(String(120), index=True)
    budget_usd: Mapped[float] = mapped_column(Float)
    start_date: Mapped[date] = mapped_column(Date)
    owner: Mapped[str] = mapped_column(String(120))
    risk_level: Mapped[str] = mapped_column(String(30), index=True)
