import {
  AssistantAnswer,
  Contract,
  DocumentSummaryResponse,
  PlanningAlert,
  PlanningInsights,
  PlanningItem,
  PlanningKpi,
  PlanningProjection,
  PlanningSpendAnalysisItem,
  PlanningTrendPoint,
  Supplier,
  SupplierCategorySummary,
  SupplierDocumentStatus,
  SupplierEvaluation,
  SupplierIntegrationStatus,
  SupplierProfile
} from "@/lib/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

async function getJson<T>(path: string): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, { cache: "no-store" });
  if (!res.ok) throw new Error(`API error ${res.status}`);
  return res.json() as Promise<T>;
}

export const api = {
  planning: () => getJson<PlanningItem[]>("/planning"),
  planningKpis: () => getJson<PlanningKpi>("/planning/kpis"),
  planningSpendAnalysis: () => getJson<PlanningSpendAnalysisItem[]>("/planning/spend-analysis"),
  planningTrends: () => getJson<PlanningTrendPoint[]>("/planning/trends"),
  planningAlerts: () => getJson<PlanningAlert[]>("/planning/alerts"),
  planningProjection: () => getJson<PlanningProjection[]>("/planning/projection"),
  planningRecommendations: () => getJson<PlanningInsights>("/planning/recommendations"),
  suppliers: () => getJson<Supplier[]>("/suppliers"),
  supplierProfile: (supplierCode: string) => getJson<SupplierProfile>(`/suppliers/${supplierCode}`),
  supplierEvaluations: () => getJson<SupplierEvaluation[]>("/suppliers/evaluation/list"),
  supplierDocumentsStatus: () => getJson<SupplierDocumentStatus[]>("/suppliers/documents/status"),
  supplierCategoriesSummary: () => getJson<SupplierCategorySummary[]>("/suppliers/categories/summary"),
  supplierIntegrationsStatus: () => getJson<SupplierIntegrationStatus[]>("/suppliers/integrations/status"),
  contracts: () => getJson<Contract[]>("/contracts"),
  askAssistant: async (question: string, module?: string): Promise<AssistantAnswer> => {
    const res = await fetch(`${API_BASE}/ai/ask`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, module })
    });
    if (!res.ok) throw new Error(`API error ${res.status}`);
    return (await res.json()) as AssistantAnswer;
  },
  summarizeDocument: async (title: string, content: string): Promise<DocumentSummaryResponse> => {
    const res = await fetch(`${API_BASE}/ai/summarize-document`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, content })
    });
    if (!res.ok) throw new Error(`API error ${res.status}`);
    return (await res.json()) as DocumentSummaryResponse;
  }
};
