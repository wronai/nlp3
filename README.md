# NLP3 - Universal Context Navigator

**Navigate any data structure using natural language**

NLP3 to uniwersalny nawigator po strukturach danych, który pozwala eksplorować system plików, JSON, YAML, HTML, API i inne źródła danych za pomocą zapytań w języku naturalnym (polskim i angielskim).

## 🚀 Quick Start

```bash
# Instalacja
pip install -e .

# Eksploracja systemu plików
PYTHONPATH=src python3 -m nlp3 explore ./src --depth 3

# Zapytanie w języku naturalnym
PYTHONPATH=src python3 -m nlp3 query "znajdź wszystkie pliki Python" ./src

# Analiza zapytania NLP
PYTHONPATH=src python3 -m nlp3 parse "pokaż pliki zmodyfikowane w ostatnim tygodniu"
```

## 🌳 Obsługiwane struktury danych

### 📁 System plików
```bash
# Eksploracja katalogów
PYTHONPATH=src python3 -m nlp3 explore ./project --depth 2 --format table

# Wyszukiwanie plików
PYTHONPATH=src python3 -m nlp3 query "znajdź wszystkie pliki .py" ./src

# Filtrowanie po rozmiarze
PYTHONPATH=src python3 -m nlp3 query "pliki większe niż 10KB" ./docs

# Po dacie modyfikacji
PYTHONPATH=src python3 -m nlp3 query "pliki zmodyfikowane w ostatnim tygodniu" ./src
```

### 📄 Struktury JSON/YAML
```bash
# JSON jako string
PYTHONPATH=src python3 -m nlp3 query "pokaż użytkowników z Warszawy" '{"users": [{"name": "Jan", "city": "Warszawa"}]}'

# Plik JSON
PYTHONPATH=src python3 -m nlp3 query "konfiguracja bazy danych" ./config/database.json

# Plik YAML
PYTHONPATH=src python3 -m nlp3 query "ustawienia serwera" ./docker-compose.yml

# Eksploracja złożonych struktur
PYTHONPATH=src python3 -m nlp3 explore ./api-response.json --depth 4 --format table
```

### 🌐 HTML - DOM Navigation
```bash
# Eksploracja stron WWW
PYTHONPATH=src python3 -m nlp3 explore ./docs/index.html --depth 3

# Wyszukiwanie elementów HTML
PYTHONPATH=src python3 -m nlp3 query "znajdź tag h1" ./docs/index.html

# Filtrowanie po klasach CSS
PYTHONPATH=src python3 -m nlp3 query "znajdź class navigation" ./docs/index.html

# Wyszukiwanie po ID
PYTHONPATH=src python3 -m nlp3 query "znajdź id main-content" ./docs/index.html

# Analiza dokumentacji API
PYTHONPATH=src python3 -m nlp3 explore ./docs/api.html --format table

# Python API dla zaawansowanego wyszukiwania
python -c "
from nlp3.adapters.html import HTMLAdapter
import asyncio

async def analyze_html():
    adapter = HTMLAdapter()
    tree = await adapter.build_tree('docs/index.html')
    # Wyszukiwanie w zawartości HTML
    # Znajdź sekcje, endpointy, elementy

asyncio.run(analyze_html())
"
```

### 🚀 REST API - Response Navigation
```bash
# Eksploracja API responses
PYTHONPATH=src python3 -m nlp3 query "znajdź status" https://httpbin.org/status/200

# Analiza danych z API
PYTHONPATH=src python3 -m nlp3 query "znajdź data" https://httpbin.org/json

# Inspekcja struktury API
PYTHONPATH=src python3 -m nlp3 inspect https://httpbin.org/json --depth 3
```

## 🧠 NLP Engine

### Rozpoznawane intencje
- **find** - znajdź elementy
- **list** - wylistuj zawartość  
- **count** - policz elementy

### Przykłady zapytań
```bash
# Polskie
PYTHONPATH=src python3 -m nlp3 parse "znajdź wszystkie pliki .py"
PYTHONPATH=src python3 -m nlp3 parse "ile jest plików w katalogu"
PYTHONPATH=src python3 -m nlp3 parse "pokaż wszystkie moduły"

# Angielskie
PYTHONPATH=src python3 -m nlp3 parse "find all python files"
PYTHONPATH=src python3 -m nlp3 parse "count files in directory"
PYTHONPATH=src python3 -m nlp3 parse "list all modules"
```

### Predykaty (działające)
```bash
# Rozmiar
PYTHONPATH=src python3 -m nlp3 query "pliki większe niż 10MB" ./data

# Nazwa
PYTHONPATH=src python3 -m nlp3 query "pliki nazwane 'config'" ./etc

# Rozszerzenie
PYTHONPATH=src python3 -m nlp3 query "znajdź pliki .py" ./src

# Data modyfikacji
PYTHONPATH=src python3 -m nlp3 query "pliki zmodyfikowane w ostatnim tygodniu" ./src

# HTML tag
PYTHONPATH=src python3 -m nlp3 query "znajdź tag h1" ./index.html

# HTML class
PYTHONPATH=src python3 -m nlp3 query "znajdź class navigation" ./index.html

# HTML ID
PYTHONPATH=src python3 -m nlp3 query "znajdź id main-content" ./index.html

# API status
PYTHONPATH=src python3 -m nlp3 query "znajdź status 200" https://api.example.com
```

## 📋 Komendy CLI

### Podstawowe komendy
```bash
# Główne komendy
PYTHONPATH=src python3 -m nlp3 query <zapytanie> <źródło> [opcje]
PYTHONPATH=src python3 -m nlp3 explore <źródło> [opcje]  
PYTHONPATH=src python3 -m nlp3 parse <zapytanie>
PYTHONPATH=src python3 -m nlp3 inspect <źródło> [opcje]

# Opcje query
--format, -f    # table, tree, json, html (domyślnie: table)
--preload       # Preload wszystkie dzieci (dla dużych struktur)

# Opcje explore
--depth, -d     # Maksymalna głębokość (domyślnie: 3)
--format, -f    # tree, table (domyślnie: tree)

# Opcje inspect
--depth, -d     # Maksymalna głębokość inspekcji (domyślnie: 3)

# Pomoc
PYTHONPATH=src python3 -m nlp3 --help
PYTHONPATH=src python3 -m nlp3 query --help
PYTHONPATH=src python3 -m nlp3 explore --help
PYTHONPATH=src python3 -m nlp3 parse --help
PYTHONPATH=src python3 -m nlp3 inspect --help
```

### Przykłady zaawansowane
```bash
# Łączenie zapytań
PYTHONPATH=src python3 -m nlp3 query "pliki konfiguracyjne YAML lub JSON" ./config

# Złożone predykaty  
PYTHONPATH=src python3 -m nlp3 query "pliki Python większe niż 5KB zmodyfikowane wczoraj" ./src

# Eksploracja z głębokością
PYTHONPATH=src python3 -m nlp3 explore ./ --depth 4 --format table | head -20

# Analiza zapytania
PYTHONPATH=src python3 -m nlp3 parse "znajdź wszystkie pliki .js w folderze components zawierające 'React'"

# Inspekcja API
PYTHONPATH=src python3 -m nlp3 inspect https://httpbin.org/json --depth 3

# Generowanie raportów HTML
PYTHONPATH=src python3 -m nlp3 query "znajdź tag h1" ./docs/index.html --format html
```

### 🎯 **Wynik działania**

Przykładowy wynik dla `PYTHONPATH=src python3 -m nlp3 query "znajdź pliki .py" ./src`:

```
Parsed intent: find
                           Query: 'znajdź pliki .py'                            
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ Name                ┃ Type ┃   Size ┃ Modified         ┃ Path                ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ __init__.py         │ leaf │  1.5KB │ 2026-01-25 13:48 │ src/__init__.py     │
│ api_tester.py       │ leaf │ 32.0KB │ 2026-01-25 13:20 │ src/api_tester.py   │
│ cli.py              │ leaf │  9.3KB │ 2026-01-25 15:09 │ src/nlp3/cli.py     │
│ core.py             │ leaf │  7.4KB │ 2026-01-25 15:11 │ src/nlp3/core.…     │
│ nlp.py              │ leaf │  9.3KB │ 2026-01-25 15:10 │ src/nlp3/nlp.py     │
└─────────────────────┴──────┴────────┴──────────────────┴─────────────────────┘
```

## 📋 Obsługiwane typy danych

| Typ | Adapter | Status |
|-----|---------|--------|
| **Pliki systemowe** | `FilesystemAdapter` | ✅ **Działający** |
| **HTML DOM** | `HTMLAdapter` | ✅ **Działający** |
| **REST API** | `RESTAdapter` | ✅ **Działający** |
| JSON | `JsonAdapter` | ✅ Gotowy |
| YAML | `YamlAdapter` | ✅ Gotowy |
| GraphQL | `GraphQLAdapter` | 🔜 Planowany |
| SOAP/XML | `SOAPAdapter` | 🔜 Planowany |
| WebSocket | `WebSocketAdapter` | 🔜 Planowany |
| Bazy danych | `DatabaseAdapter` | 🔜 Planowany |

## 🎯 **Funkcjonalności NLP3**

### ✅ **Działające:**
- 🔍 **Wyszukiwanie plików** po rozszerzeniu, nazwie, rozmiarze, dacie modyfikacji
- 🌐 **Nawigacja HTML DOM** po tagach, klasach, ID, atrybutach
- 🚀 **Analiza REST API** z metadanymi responses
- 🌳 **Eksploracja drzewiasta** z kontrolą głębokości
- 📊 **Różne formaty wyjściowe** (tabela, drzewo, JSON, HTML)
- 🇵🇱 **Polski NLP** - obsługa zapytań w języku polskim
- 🇺🇸 **Angielski NLP** - obsługa zapytań w języku angielskim
- 🔄 **Rekurencyjne przeszukiwanie** struktur
- 📈 **Rich output** z kolorowymi tabelami
- 🔍 **Inspekcja struktury** z metadanymi

### 🔧 **Wbudowane predykaty:**
- `extension` - filtrowanie po rozszerzeniu pliku
- `name` - filtrowanie po nazwie (contains, equals)
- `size` - filtrowanie po rozmiarze (>, <, =)
- `modified` - filtrowanie po dacie modyfikacji
- `tag` - filtrowanie HTML po tagu
- `class` - filtrowanie HTML po klasie CSS
- `id` - filtrowanie HTML po ID
- `attribute` - filtrowanie HTML po atrybutach
- `type` - filtrowanie po typie węzła
- `contains` - wyszukiwanie w zawartości
- `status` - filtrowanie statusu HTTP

## 🏗️ Architektura

```
┌─────────────────────────────────────────────────────────┐
│                    NLP3 Core                          │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐  │
│   │ TreeNavigator│   │ NLPEngine   │   │ TreeRenderer │  │
│   │              │──▶│             │──▶│               │  │
│   └─────────────┘   └─────────────┘   └─────────────┘  │
│                                                         │
│   ┌─────────────────────────────────────────────────┐    │
│   │              Adapters Layer                    │    │
│   │ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐│    │
│   │ │Filesystem│ │  HTML   │ │  JSON   │ │   REST  ││    │
│   │ │ Adapter │ │ Adapter │ │ Adapter │ │ Adapter ││    │
│   │ └─────────┘ └─────────┘ └─────────┘ └─────────┘│    │
│   └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

## 🔧 Integracja z API Tester

NLP3 integruje się z Data API Tester jako uniwersalny front-end do eksploracji danych:

```bash
# Analiza wyników testów API
PYTHONPATH=src python3 -m nlp3 query "znajdź status 404" ./test-results/api-response.json

# Eksploracja dokumentacji API
PYTHONPATH=src python3 -m nlp3 explore ./docs/openapi.html --depth 3

# Generowanie raportów HTML
PYTHONPATH=src python3 -m nlp3 query "znajdź endpointy z autoryzacją" ./specs/openapi.json --format html
```

## 📈 Przykłady użycia

### 🔍 Analiza logów
```bash
# Znajdź błędy w logach
PYTHONPATH=src python3 -m nlp3 query "znajdź ERROR" ./logs/application.log

# Filtrowanie po czasie
PYTHONPATH=src python3 -m nlp3 query "logi z ostatniej godziny" ./logs/
```

### 🌐 Analiza stron WWW
```bash
# Znajdź wszystkie linki
PYTHONPATH=src python3 -m nlp3 query "znajdź tag a" ./docs/index.html

# Analiza struktury nawigacji
PYTHONPATH=src python3 -m nlp3 inspect ./docs/index.html --depth 2
```

### 🚀 Testowanie API
```bash
# Sprawdź odpowiedzi API
PYTHONPATH=src python3 -m nlp3 query "znajdź status 200" https://api.example.com/users

# Analiza danych z API
PYTHONPATH=src python3 -m nlp3 explore https://api.example.com/users --depth 2
```

## 🤝 Wkład w projekt

1. **Forkuj repozytorium**
2. **Stwórz branch feature** (`git checkout -b feature/amazing-feature`)
3. **Commituj zmiany** (`git commit -m 'Add amazing feature'`)
4. **Pushuj do brancha** (`git push origin feature/amazing-feature`)
5. **Otwórz Pull Request**

## 📄 Licencja

Ten projekt jest licencjonowany pod MIT License - zobacz plik [LICENSE](LICENSE) dla szczegółów.

## 🙏 Podziękowania

- **Rich** - piękne outputy w terminalu
- **BeautifulSoup4** - parsowanie HTML
- **Typer** - CLI framework
- **aiohttp** - asynchroniczne HTTP requesty

---

**NLP3 - Universal Context Navigator** 🚀

*Navigate anything with natural language.*

```
┌─────────────────────────────────────────────────────────┐
│                    NLP2Tree Core                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐  │
│   │ NLP Engine  │   │ Tree        │   │ Tree        │  │
│   │ (Intent     │──▶│ Navigator   │──▶│ Renderer    │  │
│   │ Recognition)│   │             │   │ (Rich)      │  │
│   └─────────────┘   └─────────────┘   └─────────────┘  │
│                            │                            │
└────────────────────────────┼────────────────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│ Filesystem      │ │ JSON/YAML       │ │ HTML            │
│ Adapter         │ │ Adapter         │ │ Adapter         │
│ (Pathlib)       │ │ (json/yaml)     │ │ (BeautifulSoup) │
└─────────────────┘ └─────────────────┘ └─────────────────┘
```

## 📦 Struktura projektu

```
nlp2tree/
├── src/
│   └── nlp2tree/
│       ├── __init__.py
│       ├── core.py              # TreeNavigator, TreeNode
│       ├── nlp.py               # NLP Engine
│       ├── cli.py               # CLI Interface
│       └── adapters/
│           ├── __init__.py
│           ├── filesystem.py     # FilesystemAdapter
│           ├── json_adapter.py   # JsonAdapter
│           └── html_adapter.py   # HtmlAdapter
├── tests/
│   └── test_nlp2tree.py
├── examples/
│   ├── sample.html
│   └── basic_usage.py
├── docs/
│   └── index.html
├── results/
│   └── report.html
├── requirements.txt
├── pyproject.toml
└── README.md
```

## 🧪 Testy

```bash
# Uruchom wszystkie testy
pytest

# Testy z pokryciem
pytest --cov=src/nlp2tree

# Testy konkretnego adaptera
pytest tests/test_nlp2tree.py::test_filesystem_adapter
pytest tests/test_nlp2tree.py::test_json_adapter
pytest tests/test_nlp2tree.py::test_html_adapter
```

## 📄 Licencja

MIT License

---

**WronAI** | [GitHub](https://github.com/wronai) | [Prototypowanie.pl](https://www.prototypowanie.pl)
