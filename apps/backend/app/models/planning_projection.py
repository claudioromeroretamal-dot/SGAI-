from uuid import uuid4

from sqlalchemy import Float, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class PlanningProjectionModel(Base):
    __tablename__ = "planning_projection"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    scenario: Mapped[str] = mapped_column(String(30), index=True)
    quarter: Mapped[str] = mapped_column(String(10), index=True)
    projected_spend_usd: Mapped[float] = mapped_column(Float)
    projected_savings_usd: Mapped[float] = mapped_column(Float)
