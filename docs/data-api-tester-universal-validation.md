# Data API Tester: Uniwersalne Testowanie i Walidacja API

**Status:** ✅ Gotowy do użycia  
**Organizacja:** WronAI  
**Repozytorium:** wronai/data-api-tester  
**Data:** Styczeń 2026

---

## O projekcie

**Data API Tester** to framework Docker do testowania i walidacji różnych typów API z jednego miejsca. Obsługuje REST, GraphQL, SOAP/XML, WebSocket i pliki JSON/YAML z pełnym systemem walidacji odpowiedzi.

```bash
# Quick start
docker-compose up -d
docker-compose run api-tester run --tags smoke
```

## Motywacja

W nowoczesnych projektach często pracujemy z wieloma typami API jednocześnie: REST do CRUD, GraphQL do złożonych zapytań, WebSocket do real-time, SOAP do legacy systemów. Potrzebowaliśmy jednego narzędzia, które:

1. **Unifikuje testowanie** - jeden format konfiguracji dla wszystkich API
2. **Waliduje odpowiedzi** - nie tylko status HTTP, ale strukturę danych
3. **Działa w Docker** - łatwe CI/CD i izolowane środowisko
4. **Dostarcza mock serwery** - do development i testów

## Architektura

```
┌──────────────────────────────────────────────────────┐
│                   Docker Compose                      │
├──────────────────────────────────────────────────────┤
│                                                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  │
│  │ API Tester  │  │  REST Mock  │  │GraphQL Mock │  │
│  │  (Python)   │  │  (Express)  │  │  (Apollo)   │  │
│  └──────┬──────┘  └─────────────┘  └─────────────┘  │
│         │                                            │
│         │         ┌─────────────┐  ┌─────────────┐  │
│         └────────▶│ WebSocket   │  │  SOAP Mock  │  │
│                   │   Mock      │  │  (Flask)    │  │
│                   └─────────────┘  └─────────────┘  │
│                                                      │
└──────────────────────────────────────────────────────┘
```

## Kluczowe funkcjonalności

### Obsługiwane typy API

| Typ | Adapter | Technologia |
|-----|---------|-------------|
| REST | `RESTAdapter` | httpx (async) |
| GraphQL | `GraphQLAdapter` | gql + httpx |
| WebSocket | `WebSocketAdapter` | websockets |
| SOAP/XML | `SOAPAdapter` | zeep + lxml |
| File | `FileAdapter` | json, yaml, xml |

### System walidacji

```yaml
validations:
  - name: user_has_email
    path: $.data.email
    type_check: string
    pattern: "^[\\w.-]+@[\\w.-]+\\.\\w+$"
    required: true
    
  - name: items_count
    path: $.items
    type_check: array
    min_length: 1
    max_length: 100
```

### Reguły walidacji

- **expected** - dokładna wartość
- **type_check** - typ danych (string, int, array, object...)
- **required** - pole wymagane
- **min_length / max_length** - długość
- **pattern** - regex pattern
- **custom_validator** - własna funkcja walidacji

## Docker Compose Services

```yaml
services:
  api-tester:     # Główny tester (Python)
  rest-mock:      # Express.js REST API - port 3000
  graphql-mock:   # Apollo GraphQL - port 4000
  json-server:    # JSON Server - port 3001
  websocket-mock: # Python WebSocket - port 8765
  soap-mock:      # Flask SOAP - port 8080
  redis:          # Cache wyników - port 6379
  result-viewer:  # Nginx (HTML results) - port 8888
```

## Przykładowa konfiguracja

```yaml
apis:
  - type: rest
    name: User API
    base_url: http://rest-mock:3000
    endpoints:
      - name: List Users
        url: /api/users
        method: GET
        expected_status: 200
        tags: [users, smoke]
        validations:
          - name: data_array
            path: $.data
            type_check: array
          - name: pagination
            path: $.meta.total
            type_check: integer

  - type: graphql
    name: GraphQL API
    base_url: http://graphql-mock:4000
    endpoints:
      - name: Query Users
        body:
          query: "{ users { id name } }"
        validations:
          - name: users_returned
            path: $.users
            type_check: array
```

## CLI

```bash
# Uruchom wszystkie testy
docker-compose run api-tester run

# Filtruj po tagach
docker-compose run api-tester run --tags smoke,users

# Quick test URL
docker-compose run api-tester quick http://api.example.com/health

# Waliduj plik
docker-compose run api-tester validate data.json schema.json

# Eksport do HTML
docker-compose run api-tester run --output /app/results/report.html --format html
```

## Wynik testów

```
                     Test Results                      
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┳━━━━━━┳━━━━━━━━━┓
┃ Endpoint       ┃ Type    ┃ Status   ┃ HTTP ┃ Time    ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━╇━━━━━━╇━━━━━━━━━┩
│ Health Check   │ rest    │ ✓ PASSED │ 200  │ 15.2ms  │
│ List Users     │ rest    │ ✓ PASSED │ 200  │ 23.1ms  │
│ GraphQL Users  │ graphql │ ✓ PASSED │ 200  │ 45.3ms  │
│ WebSocket Echo │ ws      │ ✓ PASSED │ -    │ 8.5ms   │
└────────────────┴─────────┴──────────┴──────┴─────────┘

Summary:
  Total: 4 | Passed: 4 | Failed: 0
  Success Rate: 100.0%
  Total Time: 92.1ms
```

## Integracja z NLP2Tree

Data API Tester będzie zintegrowany z NLP2Tree jako adapter do nawigacji po strukturach API:

```python
# Przyszła integracja
from nlp2tree import TreeNavigator
from nlp2tree.adapters import OpenAPIAdapter

nav = TreeNavigator(adapter=OpenAPIAdapter())

# Nawigacja po OpenAPI spec
nav.query("znajdź endpointy wymagające autoryzacji", source=openapi_spec)
nav.query("pokaż schematy z polem email", source=openapi_spec)
```

## Roadmap

### Q1 2026
- [x] REST Adapter
- [x] GraphQL Adapter
- [x] WebSocket Adapter
- [x] SOAP Adapter
- [ ] gRPC Adapter

### Q2 2026
- [ ] Integracja z NLP2Tree
- [ ] Plugin CI/CD (GitHub Actions, GitLab CI)
- [ ] Dashboard web UI
- [ ] Performance testing mode

## Linki

- **Dokumentacja:** README.md
- **Powiązane:** [NLP2Tree](nlp2tree-universal-context-navigator.md), [NLP2CMD](nlp2cmd-production-ready-nlp-framework.md)

---

*Licencja: MIT*
