# NLP3 - Universal Context Navigator

**Navigate any data structure using natural language. Files, APIs, HTML, JSON, YAML and more.**

NLP3 to uniwersalny nawigator po strukturach danych, który pozwala eksplorować system plików, JSON, YAML, HTML, API i inne źródła danych za pomocą zapytań w języku naturalnym (polskim i angielskim).

## 🚀 Quick Start

```bash
# Instalacja w trybie development
pip install -e .

# Lub z dependencies deweloperskimi
pip install -e ".[dev]"

# Eksploracja systemu plików
nlp3 explore ./src --depth 2

# Wyszukiwanie plików
nlp3 query "znajdź pliki .py" ./src

# Analiza HTML
nlp3 query "znajdź tag h1" ./docs/index.html

# Eksploracja API
nlp3 explore https://api.example.com/users --depth 2

# Analiza zapytania NLP
nlp3 parse "pokaż pliki zmodyfikowane w ostatnim tygodniu"
```

## 🌳 Obsługiwane struktury danych

### 📁 System plików
```bash
# Eksploracja katalogów
nlp3 explore ./project --depth 2 --format table

# Wyszukiwanie plików
nlp3 query "znajdź wszystkie pliki .py" ./src

# Filtrowanie po rozmiarze
nlp3 query "pliki większe niż 10KB" ./docs

# Po dacie modyfikacji
nlp3 query "pliki zmodyfikowane w ostatnim tygodniu" ./src
```

### 📄 Struktury JSON/YAML
```bash
# JSON jako string
nlp3 query "pokaż użytkowników z Warszawy" '{"users": [{"name": "Jan", "city": "Warszawa"}]}'

# Plik JSON
nlp3 query "konfiguracja bazy danych" ./config/database.json

# Plik YAML
nlp3 query "ustawienia serwera" ./docker-compose.yml

# Eksploracja złożonych struktur
nlp3 explore ./api-response.json --depth 4 --format table
```

### 🌐 HTML - DOM Navigation
```bash
# Eksploracja stron WWW
nlp3 explore ./docs/index.html --depth 3

# Wyszukiwanie elementów HTML
nlp3 query "znajdź tag h1" ./docs/index.html

# Filtrowanie po klasach CSS
nlp3 query "znajdź class navigation" ./docs/index.html

# Wyszukiwanie po ID
nlp3 query "znajdź id main-content" ./docs/index.html

# Analiza dokumentacji API
nlp3 explore ./docs/api.html --format table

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
nlp3 query "znajdź status" https://httpbin.org/status/200

# Analiza danych z API
nlp3 query "znajdź data" https://httpbin.org/json

# Inspekcja struktury API
nlp3 inspect https://httpbin.org/json --depth 3
```

## 🧠 NLP Engine

### Rozpoznawane intencje
- **find** - znajdź elementy
- **list** - wylistuj zawartość  
- **count** - policz elementy

### Przykłady zapytań
```bash
# Polskie
nlp3 parse "znajdź wszystkie pliki .py"
nlp3 parse "ile jest plików w katalogu"
nlp3 parse "pokaż wszystkie moduły"

# Angielskie
nlp3 parse "find all python files"
nlp3 parse "count files in directory"
nlp3 parse "list all modules"
```

### Predykaty (działające)
```bash
# Rozmiar
nlp3 query "pliki większe niż 10MB" ./data

# Nazwa
nlp3 query "pliki nazwane 'config'" ./etc

# Rozszerzenie
nlp3 query "znajdź pliki .py" ./src

# Data modyfikacji
nlp3 query "pliki zmodyfikowane w ostatnim tygodniu" ./src

# HTML tag
nlp3 query "znajdź tag h1" ./index.html

# HTML class
nlp3 query "znajdź class navigation" ./index.html

# HTML ID
nlp3 query "znajdź id main-content" ./index.html

# API status
nlp3 query "znajdź status 200" https://api.example.com
```

## 📋 Komendy CLI

### Podstawowe komendy
```bash
# Główne komendy
nlp3 query <zapytanie> <źródło> [opcje]
nlp3 explore <źródło> [opcje]  
nlp3 parse <zapytanie>
nlp3 inspect <źródło> [opcje]

# Opcje query
--format, -f    # table, tree, json, html, xml, csv, yaml (domyślnie: table)
--preload       # Preload wszystkie dzieci (dla dużych struktur)

# Opcje explore
--depth, -d     # Maksymalna głębokość (domyślnie: 3)
--format, -f    # tree, table (domyślnie: tree)

# Opcje inspect
--depth, -d     # Maksymalna głębokość inspekcji (domyślnie: 3)

# Pomoc
nlp3 --help
nlp3 query --help
nlp3 explore --help
nlp3 parse --help
nlp3 inspect --help
```

### Przykłady zaawansowane
```bash
# Łączenie zapytań
nlp3 query "pliki konfiguracyjne YAML lub JSON" ./config

# Złożone predykaty  
nlp3 query "pliki Python większe niż 5KB zmodyfikowane wczoraj" ./src

# Eksploracja z głębokością
nlp3 explore ./ --depth 4 --format table | head -20

# Analiza zapytania
nlp3 parse "znajdź wszystkie pliki .js w folderze components zawierające 'React'"

# Inspekcja API
nlp3 inspect https://httpbin.org/json --depth 3

# Generowanie raportów HTML
nlp3 query "znajdź tag h1" ./docs/index.html --format html

# Eksport do XML
nlp3 query "znajdź pliki .py" ./src --format xml

# Eksport do CSV
nlp3 explore ./src --format csv > files.csv

# Eksport do YAML
nlp3 inspect ./config --format yaml
```

### 🎯 **Wynik działania**

Przykładowy wynik dla `nlp3 query "znajdź pliki .py" ./src`:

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
| **JSON** | `JsonAdapter` | ✅ **Działający** |
| **YAML** | `YamlAdapter` | ✅ **Działający** |
| **XML** | `XMLAdapter` | ✅ **Działający** |
| **CSV** | `CSVAdapter` | ✅ **Działający** |
| GraphQL | `GraphQLAdapter` | 🔜 Planowany |
| SOAP/XML | `SOAPAdapter` | 🔜 Planowany |
| WebSocket | `WebSocketAdapter` | 🔜 Planowany |
| Bazy danych | `DatabaseAdapter` | 🔜 Planowany |

## 🎯 **Funkcjonalności NLP3**

### ✅ **Działające:**
- 🔍 **Wyszukiwanie plików** po rozszerzeniu, nazwie, rozmiarze, dacie modyfikacji
- 🌐 **Nawigacja HTML DOM** po tagach, klasach, ID, atrybutach
- 🚀 **Analiza REST API** z metadanymi responses
- 📊 **Praca z JSON/YAML/XML/CSV** - parsowanie i eksploracja
- 🌳 **Eksploracja drzewiasta** z kontrolą głębokości
- 📄 **Wiele formatów wyjściowych** (tabela, drzewo, JSON, HTML, XML, CSV, YAML)
- 🇵🇱 **Polski NLP** - obsługa zapytań w języku polskim
- 🇺🇸 **Angielski NLP** - obsługa zapytań w języku angielskim
- 🔄 **Rekurencyjne przeszukiwanie** struktur
- 📈 **Rich output** z kolorowymi tabelami
- 🔍 **Inspekcja struktury** z metadanymi
- 📋 **Eksport danych** do różnych formatów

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
- `mime_type` - filtrowanie po typie MIME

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
│   │ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐│    │
│   │ │   XML   │ │   YAML  │ │   CSV   │ │ Output  ││    │
│   │ │ Adapter │ │ Adapter │ │ Adapter │ │Renderers││    │
│   │ └─────────┘ └─────────┘ └─────────┘ └─────────┘│    │
│   └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

## 🔧 Integracja z API Tester

NLP3 integruje się z Data API Tester jako uniwersalny front-end do eksploracji danych:

```bash
# Analiza wyników testów API
nlp3 query "znajdź status 404" ./test-results/api-response.json

# Eksploracja dokumentacji API
nlp3 explore ./docs/openapi.html --depth 3

# Generowanie raportów HTML
nlp3 query "znajdź endpointy z autoryzacją" ./specs/openapi.json --format html
```

## 📈 Przykłady użycia

### 🔍 Analiza logów
```bash
# Znajdź błędy w logach
nlp3 query "znajdź ERROR" ./logs/application.log

# Filtrowanie po czasie
nlp3 query "logi z ostatniej godziny" ./logs/

# Eksport błędów do CSV
nlp3 query "znajdź ERROR" ./logs/ --format csv > errors.csv
```

### 🌐 Analiza stron WWW
```bash
# Znajdź wszystkie linki
nlp3 query "znajdź tag a" ./docs/index.html

# Analiza struktury nawigacji
nlp3 inspect ./docs/index.html --depth 2

# Eksport struktury HTML do XML
nlp3 explore ./docs/index.html --format xml > structure.xml
```

### 🚀 Testowanie API
```bash
# Sprawdź odpowiedzi API
nlp3 query "znajdź status 200" https://api.example.com/users

# Analiza danych z API
nlp3 explore https://api.example.com/users --depth 2

# Eksport odpowiedzi API do YAML
nlp3 inspect https://api.example.com/users --format yaml
```

### 📊 Praca z danymi
```bash
# Analiza plików JSON
nlp3 query "znajdź użytkowników" ./data/users.json

# Konwersja JSON do YAML
nlp3 explore ./data/config.json --format yaml > config.yaml

# Analiza plików CSV
nlp3 query "znajdź rekordy z ceną > 100" ./data/products.csv
```

## 🐍 Python API

### Podstawowe użycie
```python
import asyncio
from nlp3 import TreeNavigator, TreeNode
from nlp3.adapters import FilesystemAdapter, JsonAdapter, HtmlAdapter

async def explore_data():
    navigator = TreeNavigator()
    navigator.register_adapter(FilesystemAdapter())
    navigator.register_adapter(JsonAdapter())
    navigator.register_adapter(HtmlAdapter())
    
    # Eksploracja plików
    tree = await navigator.build_tree('./src')
    
    # Wyszukiwanie
    results = await navigator.query("znajdź pliki Python", './src')
    
    # Iteracja po wynikach
    for node in results:
        print(f"{node.name}: {node.node_type}")

asyncio.run(explore_data())
```

### HTML Analysis
```python
from nlp3.adapters.html_adapter import HtmlAdapter
import asyncio

async def analyze_documentation():
    adapter = HtmlAdapter()
    tree = await adapter.build_tree('docs/index.html')
    
    # Znajdź sekcje
    def find_sections(node):
        sections = []
        for child in node.children():
            if hasattr(child, '_tag') and child._tag.name == 'h2':
                title = child._tag.get_text(strip=True)
                sections.append(title)
        return sections
    
    sections = find_sections(tree)
    print(f"Znalezione sekcje: {sections}")

asyncio.run(analyze_documentation())
```

### REST API Analysis
```python
from nlp3.adapters.rest_adapter import RESTAdapter
import asyncio

async def analyze_api():
    adapter = RESTAdapter()
    tree = await adapter.build_tree('https://api.example.com/users')
    
    # Analiza odpowiedzi
    for child in tree.children():
        print(f"Field: {child.name}, Type: {child.node_type}")

asyncio.run(analyze_api())
```

### Custom Output Formats
```python
from nlp3.output import XMLRenderer, CSVRenderer, YAMLRenderer
from nlp3.adapters import FilesystemAdapter
import asyncio

async def export_data():
    adapter = FilesystemAdapter()
    tree = await adapter.build_tree('./src')
    
    # Export to XML
    xml_output = XMLRenderer.render_tree([tree], "Project Structure")
    with open('structure.xml', 'w') as f:
        f.write(xml_output)
    
    # Export to CSV
    csv_output = CSVRenderer.render_tree([tree], "Files List")
    with open('files.csv', 'w') as f:
        f.write(csv_output)
    
    # Export to YAML
    yaml_output = YAMLRenderer.render_tree([tree], "Project Data")
    with open('structure.yaml', 'w') as f:
        f.write(yaml_output)

asyncio.run(export_data())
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
- **PyYAML** - parsowanie YAML
- **lxml** - parsowanie XML

---

**NLP3 - Universal Context Navigator** 🚀

*Navigate anything with natural language.*

## 🙏 Podziękowania

- **Rich** - piękne outputy w terminalu
- **BeautifulSoup4** - parsowanie HTML
- **Typer** - CLI framework
- **aiohttp** - asynchroniczne HTTP requesty

---

**NLP3 - Universal Context Navigator** 🚀

*Navigate anything with natural language.*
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

Apache 2.0 License

---

**WronAI** | [GitHub](https://github.com/wronai) | [Prototypowanie.pl](https://www.prototypowanie.pl)
