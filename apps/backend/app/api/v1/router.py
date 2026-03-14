from fastapi import APIRouter

from app.api.v1.routes import ai, contracts, planning, suppliers

api_router = APIRouter()
api_router.include_router(planning.router, prefix="/planning", tags=["planning"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(contracts.router, prefix="/contracts", tags=["contracts"])
api_router.include_router(ai.router, prefix="/ai", tags=["assistant"])
