from sqlalchemy.orm import Session

from app.models.supplier import SupplierModel
from app.schemas.supplier import Supplier


class SupplierService:
    def list_suppliers(self, db: Session) -> list[Supplier]:
        records = db.query(SupplierModel).order_by(SupplierModel.name.asc()).all()
        return [
            Supplier(
                id=item.code,
                name=item.name,
                country=item.country,
                sicep_status=item.sicep_status,
                equifax_score=item.equifax_score,
                ecovadis_score=item.ecovadis_score,
                criticality=item.criticality,
            )
            for item in records
        ]

    def seed_if_empty(self, db: Session) -> None:
        if db.query(SupplierModel).count() > 0:
            return

        db.add_all(
            [
                SupplierModel(
                    code="SUP-001",
                    name="Andes Drilling Services",
                    country="Chile",
                    sicep_status="Vigente",
                    equifax_score=84,
                    ecovadis_score=71,
                    criticality="Alta",
                ),
                SupplierModel(
                    code="SUP-002",
                    name="Global Conveyors Mining",
                    country="Perú",
                    sicep_status="En revisión",
                    equifax_score=77,
                    ecovadis_score=65,
                    criticality="Media",
                ),
            ]
        )
        db.commit()
