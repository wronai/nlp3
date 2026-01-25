# NLP3 Makefile

.PHONY: help install test test-unit test-e2e test-all test-search clean lint format examples publish bump-patch

# Default target
help:
	@echo "NLP3 - Universal Context Navigator"
	@echo ""
	@echo "Available targets:"
	@echo "  install     - Install dependencies"
	@echo "  test        - Run tests"
	@echo "  test-unit   - Run unit tests"
	@echo "  test-e2e    - Run end-to-end tests"
	@echo "  test-search - Run optimized search tests (18 tests)"
	@echo "  test-all    - Run all tests"
	@echo "  clean       - Clean build artifacts"
	@echo "  lint        - Run linting"
	@echo "  format      - Format code"
	@echo "  examples    - Run examples"
	@echo "  bump-patch  - Bump patch version"
	@echo "  publish     - Build and publish package to PyPI"
	@echo "  help        - Show this help"

# Installation
install:
	pip install -e ".[dev]"
	pip install -e ".[test]"

# Testing
test:
	pytest tests/ -v

test-unit:
	pytest tests/test_unit/ -v

test-e2e:
	pytest tests/test_e2e.py -v -s

test-search:
	PYTHONPATH=$(PWD)/src python3 -m pytest tests/test_search_e2e.py -v -s

test-all:
	pytest tests/ -v --tb=short

# Code quality
lint:
	ruff check src/ tests/
	ruff format --check src/ tests/
	mypy src/

format:
	ruff format src/ tests/
	black src/ tests/

# Examples
examples:
	python3 examples/run_examples.py

# Development
dev:
	python3 -m nlp3 --help

# Documentation
docs:
	@echo "Documentation available at:"
	@echo "  - README.md"
	@echo "  - examples/nlp3_examples.md"
	@echo "  - examples/README.md"

# Cleanup
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	rm -rf build/
	rm -rf dist/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/

# Quick test
quick-test:
	@echo "Running quick tests..."
	python3 -c "from src.nlp3 import NLPEngine; print('NLP3 import successful')"
	python3 -c "from src.nlp3.cli import app; print('CLI import successful')"
	python3 -m nlp3 --help | head -5

# Build distribution
build:
	python3 -m build

# Bump patch version
bump-patch:
	@echo "Bumping patch version..."
	bump2version patch --no-tag
	@echo "Version bumped successfully!"

# Publish to PyPI
publish: bump-patch clean build
	@echo "Publishing to PyPI..."
	twine upload dist/*
	@echo "Package published successfully!"

# Install in development mode
dev-install:
	pip install -e .

# Run specific test
test-specific:
	@if [ -z "$(TEST)" ]; then \
		echo "Usage: make test-specific TEST=test_name"; \
		exit 1; \
	fi
	pytest tests/$(TEST).py -v

# Check dependencies
check-deps:
	pip check

# Run with coverage
coverage:
	pytest --cov=src/nlp3 --cov-report=html tests/
	@echo "Coverage report generated in htmlcov/"

# Docker
docker-build:
	docker build -t nlp3 .

docker-run:
	docker run --rm -v $(PWD):/app nlp3

# Performance test
perf-test:
	python3 -m timeit -n 10 "python3 -m nlp3 query 'znajdź pliki .py' ./src"

# Generate requirements
requirements:
	pip freeze > requirements.txt

# Security scan
security:
	bandit -r src/ tests/

# Database migrations (if needed)
migrate:
	@echo "No migrations needed for NLP3"

# Seed data (if needed)
seed:
	@echo "No data seeding needed for NLP3"

# Backup
backup:
	@echo "Creating backup..."
	tar -czf nlp3-backup-$(shell date +%Y%m%d).tar.gz \
		--exclude='.git' \
		--exclude='__pycache__' \
		--exclude='*.pyc' \
		--exclude='.pytest_cache' \
		--exclude='htmlcov' \
	.

# Restore from backup
restore:
	@echo "Restore from backup (latest):"
	@ls -1t nlp3-backup-*.tar.gz | head -1 | xargs tar -xzf

# Version info
version:
	@echo "NLP3 version:"
	python3 -c "from src.nlp3 import __version__; print(__version__)"

# Check if all tests pass before commit
pre-commit: test-all lint
