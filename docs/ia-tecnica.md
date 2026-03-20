# Asistente IA transversal - Documentación técnica

## Objetivo
Implementar un copiloto transversal para abastecimiento que responda consultas sobre contratos y proveedores, resuma documentos, detecte vencimientos/riesgos y sugiera acciones por módulo.

## Arquitectura

### 1) Capa de prompts
- Archivo: `apps/backend/app/ai/prompts.py`
- Contiene:
  - `build_system_prompt()`
  - `build_user_prompt(question, context, module)`
  - `build_prompt_bundle(...)`

### 2) Orquestación IA
- Archivo: `apps/backend/app/services/assistant_service.py`
- Funciones clave:
  - `ask(db, question, module)`
  - `summarize_document(title, content)`
  - detección de riesgos y vencimientos
  - armado de respuestas por módulo

### 3) Proveedor LLM (OpenAI-ready)
- Archivo: `apps/backend/app/ai/openai_client.py`
- Usa endpoint Chat Completions de OpenAI vía `httpx`.
- Fallback automático a `rule-engine` si `OPENAI_API_KEY` no está definida.

### 4) Endpoints
- Archivo: `apps/backend/app/api/v1/routes/ai.py`
- `POST /api/v1/ai/ask`
- `POST /api/v1/ai/summarize-document`

## Contratos de respuesta
- `AssistantAnswer`: respuesta principal, salidas por módulo, riesgos, vencimientos, acciones, source.
- `DocumentSummaryResponse`: resumen, puntos clave, riesgos y acciones para documento.

## Variables de entorno
- `OPENAI_API_KEY`
- `OPENAI_MODEL`
- `OPENAI_BASE_URL`

## Integración futura
- Reemplazo del fallback heurístico por RAG sobre SharePoint/Portal Contratos.
- Trazabilidad de prompts/respuestas por usuario para auditoría.
- Policy layer por rol (RBAC) para restringir respuestas sensibles.
