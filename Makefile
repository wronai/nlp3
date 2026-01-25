# Data API Tester - Makefile
.PHONY: help build up down test test-smoke test-rest test-graphql logs clean shell quick validate examples

# Default target
help:
	@echo "╔═══════════════════════════════════════════════════════════╗"
	@echo "║           Data API Tester - Available Commands            ║"
	@echo "╠═══════════════════════════════════════════════════════════╣"
	@echo "║  make build        - Build all Docker images              ║"
	@echo "║  make up           - Start all services                   ║"
	@echo "║  make down         - Stop all services                    ║"
	@echo "║  make test         - Run all API tests                    ║"
	@echo "║  make test-smoke   - Run smoke tests only                 ║"
	@echo "║  make test-rest    - Run REST API tests only              ║"
	@echo "║  make test-graphql - Run GraphQL tests only               ║"
	@echo "║  make logs         - View service logs                    ║"
	@echo "║  make shell        - Open shell in tester container       ║"
	@echo "║  make clean        - Remove containers and volumes        ║"
	@echo "║  make quick URL=   - Quick test a single URL              ║"
	@echo "║  make examples     - Run all example scripts               ║"
	@echo "╚═══════════════════════════════════════════════════════════╝"

# Build all images
build:
	docker-compose build

# Start services
up:
	docker-compose up -d
	@echo "Waiting for services to be ready..."
	@sleep 5
	@echo "Services started!"
	@echo "  REST API:    http://localhost:3000"
	@echo "  GraphQL:     http://localhost:4000"
	@echo "  JSON Server: http://localhost:3001"
	@echo "  WebSocket:   ws://localhost:8765"
	@echo "  SOAP:        http://localhost:8080"
	@echo "  Results:     http://localhost:8888"

# Stop services
down:
	docker-compose down

# Run all tests
test:
	docker-compose run --rm api-tester run --config config/test-config.yaml

# Run smoke tests
test-smoke:
	docker-compose run --rm api-tester run --tags smoke

# Run REST tests
test-rest:
	docker-compose run --rm api-tester run --tags rest

# Run GraphQL tests
test-graphql:
	docker-compose run --rm api-tester run --tags graphql

# Run tests with HTML report
test-report:
	docker-compose run --rm api-tester run --output /app/results/report.html --format html
	@echo "Report saved to results/report.html"

# Run tests with JSON output
test-json:
	docker-compose run --rm api-tester run --output /app/results/report.json --format json
	@echo "Report saved to results/report.json"

# View logs
logs:
	docker-compose logs -f

# View specific service logs
logs-%:
	docker-compose logs -f $*

# Open shell in tester container
shell:
	docker-compose run --rm api-tester shell

# Quick test a URL
quick:
ifndef URL
	@echo "Usage: make quick URL=http://example.com/api/health"
else
	docker-compose run --rm api-tester quick $(URL)
endif

# Validate a file
validate:
ifndef FILE
	@echo "Usage: make validate FILE=data.json SCHEMA=schemas/user.json"
else
ifndef SCHEMA
	@echo "Usage: make validate FILE=data.json SCHEMA=schemas/user.json"
else
	docker-compose run --rm api-tester validate $(FILE) $(SCHEMA)
endif
endif

# Clean up
clean:
	docker-compose down -v --remove-orphans
	rm -rf results/*.json results/*.html
	@echo "Cleaned up containers, volumes, and results"

# Rebuild and restart
restart: down build up

# Run Python unit tests (local)
pytest:
	pytest tests/ -v

# Run Python unit tests with coverage
pytest-cov:
	pytest tests/ -v --cov=src --cov-report=html

# Check service health
health:
	@echo "Checking services..."
	@curl -sf http://localhost:3000/health && echo "✓ REST API OK" || echo "✗ REST API FAILED"
	@curl -sf http://localhost:4000/.well-known/apollo/server-health 2>/dev/null && echo "✓ GraphQL OK" || echo "✗ GraphQL FAILED"
	@curl -sf http://localhost:3001/profile && echo "✓ JSON Server OK" || echo "✗ JSON Server FAILED"
	@curl -sf http://localhost:8080/health && echo "✓ SOAP OK" || echo "✗ SOAP FAILED"

# Development: watch and run tests
dev:
	docker-compose up -d
	@echo "Development mode - services running"
	@echo "Run 'make test' to execute tests"

# Run all examples
examples:
	@echo "=== Running All Examples ==="
	@echo "Starting services..."
	docker-compose up -d
	@sleep 5
	@echo ""
	@echo "=== REST API Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/rest/basic_rest.py"
	@echo ""
	@echo "=== GraphQL Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/graphql/basic_graphql.py"
	@echo ""
	@echo "=== WebSocket Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/websocket/basic_websocket.py"
	@echo ""
	@echo "=== File-based Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/file/basic_file.py"
	@echo ""
	@echo "=== Tree Navigation Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/tree/tree_navigation.py"
	@echo ""
	@echo "=== Validation Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/validation/validation_examples.py"
	@echo ""
	@echo "=== Advanced Combined Examples ==="
	docker-compose run --rm --entrypoint bash api-tester -c "cd /app && python examples/combined/advanced_examples.py"
	@echo ""
	@echo "=== All Examples Complete ==="
