from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.planning import (
    PlanningAlert,
    PlanningInsights,
    PlanningItem,
    PlanningKpi,
    PlanningProjection,
    PlanningSpendAnalysisItem,
    PlanningTrendPoint,
)
from app.services.planning_service import PlanningService

router = APIRouter()
service = PlanningService()


@router.get("", response_model=list[PlanningItem])
def list_planning(db: Session = Depends(get_db)) -> list[PlanningItem]:
    return service.list_items(db)


@router.get("/kpis", response_model=PlanningKpi)
def planning_kpis(db: Session = Depends(get_db)) -> PlanningKpi:
    return service.get_kpis(db)


@router.get("/spend-analysis", response_model=list[PlanningSpendAnalysisItem])
def spend_analysis(db: Session = Depends(get_db)) -> list[PlanningSpendAnalysisItem]:
    return service.get_spend_analysis(db)


@router.get("/trends", response_model=list[PlanningTrendPoint])
def planning_trends(db: Session = Depends(get_db)) -> list[PlanningTrendPoint]:
    return service.get_trends(db)


@router.get("/alerts", response_model=list[PlanningAlert])
def planning_alerts(db: Session = Depends(get_db)) -> list[PlanningAlert]:
    return service.get_alerts(db)


@router.get("/projection", response_model=list[PlanningProjection])
def planning_projection(db: Session = Depends(get_db)) -> list[PlanningProjection]:
    return service.get_projection(db)


@router.get("/recommendations", response_model=PlanningInsights)
def planning_recommendations(db: Session = Depends(get_db)) -> PlanningInsights:
    return service.get_recommendations(db)
