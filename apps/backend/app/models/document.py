from datetime import date
from uuid import uuid4

from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class DocumentModel(Base):
    __tablename__ = "documents"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    contract_code: Mapped[str] = mapped_column(String(32), index=True)
    name: Mapped[str] = mapped_column(String(255))
    repository: Mapped[str] = mapped_column(String(80), default="SharePoint")
    status: Mapped[str] = mapped_column(String(40), default="vigente")
    due_date: Mapped[date] = mapped_column(Date)
