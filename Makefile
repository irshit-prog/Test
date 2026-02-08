.PHONY: help dev prod build-dev build-prod up-dev up-prod down logs test clean

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

# Development targets
dev: ## Start development environment
	docker compose up

build-dev: ## Build development image
	docker compose build

up-dev: ## Start development environment in background
	docker compose up -d

# Production targets
prod: ## Start production environment
	docker compose -f docker-compose.prod.yml up

build-prod: ## Build production image
	docker compose -f docker-compose.prod.yml build

up-prod: ## Start production environment in background
	docker compose -f docker-compose.prod.yml up -d

# Common targets
down: ## Stop all containers
	docker compose down
	docker compose -f docker-compose.prod.yml down

logs: ## View logs (dev)
	docker compose logs -f

logs-prod: ## View logs (prod)
	docker compose -f docker-compose.prod.yml logs -f

test: ## Run tests in dev container
	docker compose exec web pytest

clean: ## Remove containers and volumes
	docker compose down -v
	docker compose -f docker-compose.prod.yml down -v

shell: ## Open shell in dev container
	docker compose exec web bash

db: ## Open database shell
	docker compose exec db psql -U postgres -d payment_system

health: ## Check API health
	@curl -s http://localhost:8000/api/v1/health | python3 -m json.tool || echo "Service not running"
