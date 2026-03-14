# Modelo de dominio inicial

## Entidades persistidas

### PlanningItem
- `id` (uuid)
- `code` (PLN-###)
- `initiative`
- `category`
- `budget_usd`
- `start_date`
- `owner`
- `risk_level`

### Supplier
- `id` (uuid)
- `code` (SUP-###)
- `name`
- `country`
- `sicep_status`
- `equifax_score`
- `ecovadis_score`
- `criticality`

### Contract
- `id` (uuid)
- `code` (CTR-###)
- `title`
- `supplier_name`
- `value_usd`
- `expiration_date`
- `compliance_status`
- `document_count`

### Document
- `id` (uuid)
- `contract_code`
- `name`
- `repository`
- `status`
- `due_date`

### TenderProcess
- `id` (uuid)
- `code`
- `title`
- `category`
- `status`
- `close_date`

### SupplierDocument
- `id` (uuid)
- `supplier_code`
- `document_name`
- `status`
- `source_system`

## Servicios iniciales

- `PlanningService`: listado + seed inicial.
- `SupplierService`: listado + seed inicial.
- `ContractService`: listado + seed inicial.
- `AssistantService`: respuestas contextuales por intención.

## Endpoints MVP

- `GET /api/v1/planning`
- `GET /api/v1/suppliers`
- `GET /api/v1/contracts`
- `POST /api/v1/ai/ask`
