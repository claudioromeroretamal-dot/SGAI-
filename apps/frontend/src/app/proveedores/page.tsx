import { DataTable } from "@/components/data-table";
import { KpiCard } from "@/components/kpi-card";
import { api } from "@/lib/api";
import {
  Supplier,
  SupplierCategorySummary,
  SupplierDocumentStatus,
  SupplierEvaluation,
  SupplierIntegrationStatus,
  SupplierProfile
} from "@/lib/types";

export default async function ProveedoresPage() {
  const [registry, evaluations, documents, categories, integrations] = await Promise.all([
    api.suppliers(),
    api.supplierEvaluations(),
    api.supplierDocumentsStatus(),
    api.supplierCategoriesSummary(),
    api.supplierIntegrationsStatus()
  ]);

  const mainSupplierCode = registry[0]?.id;
  const profile: SupplierProfile | null = mainSupplierCode ? await api.supplierProfile(mainSupplierCode) : null;

  const avgEsg = Math.round(registry.reduce((acc, s) => acc + s.esg_score, 0) / Math.max(registry.length, 1));
  const avgRisk = Math.round(registry.reduce((acc, s) => acc + s.risk_score, 0) / Math.max(registry.length, 1));
  const compliantSuppliers = registry.filter((s) => s.document_status === "Cumple").length;

  return (
    <section>
      <h1>Módulo de Proveedores</h1>
      <p>Registro, evaluación multicriterio, scoring y estado documental con estructura de integración externa.</p>

      <h2 style={{ marginTop: "1.5rem" }}>KPIs de proveedores</h2>
      <div className="card-grid" style={{ marginTop: "0.8rem" }}>
        <KpiCard title="Proveedores registrados" value={String(registry.length)} detail="Base activa" />
        <KpiCard title="Scoring ESG promedio" value={String(avgEsg)} detail="Ecovadis + reglas internas" />
        <KpiCard title="Scoring riesgo promedio" value={String(avgRisk)} detail="Equifax + Sheriff" />
        <KpiCard title="Cumplimiento documental" value={`${compliantSuppliers}/${registry.length}`} detail="Estado documental" />
      </div>

      <h2 style={{ marginTop: "1.5rem" }}>Registro de proveedores</h2>
      <DataTable<Supplier>
        rows={registry}
        columns={[
          { header: "Código", cell: (row) => row.id },
          { header: "Proveedor", cell: (row) => row.name },
          { header: "País", cell: (row) => row.country },
          { header: "Categoría", cell: (row) => row.category },
          { header: "Estado registro", cell: (row) => row.registration_status },
          { header: "Criticidad", cell: (row) => <span className="badge">{row.criticality}</span> }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Ficha proveedor</h2>
      {profile ? (
        <div className="card-grid">
          <article className="card">
            <h3 style={{ marginTop: 0 }}>{profile.name}</h3>
            <p><strong>Código:</strong> {profile.code}</p>
            <p><strong>Razón social:</strong> {profile.legal_name}</p>
            <p><strong>RUT/Tax ID:</strong> {profile.tax_id}</p>
            <p><strong>País:</strong> {profile.country}</p>
          </article>
          <article className="card">
            <h3 style={{ marginTop: 0 }}>Clasificación</h3>
            <p><strong>Categoría:</strong> {profile.category}</p>
            <p><strong>Subcategoría:</strong> {profile.subcategory}</p>
            <p><strong>Criticidad:</strong> {profile.criticality}</p>
            <p><strong>SICEP:</strong> {profile.sicep_status}</p>
          </article>
          <article className="card">
            <h3 style={{ marginTop: 0 }}>Cumplimiento</h3>
            <p><strong>Registro:</strong> {profile.registration_status}</p>
            <p><strong>Estado documental:</strong> {profile.document_status}</p>
            <p><strong>Integración:</strong> Estructura habilitada</p>
          </article>
        </div>
      ) : (
        <p>No hay proveedores registrados.</p>
      )}

      <h2 style={{ marginTop: "1.5rem" }}>Evaluación multicriterio</h2>
      <DataTable<SupplierEvaluation>
        rows={evaluations}
        columns={[
          { header: "Código", cell: (row) => row.supplier_code },
          { header: "Proveedor", cell: (row) => row.supplier_name },
          { header: "Técnico", cell: (row) => row.technical_score },
          { header: "Comercial", cell: (row) => row.commercial_score },
          { header: "Operacional", cell: (row) => row.operational_score },
          { header: "ESG", cell: (row) => row.esg_score },
          { header: "Riesgo", cell: (row) => row.risk_score },
          { header: "Total", cell: (row) => <span className="badge">{row.total_score}</span> }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Estado documental</h2>
      <DataTable<SupplierDocumentStatus>
        rows={documents}
        columns={[
          { header: "Proveedor", cell: (row) => row.supplier_code },
          { header: "Vigentes", cell: (row) => row.compliant_documents },
          { header: "Pendientes", cell: (row) => row.pending_documents },
          { header: "Vencidos", cell: (row) => row.expired_documents },
          { header: "Estado", cell: (row) => <span className="badge">{row.overall_status}</span> }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Clasificación por categoría</h2>
      <DataTable<SupplierCategorySummary>
        rows={categories}
        columns={[
          { header: "Categoría", cell: (row) => row.category },
          { header: "Total proveedores", cell: (row) => row.supplier_count },
          { header: "Críticos", cell: (row) => row.critical_supplier_count }
        ]}
      />

      <h2 style={{ marginTop: "1.5rem" }}>Integraciones (SICEP, Equifax, Ecovadis, Sheriff)</h2>
      <DataTable<SupplierIntegrationStatus>
        rows={integrations}
        columns={[
          { header: "Sistema", cell: (row) => row.system },
          { header: "Habilitado", cell: (row) => (row.enabled ? "Sí" : "No") },
          { header: "Estado", cell: (row) => row.sync_status },
          { header: "Última sincronización", cell: (row) => row.last_sync },
          { header: "Detalle", cell: (row) => row.detail }
        ]}
      />
    </section>
  );
}
