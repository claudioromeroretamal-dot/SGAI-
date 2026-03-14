from pydantic import BaseModel


class Supplier(BaseModel):
    id: str
    name: str
    country: str
    category: str
    registration_status: str
    sicep_status: str
    equifax_score: int
    ecovadis_score: int
    sheriff_score: int
    esg_score: int
    risk_score: int
    document_status: str
    criticality: str


class SupplierCreate(BaseModel):
    code: str
    name: str
    legal_name: str
    tax_id: str
    country: str
    category: str
    subcategory: str
    criticality: str


class SupplierProfile(BaseModel):
    code: str
    name: str
    legal_name: str
    tax_id: str
    country: str
    category: str
    subcategory: str
    registration_status: str
    document_status: str
    sicep_status: str
    criticality: str


class SupplierEvaluation(BaseModel):
    supplier_code: str
    supplier_name: str
    technical_score: int
    commercial_score: int
    operational_score: int
    esg_score: int
    risk_score: int
    total_score: int


class SupplierCategorySummary(BaseModel):
    category: str
    supplier_count: int
    critical_supplier_count: int


class SupplierDocumentStatus(BaseModel):
    supplier_code: str
    compliant_documents: int
    pending_documents: int
    expired_documents: int
    overall_status: str


class SupplierIntegrationStatus(BaseModel):
    system: str
    enabled: bool
    sync_status: str
    last_sync: str
    detail: str
