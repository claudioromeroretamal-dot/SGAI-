from datetime import datetime, timezone

from sqlalchemy import case, func
from sqlalchemy.orm import Session

from app.models.supplier import SupplierModel
from app.models.supplier_document import SupplierDocumentModel
from app.schemas.supplier import (
    Supplier,
    SupplierCategorySummary,
    SupplierCreate,
    SupplierDocumentStatus,
    SupplierEvaluation,
    SupplierIntegrationStatus,
    SupplierProfile,
)


class SupplierService:
    def list_suppliers(self, db: Session) -> list[Supplier]:
        records = db.query(SupplierModel).order_by(SupplierModel.name.asc()).all()
        return [self._to_supplier_schema(item) for item in records]

    def register_supplier(self, db: Session, payload: SupplierCreate) -> SupplierProfile:
        record = SupplierModel(
            code=payload.code,
            name=payload.name,
            legal_name=payload.legal_name,
            tax_id=payload.tax_id,
            country=payload.country,
            category=payload.category,
            subcategory=payload.subcategory,
            registration_status="Registrado",
            sicep_status="Pendiente",
            equifax_score=0,
            ecovadis_score=0,
            sheriff_score=0,
            esg_score=0,
            risk_score=0,
            document_status="Pendiente",
            criticality=payload.criticality,
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return self.get_supplier_profile(db, payload.code)

    def get_supplier_profile(self, db: Session, supplier_code: str) -> SupplierProfile:
        supplier = db.query(SupplierModel).filter(SupplierModel.code == supplier_code).first()
        if supplier is None:
            raise ValueError(f"Supplier {supplier_code} not found")

        return SupplierProfile(
            code=supplier.code,
            name=supplier.name,
            legal_name=supplier.legal_name,
            tax_id=supplier.tax_id,
            country=supplier.country,
            category=supplier.category,
            subcategory=supplier.subcategory,
            registration_status=supplier.registration_status,
            document_status=supplier.document_status,
            sicep_status=supplier.sicep_status,
            criticality=supplier.criticality,
        )

    def get_evaluations(self, db: Session) -> list[SupplierEvaluation]:
        records = db.query(SupplierModel).order_by(SupplierModel.name.asc()).all()
        return [
            SupplierEvaluation(
                supplier_code=supplier.code,
                supplier_name=supplier.name,
                technical_score=min(100, int((supplier.equifax_score * 0.45) + 25)),
                commercial_score=min(100, int((supplier.equifax_score * 0.6) + 20)),
                operational_score=min(100, int((supplier.sheriff_score * 0.5) + 30)),
                esg_score=supplier.esg_score,
                risk_score=supplier.risk_score,
                total_score=int(
                    (
                        ((supplier.equifax_score * 0.45) + 25) * 0.2
                        + ((supplier.equifax_score * 0.6) + 20) * 0.2
                        + ((supplier.sheriff_score * 0.5) + 30) * 0.15
                        + supplier.esg_score * 0.2
                        + (100 - supplier.risk_score) * 0.25
                    )
                ),
            )
            for supplier in records
        ]

    def get_category_summary(self, db: Session) -> list[SupplierCategorySummary]:
        query = (
            db.query(
                SupplierModel.category,
                func.count(SupplierModel.id).label("supplier_count"),
                func.sum(case((SupplierModel.criticality == "Alta", 1), else_=0)).label("critical_supplier_count"),
            )
            .group_by(SupplierModel.category)
            .order_by(SupplierModel.category.asc())
            .all()
        )

        return [
            SupplierCategorySummary(
                category=row.category,
                supplier_count=int(row.supplier_count),
                critical_supplier_count=int(row.critical_supplier_count or 0),
            )
            for row in query
        ]

    def get_document_status(self, db: Session) -> list[SupplierDocumentStatus]:
        supplier_codes = [code for (code,) in db.query(SupplierModel.code).all()]
        response: list[SupplierDocumentStatus] = []

        for code in supplier_codes:
            compliant = (
                db.query(func.count(SupplierDocumentModel.id))
                .filter(SupplierDocumentModel.supplier_code == code, SupplierDocumentModel.status == "Vigente")
                .scalar()
                or 0
            )
            pending = (
                db.query(func.count(SupplierDocumentModel.id))
                .filter(SupplierDocumentModel.supplier_code == code, SupplierDocumentModel.status == "Pendiente")
                .scalar()
                or 0
            )
            expired = (
                db.query(func.count(SupplierDocumentModel.id))
                .filter(SupplierDocumentModel.supplier_code == code, SupplierDocumentModel.status == "Vencido")
                .scalar()
                or 0
            )

            overall = "Cumple" if expired == 0 and pending <= 1 else "Con observaciones"
            response.append(
                SupplierDocumentStatus(
                    supplier_code=code,
                    compliant_documents=int(compliant),
                    pending_documents=int(pending),
                    expired_documents=int(expired),
                    overall_status=overall,
                )
            )

        return response

    def get_integration_status(self) -> list[SupplierIntegrationStatus]:
        ts = datetime.now(timezone.utc).isoformat()
        return [
            SupplierIntegrationStatus(system="SICEP", enabled=True, sync_status="Ready", last_sync=ts, detail="Adaptador base habilitado"),
            SupplierIntegrationStatus(system="Equifax", enabled=True, sync_status="Ready", last_sync=ts, detail="Estructura para score financiero"),
            SupplierIntegrationStatus(system="Ecovadis", enabled=True, sync_status="Ready", last_sync=ts, detail="Estructura para score ESG"),
            SupplierIntegrationStatus(system="Sheriff", enabled=True, sync_status="Ready", last_sync=ts, detail="Estructura para riesgo operacional"),
        ]

    def _to_supplier_schema(self, item: SupplierModel) -> Supplier:
        return Supplier(
            id=item.code,
            name=item.name,
            country=item.country,
            category=item.category,
            registration_status=item.registration_status,
            sicep_status=item.sicep_status,
            equifax_score=item.equifax_score,
            ecovadis_score=item.ecovadis_score,
            sheriff_score=item.sheriff_score,
            esg_score=item.esg_score,
            risk_score=item.risk_score,
            document_status=item.document_status,
            criticality=item.criticality,
        )

    def seed_if_empty(self, db: Session) -> None:
        if db.query(SupplierModel).count() == 0:
            db.add_all(
                [
                    SupplierModel(
                        code="SUP-001",
                        name="Andes Drilling Services",
                        legal_name="Andes Drilling Services SpA",
                        tax_id="76.123.456-7",
                        country="Chile",
                        category="Perforación",
                        subcategory="Servicios integrales",
                        registration_status="Homologado",
                        sicep_status="Vigente",
                        equifax_score=84,
                        ecovadis_score=71,
                        sheriff_score=80,
                        esg_score=73,
                        risk_score=28,
                        document_status="Cumple",
                        criticality="Alta",
                    ),
                    SupplierModel(
                        code="SUP-002",
                        name="Global Conveyors Mining",
                        legal_name="Global Conveyors Mining Ltda.",
                        tax_id="77.555.222-1",
                        country="Perú",
                        category="Mantenimiento",
                        subcategory="Correas transportadoras",
                        registration_status="En evaluación",
                        sicep_status="En revisión",
                        equifax_score=77,
                        ecovadis_score=65,
                        sheriff_score=69,
                        esg_score=67,
                        risk_score=41,
                        document_status="Con observaciones",
                        criticality="Media",
                    ),
                    SupplierModel(
                        code="SUP-003",
                        name="EcoChem Process",
                        legal_name="EcoChem Process S.A.",
                        tax_id="96.214.889-4",
                        country="Chile",
                        category="Reactivos",
                        subcategory="Flotación",
                        registration_status="Homologado",
                        sicep_status="Vigente",
                        equifax_score=81,
                        ecovadis_score=79,
                        sheriff_score=74,
                        esg_score=78,
                        risk_score=24,
                        document_status="Cumple",
                        criticality="Alta",
                    ),
                ]
            )

        if db.query(SupplierDocumentModel).count() == 0:
            db.add_all(
                [
                    SupplierDocumentModel(supplier_code="SUP-001", document_name="Certificado SICEP", status="Vigente", source_system="SICEP"),
                    SupplierDocumentModel(supplier_code="SUP-001", document_name="Póliza de responsabilidad", status="Vigente", source_system="SharePoint"),
                    SupplierDocumentModel(supplier_code="SUP-002", document_name="Estados financieros auditados", status="Pendiente", source_system="Equifax"),
                    SupplierDocumentModel(supplier_code="SUP-002", document_name="Declaración de cumplimiento HSEC", status="Vencido", source_system="Sheriff"),
                    SupplierDocumentModel(supplier_code="SUP-003", document_name="Reporte Ecovadis", status="Vigente", source_system="Ecovadis"),
                    SupplierDocumentModel(supplier_code="SUP-003", document_name="Matriz de riesgos operacionales", status="Vigente", source_system="Sheriff"),
                ]
            )

        db.commit()
