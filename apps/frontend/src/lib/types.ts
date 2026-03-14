export type PlanningItem = {
  id: string;
  initiative: string;
  category: string;
  budget_usd: number;
  start_date: string;
  owner: string;
  risk_level: string;
};

export type Supplier = {
  id: string;
  name: string;
  country: string;
  sicep_status: string;
  equifax_score: number;
  ecovadis_score: number;
  criticality: string;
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

export type AssistantAnswer = {
  answer: string;
  suggested_actions: string[];
};
