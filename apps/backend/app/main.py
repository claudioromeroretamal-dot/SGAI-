from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models import (
    ContractModel,
    DocumentModel,
    PlanningAlertModel,
    PlanningItemModel,
    PlanningMonthlySpendModel,
    PlanningProjectionModel,
    SupplierModel,
    SupplierDocumentModel,
    TenderProcessModel,
)
from app.services.contract_service import ContractService
from app.services.planning_service import PlanningService
from app.services.supplier_service import SupplierService


@asynccontextmanager
async def lifespan(_: FastAPI):
    _ = (
        PlanningItemModel,
        PlanningMonthlySpendModel,
        PlanningAlertModel,
        PlanningProjectionModel,
        SupplierModel,
        SupplierDocumentModel,
        ContractModel,
        DocumentModel,
        TenderProcessModel,
    )
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        PlanningService().seed_if_empty(db)
        SupplierService().seed_if_empty(db)
        ContractService().seed_if_empty(db)
    finally:
        db.close()

    yield


app = FastAPI(
    title="SGAI API",
    description="API modular para gestión de abastecimiento y contratos con IA",
    version="0.2.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": "sgai-backend"}
