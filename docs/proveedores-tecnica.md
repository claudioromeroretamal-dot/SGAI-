# Módulo de Proveedores - Documentación técnica

## Objetivo técnico
Implementar gestión integral de proveedores con registro, ficha, evaluación multicriterio, scoring ESG/riesgo, estado documental y capacidad de integración externa.

## Modelo de datos

### `suppliers`
Incluye datos maestros + clasificación + scoring:
- identidad: `code`, `name`, `legal_name`, `tax_id`
- clasificación: `category`, `subcategory`, `criticality`
- evaluación: `equifax_score`, `ecovadis_score`, `sheriff_score`, `esg_score`, `risk_score`
- compliance: `registration_status`, `sicep_status`, `document_status`

### `supplier_documents`
Estado documental por proveedor:
- `supplier_code`
- `document_name`
- `status`
- `source_system`

## Endpoints
Archivo: `apps/backend/app/api/v1/routes/suppliers.py`

- `GET /api/v1/suppliers` (registro)
- `POST /api/v1/suppliers` (alta de proveedor)
- `GET /api/v1/suppliers/{supplier_code}` (ficha)
- `GET /api/v1/suppliers/evaluation/list` (evaluación multicriterio)
- `GET /api/v1/suppliers/documents/status` (estado documental)
- `GET /api/v1/suppliers/categories/summary` (clasificación por categoría)
- `GET /api/v1/suppliers/integrations/status` (estructura de conexión externa)

## Servicio de dominio
Archivo: `apps/backend/app/services/supplier_service.py`

Capacidades:
- `list_suppliers`
- `register_supplier`
- `get_supplier_profile`
- `get_evaluations`
- `get_document_status`
- `get_category_summary`
- `get_integration_status`
- `seed_if_empty`

## Estructura de integraciones
`get_integration_status()` entrega estado base para conectores:
- SICEP
- Equifax
- Ecovadis
- Sheriff

La implementación actual es un adaptador placeholder que puede reemplazarse por conectores reales sin romper contratos API.
