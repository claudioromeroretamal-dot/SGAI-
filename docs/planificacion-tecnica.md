# Módulo de Planificación - Documentación técnica

## Objetivo técnico
Exponer capacidades analíticas del módulo de planificación mediante endpoints dedicados para KPIs, spend analysis, tendencias, alertas, proyección y recomendaciones IA.

## Modelo de datos (backend)

### Tablas
- `planning_items`: iniciativas de abastecimiento.
- `planning_monthly_spend`: gasto planificado vs real por período y categoría.
- `planning_alerts`: alertas operacionales/financieras.
- `planning_projection`: proyección de spend y ahorro por escenario.

## Servicio de dominio
Archivo: `apps/backend/app/services/planning_service.py`

Funciones:
- `list_items(db)`
- `get_kpis(db)`
- `get_spend_analysis(db)`
- `get_trends(db)`
- `get_alerts(db)`
- `get_projection(db)`
- `get_recommendations(db)`
- `seed_if_empty(db)`

## Endpoints
Archivo: `apps/backend/app/api/v1/routes/planning.py`

- `GET /api/v1/planning`
- `GET /api/v1/planning/kpis`
- `GET /api/v1/planning/spend-analysis`
- `GET /api/v1/planning/trends`
- `GET /api/v1/planning/alerts`
- `GET /api/v1/planning/projection`
- `GET /api/v1/planning/recommendations`

## Frontend
Archivo principal: `apps/frontend/src/app/planificacion/page.tsx`

Secciones UI:
- KPIs
- Spend analysis (tabla)
- Tendencias (barras horizontales)
- Alertas (tabla)
- Proyección básica (tabla)
- Recomendaciones IA (cards)
- Iniciativas (tabla base)

## Estructura IA (base)
`/planning/recommendations` entrega recomendaciones priorizadas con:
- `priority`
- `title`
- `rationale`
- `expected_impact_usd`

Esta estructura permite sustituir fácilmente lógica heurística por modelos IA externos.
