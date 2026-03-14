import { KpiCard } from "@/components/kpi-card";

export default function DashboardPage() {
  return (
    <section>
      <h1>Dashboard estratégico de abastecimiento</h1>
      <p>Visión ejecutiva de desempeño, riesgo y continuidad operacional.</p>
      <div className="card-grid" style={{ marginTop: "1rem" }}>
        <KpiCard title="Spend gestionado" value="US$ 428M" detail="+8% vs trimestre" />
        <KpiCard title="Contratos en alerta" value="12" detail="Vencimiento < 90 días" />
        <KpiCard title="Riesgo proveedores críticos" value="7" detail="Score bajo umbral" />
        <KpiCard title="Ahorro sourcing" value="US$ 21.4M" detail="YTD" />
      </div>
    </section>
  );
}
