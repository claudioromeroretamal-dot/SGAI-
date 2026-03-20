export type PlanningItem = {
  id: string;
  initiative: string;
  category: string;
  budget_usd: number;
  start_date: string;
  owner: string;
  risk_level: string;
};

export type PlanningKpi = {
  total_planned_spend_usd: number;
  total_actual_spend_usd: number;
  savings_ytd_usd: number;
  initiatives_at_risk: number;
};

export type PlanningSpendAnalysisItem = {
  period: string;
  category: string;
  planned_usd: number;
  actual_usd: number;
  savings_usd: number;
};

export type PlanningTrendPoint = {
  period: string;
  planned_usd: number;
  actual_usd: number;
};

export type PlanningAlert = {
  code: string;
  title: string;
  severity: string;
  status: string;
  owner: string;
};

export type PlanningProjection = {
  scenario: string;
  quarter: string;
  projected_spend_usd: number;
  projected_savings_usd: number;
};

export type PlanningRecommendation = {
  priority: string;
  title: string;
  rationale: string;
  expected_impact_usd: number;
};

export type PlanningInsights = {
  recommendations: PlanningRecommendation[];
};

export type Supplier = {
  id: string;
  name: string;
  country: string;
  category: string;
  registration_status: string;
  sicep_status: string;
  equifax_score: number;
  ecovadis_score: number;
  sheriff_score: number;
  esg_score: number;
  risk_score: number;
  document_status: string;
  criticality: string;
};

export type SupplierProfile = {
  code: string;
  name: string;
  legal_name: string;
  tax_id: string;
  country: string;
  category: string;
  subcategory: string;
  registration_status: string;
  document_status: string;
  sicep_status: string;
  criticality: string;
};

export type SupplierEvaluation = {
  supplier_code: string;
  supplier_name: string;
  technical_score: number;
  commercial_score: number;
  operational_score: number;
  esg_score: number;
  risk_score: number;
  total_score: number;
};

export type SupplierDocumentStatus = {
  supplier_code: string;
  compliant_documents: number;
  pending_documents: number;
  expired_documents: number;
  overall_status: string;
};

export type SupplierCategorySummary = {
  category: string;
  supplier_count: number;
  critical_supplier_count: number;
};

export type SupplierIntegrationStatus = {
  system: string;
  enabled: boolean;
  sync_status: string;
  last_sync: string;
  detail: string;
};

export type Contract = {
  id: string;
  title: string;
  supplier_name: string;
  value_usd: number;
  expiration_date: string;
  compliance_status: string;
  document_count: number;
};

export type ModuleAnswer = {
  module: string;
  summary: string;
  findings: string[];
};

export type AssistantAnswer = {
  answer: string;
  module_responses: ModuleAnswer[];
  detected_risks: string[];
  detected_expirations: string[];
  suggested_actions: string[];
  source: string;
};

export type DocumentSummaryResponse = {
  title: string;
  summary: string;
  key_points: string[];
  risks: string[];
  actions: string[];
};
