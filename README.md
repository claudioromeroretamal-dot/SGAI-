# SGAI - Sistema de Gestión de Abastecimiento Inteligente

Plataforma empresarial para gran minería orientada a transformar el abastecimiento desde una operación transaccional a una gestión estratégica.

## Estructura base

- `apps/frontend`: Next.js + TypeScript (layout corporativo y módulos funcionales).
- `apps/backend`: FastAPI + SQLAlchemy (API versionada y modelos de dominio).
- `infra`: infraestructura local (PostgreSQL con Docker Compose).
- `docs`: arquitectura, estructura, modelo de dominio y guías funcionales.
- `Makefile`: comandos de arranque rápido.

## Módulos iniciales navegables

1. Home (portal de módulos)
2. Dashboard
3. Planificación
4. Proveedores
5. Contratos y documentos
6. Asistente IA transversal

## Configuración local

1) Copiar variables de entorno:

```bash
cp .env.example .env
cp apps/backend/.env.example apps/backend/.env
cp apps/frontend/.env.example apps/frontend/.env.local
```

2) Levantar PostgreSQL:

```bash
docker compose -f infra/docker-compose.yml up -d
```

3) Backend:

```bash
make setup-backend
make init-db
make run-backend
```

4) Frontend:

```bash
make setup-frontend
make run-frontend
```

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- OpenAPI: `http://localhost:8000/docs`

## Seguridad y escalabilidad

- Diseño preparado para autenticación con **Microsoft Entra ID**.
- API modular por dominios para escalar servicios independientes.
- Persistencia inicial en PostgreSQL para transición desde stubs a operación real.


## Endpoints IA

- `POST /api/v1/ai/ask`
- `POST /api/v1/ai/summarize-document`

Configura `OPENAI_API_KEY` para habilitar respuestas vía OpenAI; sin clave, opera en modo heurístico (`rule-engine`).
