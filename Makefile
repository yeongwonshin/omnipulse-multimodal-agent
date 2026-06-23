.PHONY: up down logs test fmt smoke

up:
	docker compose up --build

down:
	docker compose down

logs:
	docker compose logs -f api worker web

test:
	cd backend && pytest -q

fmt:
	cd backend && ruff check app tests --fix || true

smoke:
	python scripts/smoke_test.py
