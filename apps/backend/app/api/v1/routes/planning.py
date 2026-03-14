from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.planning import PlanningItem
from app.services.planning_service import PlanningService

router = APIRouter()
service = PlanningService()


@router.get("", response_model=list[PlanningItem])
def list_planning(db: Session = Depends(get_db)) -> list[PlanningItem]:
    return service.list_items(db)
