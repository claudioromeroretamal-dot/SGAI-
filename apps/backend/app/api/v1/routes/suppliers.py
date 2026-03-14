from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.supplier import Supplier
from app.services.supplier_service import SupplierService

router = APIRouter()
service = SupplierService()


@router.get("", response_model=list[Supplier])
def list_suppliers(db: Session = Depends(get_db)) -> list[Supplier]:
    return service.list_suppliers(db)
