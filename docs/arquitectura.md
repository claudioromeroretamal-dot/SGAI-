# Arquitectura inicial SGAI

## Objetivo de la primera iteración
Entregar una base técnica navegable, modular y extensible para evolucionar hacia una plataforma enterprise de abastecimiento minero.

## Arquitectura propuesta

- **Frontend (Next.js + TypeScript)**
  - App Router con layout corporativo.
  - Menú lateral por módulos y Home como portal.
  - Librería de componentes reutilizables.
- **Backend (FastAPI + SQLAlchemy)**
  - API REST versionada (`/api/v1`).
  - Servicios de dominio desacoplados por módulo.
  - Modelos persistentes iniciales sobre PostgreSQL.
- **Datos (PostgreSQL)**
  - Tablas iniciales para planificación, proveedores, contratos, documentos y procesos de licitación.
  - Seed de datos para habilitar demo funcional inmediata.

## Carpetas clave

- `apps/frontend/src/app`: vistas por módulo.
- `apps/frontend/src/components`: componentes UI reutilizables.
- `apps/frontend/src/lib`: tipos, cliente API y menú modular.
- `apps/backend/app/api/v1/routes`: endpoints por dominio.
- `apps/backend/app/services`: lógica de aplicación.
- `apps/backend/app/models`: modelos SQLAlchemy.
- `apps/backend/app/db`: base declarativa, engine y sesiones.
- `infra/docker-compose.yml`: stack local para PostgreSQL.
- `Makefile`: comandos de setup/ejecución.

## Seguridad y gobierno (base)

- Configuración centralizada por entorno (`.env`).
- Preparación para federación con Microsoft Entra ID.
- CORS configurable para frontends corporativos.
- Diseño apto para incorporar RBAC, auditoría y cifrado de secretos.
