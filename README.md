# Data API Tester

**Universal API Testing & Validation Framework**

Testuj różne typy API (REST, GraphQL, SOAP, WebSocket) z jednego miejsca, z pełną walidacją odpowiedzi.

## 🚀 Quick Start

```bash
# Uruchom całe środowisko z mock API
docker-compose up -d

# Uruchom testy
docker-compose run api-tester run --all

# Lub uruchom testy z filtrowaniem
docker-compose run api-tester run --tags smoke
```

## 📋 Obsługiwane typy API

| Typ | Adapter | Status |
|-----|---------|--------|
| REST | `RESTAdapter` | ✅ Gotowy |
| GraphQL | `GraphQLAdapter` | ✅ Gotowy |
| WebSocket | `WebSocketAdapter` | ✅ Gotowy |
| SOAP/XML | `SOAPAdapter` | ✅ Gotowy |
| File (JSON/YAML) | `FileAdapter` | ✅ Gotowy |
| gRPC | `GRPCAdapter` | 🔜 Planowany |

## 🏗️ Architektura

```
┌─────────────────────────────────────────────────────────┐
│                    API Tester Core                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐  │
│   │ Config      │   │ Validator   │   │ Reporter    │  │
│   │ Loader      │──▶│ Engine      │──▶│ (JSON/HTML) │  │
│   └─────────────┘   └─────────────┘   └─────────────┘  │
│                            │                            │
└────────────────────────────┼────────────────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│  REST Adapter   │ │ GraphQL Adapter │ │ WebSocket Adapt │
│  (httpx)        │ │ (gql)           │ │ (websockets)    │
└─────────────────┘ └─────────────────┘ └─────────────────┘
```

## 📦 Struktura projektu

```
data-api-tester/
├── docker-compose.yml      # Orkiestracja kontenerów
├── Dockerfile              # Obraz głównego testera
├── requirements.txt        # Zależności Python
├── entrypoint.sh          # Skrypt startowy
├── src/
│   ├── __init__.py
│   └── api_tester.py      # Główny moduł
├── config/
│   └── test-config.yaml   # Konfiguracja testów
├── schemas/
│   ├── user.json          # JSON Schema dla walidacji
│   └── api-response.json
├── mocks/
│   ├── rest/              # Mock REST API (Express)
│   ├── graphql/           # Mock GraphQL (Apollo)
│   ├── websocket/         # Mock WebSocket
│   ├── soap/              # Mock SOAP/XML
│   └── json-server/       # JSON Server
├── tests/
│   └── test_api_tester.py
└── results/               # Wyniki testów
```

## 🔧 Konfiguracja testów

Testy definiuje się w pliku YAML:

```yaml
apis:
  - type: rest
    name: My REST API
    base_url: http://api.example.com
    endpoints:
      - name: Get Users
        url: /api/users
        method: GET
        expected_status: 200
        tags: [users, smoke]
        validations:
          - name: data_is_array
            path: $.data
            type_check: array
          - name: has_pagination
            path: $.meta.total
            type_check: integer
            required: true
```

## ✅ Reguły walidacji

| Reguła | Opis | Przykład |
|--------|------|----------|
| `expected` | Oczekiwana wartość | `expected: "active"` |
| `type_check` | Sprawdzenie typu | `type_check: array` |
| `required` | Pole wymagane | `required: true` |
| `min_length` | Minimalna długość | `min_length: 1` |
| `max_length` | Maksymalna długość | `max_length: 100` |
| `pattern` | Regex pattern | `pattern: "^[a-z]+$"` |

### Obsługiwane typy

- `string` / `str`
- `integer` / `int`
- `float` / `number`
- `boolean` / `bool`
- `array` / `list`
- `object` / `dict`
- `null` / `none`

## 🖥️ CLI

```bash
# Uruchom wszystkie testy
./entrypoint.sh run

# Filtruj po tagach
./entrypoint.sh run --tags smoke,users

# Quick test pojedynczego URL
./entrypoint.sh quick https://api.example.com/health

# Waliduj plik JSON
./entrypoint.sh validate data.json schemas/user.json

# Eksport wyników
./entrypoint.sh run --output results/report.json
./entrypoint.sh run --output results/report.html --format html
```

## 🐳 Docker Compose Services

| Service | Port | Opis |
|---------|------|------|
| `api-tester` | - | Główny tester |
| `rest-mock` | 3000 | Mock REST API |
| `graphql-mock` | 4000 | Mock GraphQL API |
| `json-server` | 3001 | JSON Server |
| `websocket-mock` | 8765 | Mock WebSocket |
| `soap-mock` | 8080 | Mock SOAP |
| `redis` | 6379 | Cache wyników |
| `result-viewer` | 8888 | Przeglądarka wyników |

## 🐍 Python API

```python
from src.api_tester import APITester, APIEndpoint, ValidationRule, APIType
import asyncio

# Inicjalizacja
tester = APITester()
tester.register_adapter(APIType.REST, RESTAdapter("http://localhost:3000"))

# Dodaj endpoint
tester.add_endpoint(APIEndpoint(
    name="Health",
    url="/health",
    validations=[
        ValidationRule(name="status", path="$.status", expected="healthy")
    ]
), APIType.REST)

# Uruchom testy
result = asyncio.run(tester.run_tests())
tester.print_results(result)
```

## 📊 Przykładowy output

```
                     Test Results                      
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┳━━━━━━┳━━━━━━━━━┓
┃ Endpoint       ┃ Type    ┃ Status   ┃ HTTP ┃ Time    ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━╇━━━━━━╇━━━━━━━━━┩
│ Health Check   │ rest    │ ✓ PASSED │ 200  │ 15.2ms  │
│ List Users     │ rest    │ ✓ PASSED │ 200  │ 23.1ms  │
│ GraphQL Users  │ graphql │ ✓ PASSED │ 200  │ 45.3ms  │
│ User Not Found │ rest    │ ✓ PASSED │ 404  │ 12.8ms  │
└────────────────┴─────────┴──────────┴──────┴─────────┘

Summary:
  Total: 4
  Passed: 4
  Failed: 0
  Success Rate: 100.0%
  Total Time: 96.4ms
```

## 🔗 Integracja z NLP2Tree

Ten projekt jest częścią ekosystemu WronAI i będzie zintegrowany z [NLP2Tree](../articles/nlp2tree-universal-context-navigator.md) jako adapter do nawigacji po strukturach API.

```python
# Przyszła integracja
from nlp2tree import TreeNavigator
from nlp2tree.adapters import APIAdapter

nav = TreeNavigator(adapter=APIAdapter())
nav.query("znajdź endpointy wymagające autoryzacji", source=openapi_spec)
```

## 📄 Licencja

MIT License

---

**WronAI** | [GitHub](https://github.com/wronai) | [Prototypowanie.pl](https://www.prototypowanie.pl)
