# NLP2Tree: Uniwersalny Nawigator Drzew Kontekstu

**Status:** 🔬 Koncepcja / Planowanie  
**Organizacja:** WronAI  
**Powiązane projekty:** [NLP2CMD](https://github.com/wronai/nlp2cmd)  
**Data:** Styczeń 2026

---

## Wizja projektu

**NLP2Tree** to biblioteka do nawigacji po dowolnych strukturach drzewiastych przy użyciu języka naturalnego. Niezależnie od tego, czy pracujesz z systemem plików, dokumentem JSON, API REST, stroną HTML czy bazą danych - interfejs pozostaje ten sam: mówisz co chcesz znaleźć, a NLP2Tree znajduje to za Ciebie.

```python
from nlp2tree import TreeNavigator

# Ten sam interfejs dla różnych źródeł
nav = TreeNavigator()

# System plików
nav.query("znajdź wszystkie pliki Python większe niż 1MB", source="/home/user/projects")

# JSON/API Response
nav.query("pokaż użytkowników z Warszawy", source=api_response)

# HTML DOM
nav.query("znajdź wszystkie formularze z polem email", source="https://example.com")

# GraphQL Schema
nav.query("które typy mają pole 'createdAt'?", source=graphql_schema)
```

## Motywacja

Pracując z `nlp2cmd`, zauważyliśmy powtarzający się wzorzec: użytkownicy często chcą "wędrować" po różnych strukturach danych używając naturalnego języka. Czy to przeglądanie katalogów, eksploracja odpowiedzi API, czy analiza DOM strony - problem jest ten sam:

> **"Mam drzewo. Chcę znaleźć coś konkretnego. Nie chcę pamiętać składni."**

## Architektura

```
┌─────────────────────────────────────────────────────────────────┐
│                        NLP2Tree Core                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐        │
│   │  NLP Layer  │───▶│ Tree Walker │───▶│  Renderer   │        │
│   │  (Polish+EN)│    │  (Unified)  │    │  (Output)   │        │
│   └─────────────┘    └─────────────┘    └─────────────┘        │
│          │                  │                  │                │
│          ▼                  ▼                  ▼                │
│   ┌─────────────────────────────────────────────────────┐      │
│   │              Unified Tree Interface                  │      │
│   │  - navigate(path)     - filter(predicate)           │      │
│   │  - search(pattern)    - transform(mapper)           │      │
│   │  - children()         - parent()                    │      │
│   └─────────────────────────────────────────────────────┘      │
│                              │                                  │
└──────────────────────────────┼──────────────────────────────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│   Adapters    │    │   Adapters    │    │   Adapters    │
├───────────────┤    ├───────────────┤    ├───────────────┤
│ • Filesystem  │    │ • JSON/YAML   │    │ • HTML DOM    │
│ • S3/GCS      │    │ • XML         │    │ • GraphQL     │
│ • FTP/SFTP    │    │ • TOML        │    │ • REST API    │
│ • Git Tree    │    │ • Protobuf    │    │ • OpenAPI     │
└───────────────┘    └───────────────┘    └───────────────┘
```

## Kluczowe komponenty

### 1. Unified Tree Interface (UTI)

Każde źródło danych jest mapowane na wspólny interfejs drzewa:

```python
class TreeNode(Protocol):
    """Uniwersalny węzeł drzewa"""
    
    @property
    def name(self) -> str: ...
    
    @property
    def path(self) -> str: ...
    
    @property
    def node_type(self) -> NodeType: ...  # BRANCH | LEAF
    
    @property
    def metadata(self) -> dict: ...  # size, modified, type, etc.
    
    def children(self) -> Iterator['TreeNode']: ...
    
    def parent(self) -> Optional['TreeNode']: ...
    
    def value(self) -> Any: ...  # Dla liści - wartość
```

### 2. Adaptery źródeł

Każdy adapter tłumaczy swoje źródło na `TreeNode`:

| Adapter | Źródło | Węzły | Liście |
|---------|--------|-------|--------|
| `FilesystemAdapter` | Katalog | Foldery | Pliki |
| `JsonAdapter` | JSON/dict | Obiekty, tablice | Wartości skalarne |
| `HtmlAdapter` | HTML/URL | Elementy z dziećmi | Teksty, atrybuty |
| `ApiAdapter` | REST/GraphQL | Endpointy, typy | Pola, wartości |
| `GitAdapter` | Repozytorium | Commity, branche | Pliki |
| `DatabaseAdapter` | Schema | Tabele | Kolumny |

### 3. NLP Query Engine

Silnik NLP rozpoznaje intencje nawigacyjne:

```python
# Intencje nawigacyjne
NAVIGATE_INTENTS = {
    "find": ["znajdź", "wyszukaj", "pokaż", "where is"],
    "list": ["wylistuj", "pokaż wszystkie", "list", "show"],
    "filter": ["filtruj", "tylko", "where", "with"],
    "count": ["ile", "policz", "count", "how many"],
    "path": ["ścieżka do", "path to", "jak dojść"],
    "tree": ["drzewo", "struktura", "tree", "structure"],
}

# Predykaty
PREDICATES = {
    "size": ["większe niż", "mniejsze niż", "larger than"],
    "name": ["nazwane", "o nazwie", "named", "called"],
    "type": ["typu", "kind of", "type"],
    "contains": ["zawierające", "z", "containing", "with"],
    "modified": ["zmodyfikowane", "changed", "modified"],
}
```

## Przykłady użycia

### Nawigacja po systemie plików

```python
from nlp2tree import TreeNavigator
from nlp2tree.adapters import FilesystemAdapter

nav = TreeNavigator(adapter=FilesystemAdapter())

# Znajdź pliki
results = nav.query(
    "znajdź wszystkie pliki .py zmodyfikowane w ostatnim tygodniu",
    root="/home/user/projects"
)

for node in results:
    print(f"{node.path} ({node.metadata['size']} bytes)")
```

### Eksploracja odpowiedzi API

```python
from nlp2tree.adapters import JsonAdapter

api_response = {
    "users": [
        {"id": 1, "name": "Jan", "city": "Warszawa", "orders": [...]},
        {"id": 2, "name": "Anna", "city": "Kraków", "orders": [...]},
    ],
    "metadata": {"total": 2, "page": 1}
}

nav = TreeNavigator(adapter=JsonAdapter())

# Zapytanie w języku naturalnym
users = nav.query("pokaż użytkowników z Warszawy", source=api_response)
# → [{"id": 1, "name": "Jan", "city": "Warszawa", ...}]

orders = nav.query("ile zamówień ma każdy użytkownik?", source=api_response)
# → {"Jan": 5, "Anna": 3}
```

### Analiza HTML DOM

```python
from nlp2tree.adapters import HtmlAdapter

nav = TreeNavigator(adapter=HtmlAdapter())

# Analiza strony
forms = nav.query(
    "znajdź wszystkie formularze z polem typu email",
    source="https://example.com/contact"
)

# Ekstrakcja danych
nav.query("wyciągnij wszystkie linki z sekcji footer", source=html_content)
```

### Eksploracja schematu API

```python
from nlp2tree.adapters import OpenApiAdapter

nav = TreeNavigator(adapter=OpenApiAdapter())

# Analiza OpenAPI spec
nav.query(
    "które endpointy wymagają autoryzacji?",
    source="https://api.example.com/openapi.json"
)

nav.query(
    "pokaż strukturę odpowiedzi dla POST /users",
    source=openapi_spec
)
```

## Integracja z NLP2CMD

NLP2Tree będzie naturalnym rozszerzeniem NLP2CMD:

```python
from nlp2cmd import NLP2CMD
from nlp2tree import TreeNavigator

# NLP2CMD dla akcji, NLP2Tree dla nawigacji
nlp = NLP2CMD()
tree = TreeNavigator()

# Połączone workflow
files = tree.query("znajdź pliki .log większe niż 100MB", root="/var/log")
for file in files:
    nlp.execute(f"skompresuj {file.path}")
```

## Planowane funkcjonalności

### Faza 1: Core (Q1 2026)
- [ ] Unified Tree Interface
- [ ] Filesystem Adapter
- [ ] JSON/YAML Adapter
- [ ] Basic NLP (Polish + English)
- [ ] CLI interface

### Faza 2: Web (Q2 2026)
- [ ] HTML DOM Adapter
- [ ] REST API Adapter (z cache)
- [ ] OpenAPI/Swagger Adapter
- [ ] GraphQL Adapter

### Faza 3: Advanced (Q3 2026)
- [ ] Git Tree Adapter
- [ ] Database Schema Adapter
- [ ] Cloud Storage (S3, GCS)
- [ ] Tree diff/comparison
- [ ] Visual tree rendering

### Faza 4: Intelligence (Q4 2026)
- [ ] LLM-powered complex queries
- [ ] Automatic schema discovery
- [ ] Cross-source joins
- [ ] Caching & optimization

## Technologie

- **Python 3.10+** - Core language
- **spaCy** - NLP processing (pl_core_news_md, en_core_web_md)
- **Pydantic** - Data validation
- **httpx** - Async HTTP client
- **lxml/BeautifulSoup** - HTML parsing
- **Rich** - Terminal UI
- **Playwright** - Browser automation (dla dynamicznego HTML)

## Podsumowanie

NLP2Tree to następny krok w kierunku "mów do komputera, a on zrozumie". Zamiast pamiętać `jq`, `find`, `grep`, XPath, CSS selectors, GraphQL queries - używasz jednego, naturalnego interfejsu.

**Jeden język. Wszystkie drzewa.**

---

*Projekt w fazie koncepcyjnej. Zainteresowany współpracą? Skontaktuj się przez [GitHub](https://github.com/wronai).*
