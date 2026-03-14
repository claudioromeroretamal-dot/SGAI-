from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.planning import PlanningItemModel
from app.models.planning_alert import PlanningAlertModel
from app.models.planning_projection import PlanningProjectionModel
from app.models.planning_spend import PlanningMonthlySpendModel
from app.schemas.planning import (
    PlanningAlert,
    PlanningInsights,
    PlanningItem,
    PlanningKpi,
    PlanningProjection,
    PlanningRecommendation,
    PlanningSpendAnalysisItem,
    PlanningTrendPoint,
)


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

    def get_kpis(self, db: Session) -> PlanningKpi:
        planned = db.query(func.coalesce(func.sum(PlanningMonthlySpendModel.planned_usd), 0)).scalar() or 0
        actual = db.query(func.coalesce(func.sum(PlanningMonthlySpendModel.actual_usd), 0)).scalar() or 0
        savings = db.query(func.coalesce(func.sum(PlanningMonthlySpendModel.savings_usd), 0)).scalar() or 0
        at_risk = db.query(PlanningItemModel).filter(PlanningItemModel.risk_level == "Alto").count()

        return PlanningKpi(
            total_planned_spend_usd=float(planned),
            total_actual_spend_usd=float(actual),
            savings_ytd_usd=float(savings),
            initiatives_at_risk=int(at_risk),
        )

    def get_spend_analysis(self, db: Session) -> list[PlanningSpendAnalysisItem]:
        records = (
            db.query(PlanningMonthlySpendModel)
            .order_by(PlanningMonthlySpendModel.period.asc(), PlanningMonthlySpendModel.category.asc())
            .all()
        )
        return [
            PlanningSpendAnalysisItem(
                period=item.period,
                category=item.category,
                planned_usd=item.planned_usd,
                actual_usd=item.actual_usd,
                savings_usd=item.savings_usd,
            )
            for item in records
        ]

    def get_trends(self, db: Session) -> list[PlanningTrendPoint]:
        grouped = (
            db.query(
                PlanningMonthlySpendModel.period,
                func.sum(PlanningMonthlySpendModel.planned_usd).label("planned"),
                func.sum(PlanningMonthlySpendModel.actual_usd).label("actual"),
            )
            .group_by(PlanningMonthlySpendModel.period)
            .order_by(PlanningMonthlySpendModel.period.asc())
            .all()
        )
        return [
            PlanningTrendPoint(period=row.period, planned_usd=float(row.planned), actual_usd=float(row.actual))
            for row in grouped
        ]

    def get_alerts(self, db: Session) -> list[PlanningAlert]:
        records = db.query(PlanningAlertModel).order_by(PlanningAlertModel.severity.asc()).all()
        return [
            PlanningAlert(
                code=item.code,
                title=item.title,
                severity=item.severity,
                status=item.status,
                owner=item.owner,
            )
            for item in records
        ]

    def get_projection(self, db: Session) -> list[PlanningProjection]:
        records = (
            db.query(PlanningProjectionModel)
            .order_by(PlanningProjectionModel.quarter.asc(), PlanningProjectionModel.scenario.asc())
            .all()
        )
        return [
            PlanningProjection(
                scenario=item.scenario,
                quarter=item.quarter,
                projected_spend_usd=item.projected_spend_usd,
                projected_savings_usd=item.projected_savings_usd,
            )
            for item in records
        ]

    def get_recommendations(self, db: Session) -> PlanningInsights:
        kpis = self.get_kpis(db)
        trends = self.get_trends(db)
        delta = kpis.total_actual_spend_usd - kpis.total_planned_spend_usd
        trend_growth = 0.0

        if len(trends) >= 2 and trends[0].actual_usd > 0:
            trend_growth = ((trends[-1].actual_usd - trends[0].actual_usd) / trends[0].actual_usd) * 100

        recommendations: list[PlanningRecommendation] = [
            PlanningRecommendation(
                priority="Alta" if delta > 0 else "Media",
                title="Ajustar estrategia en categorías con sobreconsumo",
                rationale="El gasto real supera lo planificado en categorías críticas.",
                expected_impact_usd=abs(delta) * 0.15,
            ),
            PlanningRecommendation(
                priority="Alta" if kpis.initiatives_at_risk > 0 else "Baja",
                title="Mitigar iniciativas con riesgo alto",
                rationale="Existen iniciativas críticas con riesgo alto que afectan continuidad operacional.",
                expected_impact_usd=250000,
            ),
            PlanningRecommendation(
                priority="Media",
                title="Rebalancear pipeline trimestral",
                rationale=f"Tendencia de gasto real con variación de {trend_growth:.1f}% en el período analizado.",
                expected_impact_usd=180000,
            ),
        ]

        return PlanningInsights(recommendations=recommendations)

    def seed_if_empty(self, db: Session) -> None:
        if db.query(PlanningItemModel).count() == 0:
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
                    PlanningItemModel(
                        code="PLN-003",
                        initiative="Stock estratégico de reactivos",
                        category="Planta",
                        budget_usd=2100000,
                        start_date=date(2026, 3, 10),
                        owner="Supply Lead Planta",
                        risk_level="Bajo",
                    ),
                ]
            )

        if db.query(PlanningMonthlySpendModel).count() == 0:
            db.add_all(
                [
                    PlanningMonthlySpendModel(period="2026-01", category="Insumos críticos", planned_usd=900000, actual_usd=980000, savings_usd=20000, year=2026),
                    PlanningMonthlySpendModel(period="2026-01", category="Mantenimiento", planned_usd=1100000, actual_usd=1150000, savings_usd=40000, year=2026),
                    PlanningMonthlySpendModel(period="2026-02", category="Insumos críticos", planned_usd=1000000, actual_usd=990000, savings_usd=35000, year=2026),
                    PlanningMonthlySpendModel(period="2026-02", category="Mantenimiento", planned_usd=1200000, actual_usd=1280000, savings_usd=30000, year=2026),
                    PlanningMonthlySpendModel(period="2026-03", category="Planta", planned_usd=800000, actual_usd=760000, savings_usd=50000, year=2026),
                ]
            )

        if db.query(PlanningAlertModel).count() == 0:
            db.add_all(
                [
                    PlanningAlertModel(code="ALT-PLN-001", title="Desviación >8% en categoría Mantenimiento", severity="Alta", status="Abierta", owner="Category Manager Flota"),
                    PlanningAlertModel(code="ALT-PLN-002", title="Iniciativa PLN-002 con riesgo logístico", severity="Media", status="En seguimiento", owner="Abastecimiento Mina Norte"),
                    PlanningAlertModel(code="ALT-PLN-003", title="Aprobación presupuestaria pendiente Q2", severity="Baja", status="Abierta", owner="Gerencia de Abastecimiento"),
                ]
            )

        if db.query(PlanningProjectionModel).count() == 0:
            db.add_all(
                [
                    PlanningProjectionModel(scenario="Base", quarter="2026-Q2", projected_spend_usd=5300000, projected_savings_usd=280000),
                    PlanningProjectionModel(scenario="Optimista", quarter="2026-Q2", projected_spend_usd=5050000, projected_savings_usd=420000),
                    PlanningProjectionModel(scenario="Base", quarter="2026-Q3", projected_spend_usd=5600000, projected_savings_usd=300000),
                    PlanningProjectionModel(scenario="Optimista", quarter="2026-Q3", projected_spend_usd=5400000, projected_savings_usd=470000),
                ]
            )

        db.commit()
