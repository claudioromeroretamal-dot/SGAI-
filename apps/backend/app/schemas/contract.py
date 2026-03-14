from datetime import date

from pydantic import BaseModel


class Contract(BaseModel):
    id: str
    title: str
    supplier_name: str
    value_usd: float
    expiration_date: date
    compliance_status: str
    document_count: int
