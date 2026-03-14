from datetime import date
from uuid import uuid4

from sqlalchemy import Date, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ContractModel(Base):
    __tablename__ = "contracts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    supplier_name: Mapped[str] = mapped_column(String(255), index=True)
    value_usd: Mapped[float] = mapped_column(Float)
    expiration_date: Mapped[date] = mapped_column(Date, index=True)
    compliance_status: Mapped[str] = mapped_column(String(50), index=True)
    document_count: Mapped[int] = mapped_column(Integer)
