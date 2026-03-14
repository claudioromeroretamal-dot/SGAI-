import { DataTable } from "@/components/data-table";
import { api } from "@/lib/api";
import { PlanningItem } from "@/lib/types";

export default async function PlanificacionPage() {
  const rows = await api.planning();

  return (
    <section>
      <h1>Planificación de abastecimiento</h1>
      <p>Pipeline de iniciativas con presupuesto, riesgo y responsables.</p>
      <DataTable<PlanningItem>
        rows={rows}
        columns={[
          { header: "ID", cell: (row) => row.id },
          { header: "Iniciativa", cell: (row) => row.initiative },
          { header: "Categoría", cell: (row) => row.category },
          { header: "Budget USD", cell: (row) => row.budget_usd.toLocaleString() },
          { header: "Inicio", cell: (row) => row.start_date },
          { header: "Owner", cell: (row) => row.owner },
          { header: "Riesgo", cell: (row) => <span className="badge">{row.risk_level}</span> }
        ]}
      />
    </section>
  );
}
