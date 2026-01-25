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

## [1.0.9] - 2026-01-25

### Added
- **Default YAML output for grep-like commands**
  - `nlp3 filename` - YAML output by default
  - `nlp3 path` - YAML output by default  
  - `nlp3 content` - YAML output by default
  - `nlp3 search text` - YAML output by default
- **--explain option for all grep-like commands**
  - Shows search method explanations
  - Adds "explanation" field to JSON/YAML output
  - Displays explanations in text format
- **YAML output option for function search commands**
  - `nlp3 function --yaml`
  - `nlp3 function-name --yaml`
  - `nlp3 function-content --yaml`
  - `nlp3 function-input --yaml`
  - `nlp3 function-output --yaml`
- **Updated documentation**
  - README.md with YAML examples
  - QUICKSTART.md with format explanations
  - Use cases with --explain examples

### Changed
- **Output format hierarchy**
  - Grep-like commands: YAML (default) → JSON → Text
  - Function commands: Text (default) → JSON → YAML
- **Improved command line interface**
  - Better format option handling
  - Consistent --explain behavior
  - Clearer help messages

### Fixed
- **Command argument passing**
  - Fixed YAML flag propagation to search commands
  - Improved parameter handling for function commands

