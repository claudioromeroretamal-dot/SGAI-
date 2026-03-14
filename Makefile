.PHONY: help setup-backend setup-frontend run-backend run-frontend init-db check-backend

help:
	@echo "Targets disponibles:"
	@echo "  setup-backend   Crear venv e instalar backend"
	@echo "  setup-frontend  Instalar dependencias frontend"
	@echo "  init-db         Inicializar y poblar base de datos"
	@echo "  run-backend     Ejecutar API FastAPI"
	@echo "  run-frontend    Ejecutar app Next.js"
	@echo "  check-backend   Verificar sintaxis backend"

setup-backend:
	cd apps/backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

setup-frontend:
	cd apps/frontend && npm install

init-db:
	cd apps/backend && . .venv/bin/activate && python -m scripts.init_db

run-backend:
	cd apps/backend && . .venv/bin/activate && uvicorn app.main:app --reload --port 8000

run-frontend:
	cd apps/frontend && npm run dev

check-backend:
	python -m compileall apps/backend/app
