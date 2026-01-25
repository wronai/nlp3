# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-25

### Added
- Initial release
- REST API adapter with httpx (async)
- GraphQL API adapter
- WebSocket adapter
- SOAP/XML adapter
- File-based adapter (JSON, YAML, XML)
- Response validation system
  - Type checking
  - Pattern matching
  - Length validation
  - Required field checking
  - Custom validators
- Tree adapter for NLP2Tree integration
- Docker Compose setup with mock services:
  - REST Mock (Express.js)
  - GraphQL Mock (Apollo Server)
  - WebSocket Mock (Python)
  - SOAP Mock (Flask)
  - JSON Server
- JSON Schema validation support
- CLI interface with Typer
- Rich terminal output
- HTML and JSON report export
- Makefile for common commands
- Comprehensive test suite

### Mock Services
- REST API with users, products, orders endpoints
- GraphQL API with queries and mutations
- WebSocket server with pub/sub support
- SOAP/XML service with WSDL

### Documentation
- README with usage examples
- Configuration examples
- Schema definitions

## [Unreleased]

### Planned
- gRPC adapter
- OpenAPI schema validation
- Performance testing mode
- CI/CD integration examples
- Web UI dashboard
