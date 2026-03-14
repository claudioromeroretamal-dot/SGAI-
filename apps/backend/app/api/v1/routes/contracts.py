from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.contract import Contract
from app.services.contract_service import ContractService

router = APIRouter()
service = ContractService()


@router.get("", response_model=list[Contract])
def list_contracts(db: Session = Depends(get_db)) -> list[Contract]:
    return service.list_contracts(db)
