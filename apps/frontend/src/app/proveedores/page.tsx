import { DataTable } from "@/components/data-table";
import { api } from "@/lib/api";
import { Supplier } from "@/lib/types";

export default async function ProveedoresPage() {
  const rows = await api.suppliers();

  return (
    <section>
      <h1>Gestión de proveedores</h1>
      <p>Evaluación integral con señales de SICEP, Equifax y Ecovadis.</p>
      <DataTable<Supplier>
        rows={rows}
        columns={[
          { header: "ID", cell: (row) => row.id },
          { header: "Proveedor", cell: (row) => row.name },
          { header: "País", cell: (row) => row.country },
          { header: "SICEP", cell: (row) => row.sicep_status },
          { header: "Equifax", cell: (row) => row.equifax_score },
          { header: "Ecovadis", cell: (row) => row.ecovadis_score },
          { header: "Criticidad", cell: (row) => <span className="badge">{row.criticality}</span> }
        ]}
      />
    </section>
  );
}
