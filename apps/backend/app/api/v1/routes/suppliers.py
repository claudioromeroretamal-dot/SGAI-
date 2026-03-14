from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.supplier import (
    Supplier,
    SupplierCategorySummary,
    SupplierCreate,
    SupplierDocumentStatus,
    SupplierEvaluation,
    SupplierIntegrationStatus,
    SupplierProfile,
)
from app.services.supplier_service import SupplierService

router = APIRouter()
service = SupplierService()


@router.get("", response_model=list[Supplier])
def list_suppliers(db: Session = Depends(get_db)) -> list[Supplier]:
    return service.list_suppliers(db)


@router.post("", response_model=SupplierProfile, status_code=201)
def register_supplier(payload: SupplierCreate, db: Session = Depends(get_db)) -> SupplierProfile:
    try:
        return service.register_supplier(db, payload)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"No fue posible registrar proveedor: {exc}") from exc


@router.get("/evaluation/list", response_model=list[SupplierEvaluation])
def supplier_evaluations(db: Session = Depends(get_db)) -> list[SupplierEvaluation]:
    return service.get_evaluations(db)


@router.get("/documents/status", response_model=list[SupplierDocumentStatus])
def supplier_documents_status(db: Session = Depends(get_db)) -> list[SupplierDocumentStatus]:
    return service.get_document_status(db)


@router.get("/categories/summary", response_model=list[SupplierCategorySummary])
def supplier_categories_summary(db: Session = Depends(get_db)) -> list[SupplierCategorySummary]:
    return service.get_category_summary(db)


@router.get("/integrations/status", response_model=list[SupplierIntegrationStatus])
def supplier_integrations_status() -> list[SupplierIntegrationStatus]:
    return service.get_integration_status()


@router.get("/{supplier_code}", response_model=SupplierProfile)
def supplier_profile(supplier_code: str, db: Session = Depends(get_db)) -> SupplierProfile:
    try:
        return service.get_supplier_profile(db, supplier_code)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
