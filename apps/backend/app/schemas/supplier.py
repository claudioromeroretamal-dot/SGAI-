from pydantic import BaseModel


class Supplier(BaseModel):
    id: str
    name: str
    country: str
    sicep_status: str
    equifax_score: int
    ecovadis_score: int
    criticality: str
