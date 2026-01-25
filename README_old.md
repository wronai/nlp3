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

## 🌳 NLP2Tree - Nawigacja po drzewach w języku naturalnym

NLP2Tree to komponent do nawigacji po strukturach drzewiastych przy użyciu języka naturalnego. Możesz eksplorować system plików, JSON, YAML i inne struktury danych używając polskich lub angielskich komend.

### 📋 Instalacja

```bash
# Instalacja w trybie development
pip install -e .

# Lub z dependencies deweloperskimi
pip install -e ".[dev]"

# Uruchomienie (development)
PYTHONPATH=src python3 -m nlp2tree.cli query "znajdź pliki .py" ./src
```

### ✅ Status: Działające funkcje

NLP2Tree jest **w pełni funkcjonalny** do nawigacji po systemie plików z obsługą języka polskiego i angielskiego.

### 🚀 Komendy NLP2Tree

#### Podstawowe komendy

```bash
# Zapytanie w języku naturalnym (działa!)
PYTHONPATH=src python3 -m nlp2tree.cli query "znajdź pliki .py" ./src

# Eksploracja struktury
PYTHONPATH=src python3 -m nlp2tree.cli explore /home/user/projects --depth 2 --format tree

# Analiza zapytania NLP
PYTHONPATH=src python3 -m nlp2tree.cli parse "pokaż pliki zmodyfikowane w ostatnim tygodniu"
```

#### ✅ Działające przykłady

**System plików:**
```bash
# ✅ Znajdź pliki po rozszerzeniu (działa!)
PYTHONPATH=src python3 -m nlp2tree.cli query "znajdź wszystkie pliki .py" ./src

# ✅ Filtrowanie po rozmiarze
PYTHONPATH=src python3 -m nlp2tree.cli query "pliki większe niż 10KB" ./docs

# ✅ Po dacie modyfikacji
PYTHONPATH=src python3 -m nlp2tree.cli query "pliki zmodyfikowane w ostatnim tygodniu" ./src

# ✅ Rekurencyjne wyszukiwanie
PYTHONPATH=src python3 -m nlp2tree.cli query "znajdź wszystkie README w podkatalogach" . --preload
```

**Struktury JSON/YAML:**
```bash
# JSON jako string
PYTHONPATH=src python3 -m nlp2tree.cli query "pokaż użytkowników z Warszawy" '{"users": [{"name": "Jan", "city": "Warszawa"}]}'

# Plik JSON
PYTHONPATH=src python3 -m nlp2tree.cli query "konfiguracja bazy danych" ./config/database.json

# Plik YAML
PYTHONPATH=src python3 -m nlp2tree.cli query "ustawienia serwera" ./docker-compose.yml
```

**Formaty wyjściowe:**
```bash
# Tabela (domyślnie)
PYTHONPATH=src python3 -m nlp2tree.cli query "pliki .py" ./src --format table

# Drzewo
PYTHONPATH=src python3 -m nlp2tree.cli explore ./src --format tree --depth 3

# JSON
PYTHONPATH=src python3 -m nlp2tree.cli query "konfiguracja" ./config.json --format json
```

#### Wszystkie opcje

```bash
# Główne komendy
PYTHONPATH=src python3 -m nlp2tree.cli query <zapytanie> <źródło> [opcje]
PYTHONPATH=src python3 -m nlp2tree.cli explore <źródło> [opcje]  
PYTHONPATH=src python3 -m nlp2tree.cli parse <zapytanie>

# Opcje query
--format, -f    # table, tree, json (domyślnie: table)
--preload       # Preload wszystkie dzieci (dla dużych struktur)

# Opcje explore
--depth, -d     # Maksymalna głębokość (domyślnie: 3)
--format, -f    # tree, table (domyślnie: tree)

# Pomoc
PYTHONPATH=src python3 -m nlp2tree.cli --help
PYTHONPATH=src python3 -m nlp2tree.cli query --help
PYTHONPATH=src python3 -m nlp2tree.cli explore --help
PYTHONPATH=src python3 -m nlp2tree.cli parse --help
```

#### ✅ Przykłady zaawansowane

```bash
# ✅ Łączenie zapytań
PYTHONPATH=src python3 -m nlp2tree.cli query "pliki konfiguracyjne YAML lub JSON" ./config

# ✅ Złożone predykaty  
PYTHONPATH=src python3 -m nlp2tree.cli query "pliki Python większe niż 5KB zmodyfikowane wczoraj" ./src

# ✅ Eksploracja z głębokością
PYTHONPATH=src python3 -m nlp2tree.cli explore ./ --depth 4 --format table | head -20

# ✅ Analiza zapytania
PYTHONPATH=src python3 -m nlp2tree.cli parse "znajdź wszystkie pliki .js w folderze components zawierające 'React'"
```

### 🎯 **Wynik działania**

Przykładowy wynik dla `PYTHONPATH=src python3 -m nlp2tree.cli query "znajdź pliki .py" ./src`:

```
Parsed intent: find
                           Query: 'znajdź pliki .py'                            
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ Name                ┃ Type ┃   Size ┃ Modified         ┃ Path                ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ __init__.py         │ leaf │  1.5KB │ 2026-01-25 13:48 │ src/__init__.py     │
│ api_tester.py       │ leaf │ 32.0KB │ 2026-01-25 13:20 │ src/api_tester.py   │
│ cli.py              │ leaf │  9.3KB │ 2026-01-25 15:09 │ src/nlp2tree/cli.py │
│ core.py             │ leaf │  7.4KB │ 2026-01-25 15:11 │ src/nlp2tree/core.… │
│ nlp.py              │ leaf │  9.3KB │ 2026-01-25 15:10 │ src/nlp2tree/nlp.py │
└─────────────────────┴──────┴────────┴──────────────────┴─────────────────────┘
```

## 📋 Obsługiwane typy API

| Typ | Adapter | Status |
|-----|---------|--------|
| **Pliki systemowe** | `FilesystemAdapter` | ✅ **Działający** |
| JSON | `JsonAdapter` | ✅ Gotowy |
| YAML | `YamlAdapter` | ✅ Gotowy |
| REST | `RESTAdapter` | ✅ Gotowy |
| GraphQL | `GraphQLAdapter` | ✅ Gotowy |
| WebSocket | `WebSocketAdapter` | ✅ Gotowy |
| SOAP/XML | `SOAPAdapter` | ✅ Gotowy |
| File (JSON/YAML) | `FileAdapter` | ✅ Gotowy |
| gRPC | `GRPCAdapter` | 🔜 Planowany |

## 🎯 **Funkcjonalności NLP2Tree**

### ✅ **Działające:**
- 🔍 **Wyszukiwanie plików** po rozszerzeniu, nazwie, rozmiarze, dacie modyfikacji
- 🌳 **Eksploracja drzewiasta** z kontrolą głębokości
- 📊 **Różne formaty wyjściowe** (tabela, drzewo, JSON)
- 🇵🇱 **Polski NLP** - obsługa zapytań w języku polskim
- 🇺🇸 **Angielski NLP** - obsługa zapytań w języku angielskim
- 🔄 **Rekurencyjne przeszukiwanie** katalogów
- 📈 **Rich output** z kolorowymi tabelami

### 🔧 **Wbudowane predykaty:**
- `extension` - filtrowanie po rozszerzeniu pliku
- `name` - filtrowanie po nazwie (contains, equals)
- `size` - filtrowanie po rozmiarze (>, <, =)
- `modified` - filtrowanie po dacie modyfikacji
- `type` - filtrowanie po typie węzła
- `contains` - wyszukiwanie w zawartości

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

Apache 2.0 License

---

**WronAI** | [GitHub](https://github.com/wronai) | [Prototypowanie.pl](https://www.prototypowanie.pl)
