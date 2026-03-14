import { DataTable } from "@/components/data-table";
import { KpiCard } from "@/components/kpi-card";
import { api } from "@/lib/api";
import {
  PlanningAlert,
  PlanningItem,
  PlanningProjection,
  PlanningSpendAnalysisItem,
  PlanningTrendPoint
} from "@/lib/types";

function usd(value: number) {
  return `US$ ${value.toLocaleString("es-CL")}`;
}

export default async function PlanificacionPage() {
  const [rows, kpis, spend, trends, alerts, projection, insights] = await Promise.all([
    api.planning(),
    api.planningKpis(),
    api.planningSpendAnalysis(),
    api.planningTrends(),
    api.planningAlerts(),
    api.planningProjection(),
    api.planningRecommendations()
  ]);

  const maxTrendValue = Math.max(...trends.map((item) => Math.max(item.actual_usd, item.planned_usd)), 1);

  return (
    <section>
      <h1>Planificación de abastecimiento</h1>
      <p>Control estratégico del spend, desviaciones, alertas y proyección trimestral.</p>

      <h2 style={{ marginTop: "1.5rem" }}>KPIs</h2>
      <div className="card-grid" style={{ marginTop: "0.8rem" }}>
        <KpiCard title="Spend planificado" value={usd(kpis.total_planned_spend_usd)} detail="YTD" />
        <KpiCard title="Spend real" value={usd(kpis.total_actual_spend_usd)} detail="YTD" />
        <KpiCard title="Ahorro acumulado" value={usd(kpis.savings_ytd_usd)} detail="YTD" />
        <KpiCard title="Iniciativas en riesgo" value={String(kpis.initiatives_at_risk)} detail="Nivel alto" />
      </div>

      <h2 style={{ marginTop: "1.5rem" }}>Spend analysis</h2>
      <DataTable<PlanningSpendAnalysisItem>
        rows={spend}
        columns={[
          { header: "Período", cell: (row) => row.period },
          { header: "Categoría", cell: (row) => row.category },
          { header: "Plan", cell: (row) => usd(row.planned_usd) },
          { header: "Real", cell: (row) => usd(row.actual_usd) },
          { header: "Ahorro", cell: (row) => usd(row.savings_usd) }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Tendencias</h2>
      <div className="card" style={{ display: "grid", gap: "0.75rem" }}>
        {trends.map((trend: PlanningTrendPoint) => (
          <div key={trend.period}>
            <strong>{trend.period}</strong>
            <div className="trend-row">
              <span>Plan</span>
              <div className="trend-bar track">
                <div className="trend-bar plan" style={{ width: `${(trend.planned_usd / maxTrendValue) * 100}%` }} />
              </div>
              <small>{usd(trend.planned_usd)}</small>
            </div>
            <div className="trend-row">
              <span>Real</span>
              <div className="trend-bar track">
                <div className="trend-bar real" style={{ width: `${(trend.actual_usd / maxTrendValue) * 100}%` }} />
              </div>
              <small>{usd(trend.actual_usd)}</small>
            </div>
          </div>
        ))}
      </div>

      <h2 style={{ marginTop: "1.5rem" }}>Alertas</h2>
      <DataTable<PlanningAlert>
        rows={alerts}
        columns={[
          { header: "Código", cell: (row) => row.code },
          { header: "Alerta", cell: (row) => row.title },
          { header: "Severidad", cell: (row) => <span className="badge">{row.severity}</span> },
          { header: "Estado", cell: (row) => row.status },
          { header: "Owner", cell: (row) => row.owner }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Proyección básica</h2>
      <DataTable<PlanningProjection>
        rows={projection}
        columns={[
          { header: "Escenario", cell: (row) => row.scenario },
          { header: "Trimestre", cell: (row) => row.quarter },
          { header: "Spend proyectado", cell: (row) => usd(row.projected_spend_usd) },
          { header: "Ahorro proyectado", cell: (row) => usd(row.projected_savings_usd) }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Recomendaciones IA (estructura base)</h2>
      <div className="card-grid">
        {insights.recommendations.map((recommendation) => (
          <article className="card" key={recommendation.title}>
            <span className="badge">Prioridad {recommendation.priority}</span>
            <h3>{recommendation.title}</h3>
            <p>{recommendation.rationale}</p>
            <strong>Impacto esperado: {usd(recommendation.expected_impact_usd)}</strong>
          </article>
        ))}
      </div>

      <h2 style={{ marginTop: "1.5rem" }}>Iniciativas</h2>
      <DataTable<PlanningItem>
        rows={rows}
        columns={[
          { header: "ID", cell: (row) => row.id },
          { header: "Iniciativa", cell: (row) => row.initiative },
          { header: "Categoría", cell: (row) => row.category },
          { header: "Budget", cell: (row) => usd(row.budget_usd) },
          { header: "Inicio", cell: (row) => row.start_date },
          { header: "Owner", cell: (row) => row.owner },
          { header: "Riesgo", cell: (row) => <span className="badge">{row.risk_level}</span> }
        ]}
      />
    </section>
  );
}
