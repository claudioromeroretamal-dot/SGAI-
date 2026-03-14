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


def main() -> None:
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


if __name__ == "__main__":
    main()
