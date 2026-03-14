from datetime import date

from sqlalchemy.orm import Session

from app.models.contract import ContractModel
from app.schemas.contract import Contract


class ContractService:
    def list_contracts(self, db: Session) -> list[Contract]:
        records = db.query(ContractModel).order_by(ContractModel.expiration_date.asc()).all()
        return [
            Contract(
                id=item.code,
                title=item.title,
                supplier_name=item.supplier_name,
                value_usd=item.value_usd,
                expiration_date=item.expiration_date,
                compliance_status=item.compliance_status,
                document_count=item.document_count,
            )
            for item in records
        ]

    def seed_if_empty(self, db: Session) -> None:
        if db.query(ContractModel).count() > 0:
            return

        db.add_all(
            [
                ContractModel(
                    code="CTR-010",
                    title="Servicio integral de perforación",
                    supplier_name="Andes Drilling Services",
                    value_usd=10200000,
                    expiration_date=date(2027, 4, 30),
                    compliance_status="Cumple",
                    document_count=14,
                ),
                ContractModel(
                    code="CTR-011",
                    title="Suministro de reactivos planta",
                    supplier_name="ChemMine LATAM",
                    value_usd=3450000,
                    expiration_date=date(2026, 11, 12),
                    compliance_status="Alerta documental",
                    document_count=9,
                ),
            ]
        )
        db.commit()
