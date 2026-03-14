# Estructura de carpetas inicial

```text
SGAI-
├── apps/
│   ├── backend/
│   │   ├── app/
│   │   │   ├── api/v1/routes/        # Endpoints por módulo
│   │   │   ├── core/                 # Configuración central
│   │   │   ├── db/                   # Engine, sesión y base declarativa
│   │   │   ├── models/               # Modelos de datos SQLAlchemy
│   │   │   ├── schemas/              # DTOs Pydantic
│   │   │   └── services/             # Casos de uso por dominio
│   │   ├── scripts/                  # Utilidades de bootstrap (init_db)
│   │   └── requirements.txt
│   └── frontend/
│       ├── src/app/                  # Vistas App Router
│       ├── src/components/           # Componentes reutilizables
│       ├── src/lib/                  # Cliente API, tipos y módulos
│       └── package.json
├── docs/                             # Documentación técnica y funcional
├── infra/                            # Infra local (docker compose)
├── .env.example
└── Makefile
```

## Módulos navegables (frontend)
- Home
- Dashboard
- Planificación
- Proveedores
- Contratos y documentos
- Asistente IA

## Módulos de dominio (backend)
- planning
- suppliers
- contracts
- ai
