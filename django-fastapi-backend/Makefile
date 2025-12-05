# ============================================================================
# Django + FastAPI Backend - Makefile
# Common commands for development workflow
# ============================================================================

.PHONY: help install migrate run test lint format clean docker-up docker-down

#  Default target
.DEFAULT_GOAL := help

## help: Show this help message
help:
	@echo "Django + FastAPI Backend - Available Commands:"
	@echo ""
	@echo "Development:"
	@echo "  make install          Install all dependencies"
	@echo "  make migrate          Run database migrations"
	@echo "  make makemigrations   Create new migrations"
	@echo "  make run              Start development server"
	@echo "  make shell            Open Django shell"
	@echo "  make superuser        Create superuser"
	@echo ""
	@echo "Testing:"
	@echo "  make test             Run test suite"
	@echo "  make test-cov         Run tests with coverage"
	@echo "  make load-test        Run load tests with Locust"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint             Run all linters"
	@echo "  make format           Format code with Black & isort"
	@echo "  make typecheck        Run mypy type checking"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-up        Start all Docker services"
	@echo "  make docker-down      Stop all Docker services"
	@echo "  make docker-build     Rebuild Docker images"
	@echo "  make docker-logs      View container logs"
	@echo "  make docker-shell     Access app container shell"
	@echo ""
	@echo "Database:"
	@echo "  make db-shell         Open PostgreSQL shell"
	@echo "  make db-reset         Reset database"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean            Remove Python cache files"
	@echo "  make seed-data        Generate test data"
	@echo ""

## install: Install all dependencies
install:
	pip install --upgrade pip
	pip install -r requirements/development.txt
	pre-commit install

## migrate: Run database migrations
migrate:
	python manage.py migrate

## makemigrations: Create new migrations
makemigrations:
	python manage.py makemigrations

## run: Start development server
run:
	python manage.py runserver 0.0.0.0:8000

## shell: Open Django shell
shell:
	python manage.py shell_plus

## superuser: Create superuser with role
superuser:
	python manage.py create_superuser_with_role

## test: Run test suite
test:
	pytest -v

## test-cov: Run tests with coverage
test-cov:
	pytest --cov=. --cov-report=html --cov-report=term

## load-test: Run load tests
load-test:
	locust -f tests/load_tests/locustfile.py

## lint: Run all linters
lint:
	flake8 .
	pylint apps/ fastapi_app/ config/

## format: Format code
format:
	black .
	isort .

## typecheck: Run type checking
typecheck:
	mypy .

## docker-up: Start Docker services
docker-up:
	docker-compose up -d

## docker-down: Stop Docker services
docker-down:
	docker-compose down

## docker-build: Rebuild Docker images
docker-build:
	docker-compose build

## docker-logs: View logs
docker-logs:
	docker-compose logs -f

## docker-shell: Access container shell
docker-shell:
	docker-compose exec app /bin/bash

## db-shell: Open database shell
db-shell:
	docker-compose exec postgres psql -U postgres -d django_fastapi_db

## db-reset: Reset database
db-reset:
	docker-compose exec app python manage.py reset_db --noinput
	docker-compose exec app python manage.py migrate

## clean: Remove Python cache files
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	rm -rf htmlcov/
	rm -rf dist/
	rm -rf build/

## seed-data: Generate test data
seed-data:
	python manage.py seed_test_data
