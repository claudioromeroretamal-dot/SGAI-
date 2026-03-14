from datetime import date

from sqlalchemy.orm import Session

from app.models.planning import PlanningItemModel
from app.schemas.planning import PlanningItem


class PlanningService:
    def list_items(self, db: Session) -> list[PlanningItem]:
        records = db.query(PlanningItemModel).order_by(PlanningItemModel.start_date.asc()).all()
        return [
            PlanningItem(
                id=item.code,
                initiative=item.initiative,
                category=item.category,
                budget_usd=item.budget_usd,
                start_date=item.start_date,
                owner=item.owner,
                risk_level=item.risk_level,
            )
            for item in records
        ]

    def seed_if_empty(self, db: Session) -> None:
        if db.query(PlanningItemModel).count() > 0:
            return

        db.add_all(
            [
                PlanningItemModel(
                    code="PLN-001",
                    initiative="Plan anual de explosivos",
                    category="Insumos críticos",
                    budget_usd=1200000,
                    start_date=date(2026, 1, 15),
                    owner="Abastecimiento Mina Norte",
                    risk_level="Medio",
                ),
                PlanningItemModel(
                    code="PLN-002",
                    initiative="Estrategia de neumáticos OTR",
                    category="Mantenimiento",
                    budget_usd=5800000,
                    start_date=date(2026, 2, 1),
                    owner="Category Manager Flota",
                    risk_level="Alto",
                ),
            ]
        )
        db.commit()
