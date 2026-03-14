import { DataTable } from "@/components/data-table";
import { api } from "@/lib/api";
import { Contract } from "@/lib/types";

export default async function ContratosPage() {
  const rows = await api.contracts();

  return (
    <section>
      <h1>Contratos y documentos</h1>
      <p>Administración contractual con foco en cumplimiento y vigencia.</p>
      <DataTable<Contract>
        rows={rows}
        columns={[
          { header: "ID", cell: (row) => row.id },
          { header: "Contrato", cell: (row) => row.title },
          { header: "Proveedor", cell: (row) => row.supplier_name },
          { header: "Valor USD", cell: (row) => row.value_usd.toLocaleString() },
          { header: "Vencimiento", cell: (row) => row.expiration_date },
          { header: "Estado", cell: (row) => <span className="badge">{row.compliance_status}</span> },
          { header: "Docs", cell: (row) => row.document_count }
        ]}
      />
    </section>
  );
}
