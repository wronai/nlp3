# NLP2Tree - Makefile
.PHONY: help install install-dev test test-cov lint format clean build publish logs

# Default target
help:
	@echo "╔═══════════════════════════════════════════════════════════╗"
	@echo "║              NLP2Tree - Available Commands              ║"
	@echo "╠═══════════════════════════════════════════════════════════╣"
	@echo "║  make install      - Install package in development mode  ║"
	@echo "║  make install-dev  - Install with dev dependencies        ║"
	@echo "║  make test         - Run unit tests                       ║"
	@echo "║  make test-cov     - Run tests with coverage               ║"
	@echo "║  make lint         - Run linting checks                   ║"
	@echo "║  make format       - Format code                          ║"
	@echo "║  make clean        - Clean build artifacts                ║"
	@echo "║  make build        - Build package for distribution       ║"
	@echo "║  make publish      - Publish to PyPI                      ║"
	@echo "║  make logs         - Show and manage logs                 ║"
	@echo "╚═══════════════════════════════════════════════════════════╝"

# Install package
install:
	pip install -e .

# Install with dev dependencies
install-dev:
	pip install -e ".[dev]"

# Run unit tests
test:
	python -m pytest tests/ -v

# Run tests with coverage
test-cov:
	python -m pytest tests/ -v --cov=src --cov-report=html --cov-report=term

# Run linting
lint:
	ruff check src/ tests/
	mypy src/

# Format code
format:
	ruff format src/ tests/
	black src/ tests/

# Clean build artifacts
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Build package for distribution
build: clean
	python -m build

# Publish to PyPI
publish: build
	python -m twine upload dist/*

# Development setup
dev: install-dev
	@echo "Development environment setup complete!"
	@echo "Run 'make test' to verify installation"

# Quick test of CLI
test-cli:
	nlp2tree --help
	nlp2tree parse "znajdź pliki .py"
	nlp2tree explore '{"test": "data"}' --depth 2

# Show and manage logs
logs:
	@echo "=== NLP2Tree Logs ==="
	@mkdir -p logs
	@if [ -d "logs" ] && [ -n "$$(ls -A logs 2>/dev/null)" ]; then \
		echo "Available log files:"; \
		ls -la logs/; \
		echo ""; \
		echo "Recent log entries:"; \
		for log in logs/*.log; do \
			if [ -f "$$log" ]; then \
				echo "--- $$log ---"; \
				tail -n 20 "$$log" 2>/dev/null || echo "File empty or unreadable"; \
				echo ""; \
			fi; \
		done; \
	else \
		echo "No log files found in logs/ directory"; \
		echo "Logs directory created for future log files"; \
	fi
	@echo ""
	@echo "=== System Logs ==="
	@echo "Recent pytest activity:"
	@if [ -f ".pytest_cache/.pytest_version" ]; then \
		echo "Pytest cache found"; \
		ls -la .pytest_cache/ 2>/dev/null | head -5; \
	else \
		echo "No pytest cache found"; \
	fi
	@echo ""
	@echo "Recent git activity:"
	@git log --oneline -n 5 2>/dev/null || echo "Not a git repository or no history"
