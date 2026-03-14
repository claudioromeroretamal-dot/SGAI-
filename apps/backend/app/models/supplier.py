from uuid import uuid4

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class SupplierModel(Base):
    __tablename__ = "suppliers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    legal_name: Mapped[str] = mapped_column(String(255))
    tax_id: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    country: Mapped[str] = mapped_column(String(80))
    category: Mapped[str] = mapped_column(String(120), index=True)
    subcategory: Mapped[str] = mapped_column(String(120), default="General")
    registration_status: Mapped[str] = mapped_column(String(40), index=True)
    sicep_status: Mapped[str] = mapped_column(String(40), index=True)
    equifax_score: Mapped[int] = mapped_column(Integer)
    ecovadis_score: Mapped[int] = mapped_column(Integer)
    sheriff_score: Mapped[int] = mapped_column(Integer)
    esg_score: Mapped[int] = mapped_column(Integer, index=True)
    risk_score: Mapped[int] = mapped_column(Integer, index=True)
    document_status: Mapped[str] = mapped_column(String(40), index=True)
    criticality: Mapped[str] = mapped_column(String(30), index=True)
