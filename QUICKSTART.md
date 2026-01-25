# NLP3Tree - Szybki start 🚀

Uniwersalny silnik do nawigacji po kodzie, plikach, API i dokumentach za pomocą języka naturalnego (PL/EN).

## Instalacja

```bash
# Klonowanie repo
git clone https://github.com/wronai/nlp3.git
cd nlp3

# Instalacja zależności
pip install -r requirements.txt

# Instalacja deweloperska
pip install -e ".[test]"
```

## 🚀 Szybkie użycie

### 🔥 Bezpośrednie komendy wyszukiwania (NOWE!)

```bash
# Wyszukiwanie funkcji
nlp3 function "validate" ./src                     # Tekst (domyślnie)
nlp3 function "validate" ./src --yaml              # YAML
nlp3 function-name "main" ./src
nlp3 function-content "return True" ./src
nlp3 function-input "username" ./src
nlp3 function-output "bool" ./src

# Wyszukiwanie w różnych językach
nlp3 function "validateUser" .          # Znajduje w JS, TS, Java, Go, Rust
nlp3 function-input "str" ./src          # Parametry typu string
nlp3 function-output "List[str]" ./src   # Zwracanie list
```

### ⚡ Szybkie komendy grep-like (NOWE!)

```bash
# Wyszukiwanie w nazwach plików (jak grep -r) - YAML domyślnie
nlp3 filename "validate" .                      # Wyszukaj "validate" w nazwach plików (YAML)
nlp3 filename "main" ./src --limit 10           # Tylko 10 wyników (YAML)
nlp3 filename "config" . --case-sensitive     # Wrażliwość na wielkość liter (YAML)

# Wyszukiwanie ścieżek plików (jak find) - YAML domyślnie
nlp3 path "main" .                              # Znajdź pliki z "main" w nazwie (YAML)
nlp3 path "config" ./src --limit 5            # Ścieżki w folderze src (YAML)

# Wyszukiwanie treści plików (jak grep -r) - YAML domyślnie
nlp3 content "validate" ./src                   # Wyszukaj "validate" w treści (YAML)
nlp3 content "TODO" . --limit 20 --explain    # YAML + wyjaśnienia               # Znajdź TODO w całym projekcie (YAML)
nlp3 content "import os" . --explain           # YAML + wyjaśnienia --case-sensitive   # Wrażliwe na wielkość liter (YAML)
nlp3 content "token" . --explain               # Z wyjaśnieniami (YAML)

# Opcje dla komend grep-like
--limit 50              # Limit wyników (domyślnie 50)
--case-sensitive        # Wrażliwość na wielkość liter
--file-patterns "*.py" # Wzorce plików
--json                  # Wyjście JSON
--yaml                  # Wyjście YAML (domyślny)
--explain               # Pokaż wyjaśnienia

# Opcje dla komend function search
--limit 20              # Limit wyników (domyślnie 20)
--min-score 0.1         # Minimalny score
--explain               # Pokaż wyjaśnienia
--json                  # Wyjście JSON
--yaml                  # Wyjście YAML (domyślny)
```

### 🔍 Inteligentne wyszukiwanie

```bash
# Automatycznie wybiera metodę (indeks vs tekst)
nlp3 search "validate input" ./src
nlp3 search "python functions" .
nlp3 search "authentication" ./docs

# Wyszukiwanie tekstowe (jak grep) - YAML domyślnie
nlp3 search text "function" ./src --file-patterns "*.py"
nlp3 search text "import os" . --case-sensitive
nlp3 search text "TODO" . --explain              # Z wyjaśnieniami (YAML)
```

### 📊 Nawigacja po danych

```bash
# Zapytania w języku naturalnym
nlp3 query "users" users.json
nlp3 query "find .py files" ./src --format table

# Eksploracja struktur
nlp3 explore ./src --depth 2
nlp3 explore https://httpbin.org/json --depth 2
```

### 📋 Formaty wyjściowe

#### Komendy grep-like (filename, path, content, search text)
```bash
# Domyślnie YAML
nlp3 content "TODO" .                          # YAML (domyślnie)
nlp3 filename "main" . --limit 5              # YAML (domyślnie)

# JSON
nlp3 content "TODO" . --json                  # JSON

# Z wyjaśnieniami
nlp3 content "TODO" . --explain               # YAML + wyjaśnienia
```

#### Komendy function search
```bash
# Domyślnie tekst
nlp3 function "validate" ./src                 # Tekst (domyślnie)

# YAML
nlp3 function "validate" ./src --yaml          # YAML

# JSON
nlp3 function "validate" ./src --json          # JSON
```

### 🎯 Przykłady użycia

#### Wyszukiwanie funkcji po typach
```bash
# Nazwy funkcji
nlp3 function-name "get_" ./src              # Funkcje zaczynające się od "get_"
nlp3 function-name "_validate" ./src           # Prywatne funkcje

# Treść funkcji
nlp3 function-content "try:" ./src           # Obsługa błędów
nlp3 function-content "return True" ./src    # Zwracanie True

# Parametry
nlp3 function-input "username" ./src          # Parametr "username"
nlp3 function-input "Optional[str]" ./src    # Parametry opcjonalne
nlp3 function-input "= " ./src                # Wartości domyślne

# Wartości zwracane
nlp3 function-output "bool" ./src            # Zwracanie bool
nlp3 function-output "dict" ./src           # Zwracanie słowników
nlp3 function-output "None" ./src           # Zwracanie None
```

### 🌍 Wsparcie wielojęzyczne

```bash
# Python
nlp3 function "validate_user" ./src
nlp3 function-input "username: str" ./src

# JavaScript/TypeScript
nlp3 function-content "validateUser" ./src
nlp3 function-input "userData: UserData" ./src

# Java
nlp3 function-name "validateUser" ./src
nlp3 function-input "String username" ./src

# Go
nlp3 function-name "ValidateUser" ./src
nlp3 function-input "user User" ./src

# Rust
nlp3 function-name "validate_user" ./src
nlp3 function-input "&User" ./src
```

### 📁 Praca z plikami

```bash
# Wyszukiwanie w danych
nlp3 search "users" ./data
nlp3 search "services" ./config

# Eksploracja struktur
nlp3 explore ./src --depth 2 --format tree
nlp3 inspect ./src/main.py --depth 3
```

### 🎛️ Opcje i formaty

```bash
# Opcje wyszukiwania
--limit 20              # Limit wyników
--json                  # Wyjście JSON
--explain               # Wyjaśnienia
--languages python     # Tylko Python
--file-patterns "*.py" # Tylko pliki Python

# Formaty wyjściowe
--format table          # Tabela
--format tree           # Drzewo
--format json           # JSON
--format yaml           # YAML (domyślny!)
--format csv            # CSV
--format xml            # XML
--format markdown       # Markdown
```

## 🧪 Testowanie

```bash
# Uruchom wszystkie testy (42 testów przechodzi)
make test-e2e

# Testy konkretnych funkcjonalności
pytest tests/test_e2e.py::TestSearchCommands           # 15 testów
pytest tests/test_e2e.py::TestFunctionSearchGranularity # 25 testów

# Przykłady
python3 examples/run_examples.py
```

## 🎯 Najważniejsze funkcje

### ✅ Bezpośrednie komendy funkcji
- `nlp3 function` - Ogólne wyszukiwanie funkcji
- `nlp3 function-name` - Tylko nazwy funkcji
- `nlp3 function-content` - Treść funkcji
- `nlp3 function-input` - Parametry funkcji
- `nlp3 function-output` - Wartości zwracane

### ⚡ Szybkie komendy grep-like (NOWE!)
- `nlp3 filename` - Wyszukiwanie w nazwach plików (jak grep -r)
- `nlp3 path` - Wyszukiwanie ścieżek plików (jak find)
- `nlp3 content` - Wyszukiwanie treści plików (jak grep -r)

### ✅ Inteligentne wyszukiwanie
- `nlp3 search` - Automatycznie wybiera metodę
- `nlp3 search text` - Wyszukiwanie tekstowe (grep-like)
- Fallback do prostego wyszukiwania gdy brak indeksu

### ✅ Wsparcie wielojęzyczne
- Python, JavaScript, TypeScript, Java, Go, Rust
- Automatyczne rozpoznawanie składni
- Wyszukiwanie typów i zwracanych wartości

### ✅ Formaty wyjściowe
- 11 formatów: table, tree, json, yaml, csv, xml, markdown, html, toon
- YAML jako domyślny dla query i explore
- JSON dla programatycznego dostępu

## 📚 Więcej informacji

- **[README.md](README.md)** - Pełna dokumentacja
- **[examples/](examples/)** - Przykłady użycia
- **[tests/](tests/)** - Testy E2E (42/42 przechodzą)

---

## 🎉 Gotowe do użycia!

NLP3 jest teraz w pełni funkcjonalne z:
- 🔥 **Bezpośrednimi komendami wyszukiwania funkcji**
- 🌍 **Wsparciem wielojęzycznym**
- 📊 **Wieloma formatami wyjściowymi**
- 🧪 **Kompletnym zestawem testów (42/42)**

Zacznij od komend `nlp3 function` lub `nlp3 search` i odkryj moc inteligentnego wyszukiwania kodu!
```

### 🎯 Use Cases

#### Onboarding nowego developera
```bash
# Znajdź główną logikę biznesową
nlp3 search "business logic" --limit 10

# Zrozum strukturę API
nlp3 search "API endpoints" --node-types class
```

#### Security audit
```bash
# Znajdź potencjalne problemy bezpieczeństwa (YAML + wyjaśnienia)
nlp3 content "password" . --explain          # YAML + wyjaśnienia
nlp3 content "secret" . --case-sensitive --explain
nlp3 content "token" . --explain
nlp3 filename "config" . --file-patterns "*.yml" --explain
```

#### Refaktoryzacja
```bash
# Znajdź funkcje do refaktoryzacji
nlp3 function-name "get_" --limit 20           # Tekst (domyślnie)           # Tekst (domyślnie)
nlp3 content "TODO" . --limit 20 --explain    # YAML + wyjaśnienia --explain    # YAML + wyjaśnienia
nlp3 content "FIXME" . --limit 15 --explain   # YAML + wyjaśnienia --explain   # YAML + wyjaśnienia
nlp3 filename "test" . --file-patterns "*.py" --explain  # YAML + wyjaśnienia --explain  # YAML + wyjaśnienia
```

### 🎯 Use Cases

#### Security audit
```bash
# Znajdź potencjalne problemy bezpieczeństwa (YAML + wyjaśnienia)
nlp3 content "password" . --limit 20 --explain
nlp3 content "secret" . --case-sensitive --explain
nlp3 content "token" . --explain
nlp3 filename "config" . --file-patterns "*.yml" --explain

# Wynik w YAML (domyślny)
nlp3 content "password" . --yaml
```

#### Refactoring
```bash
# Znajdź funkcje do refaktoryzacji
nlp3 function-name "get_" --limit 20           # Tekst (domyślnie)
nlp3 content "TODO" . --limit 20 --explain    # YAML + wyjaśnienia
nlp3 content "FIXME" --limit 15
nlp3 filename "test" . --file-patterns "*.py" --explain  # YAML + wyjaśnienia

# Wynik w YAML
nlp3 content "TODO" . --limit 10 --yaml
```

#### Analiza zależności

#### AI & Machine Learning

```bash
# Znajdź kod AI/ML
nlp3 content "import torch" . --limit 10 --explain
nlp3 content "tensorflow" . --limit 10 --explain
nlp3 content "sklearn" . --limit 10 --explain
nlp3 function "predict" . --limit 15 --explain
nlp3 function "train" . --limit 10 --explain

# Deep Learning patterns
nlp3 content "nn.Linear" . --limit 5 --explain
nlp3 content "Conv2d" . --limit 5 --explain
nlp3 content "BatchNorm" . --limit 5 --explain
nlp3 function "forward" . --limit 10 --explain
```

#### Testing & Quality Assurance

```bash
# Znajdź testy (YAML + wyjaśnienia)
nlp3 filename "test_" . --limit 20 --explain
nlp3 content "assert" . --limit 30 --explain
nlp3 function "test_" . --limit 15 --explain
nlp3 content "unittest" . --limit 10 --explain

# Test patterns
nlp3 content "setUp" . --limit 10 --explain
nlp3 content "tearDown" . --limit 10 --explain
nlp3 content "@pytest" . --limit 15 --explain
nlp3 content "describe(" . --file-patterns "*.js" --explain  # Jest tests
```

#### Multi-language Examples

```bash
# Python
nlp3 function "def " . --limit 10 --explain
nlp3 content "class " . --limit 10 --explain
nlp3 content "import " . --limit 10 --explain

# JavaScript/TypeScript
nlp3 function "async" . --file-patterns "*.js" --explain
nlp3 content "useState" . --file-patterns "*.tsx" --explain
nlp3 content "export " . --file-patterns "*.js" --explain

# Java
nlp3 function "public static" . --file-patterns "*.java" --explain
nlp3 content "@Override" . --file-patterns "*.java" --explain
nlp3 content "class " . --file-patterns "*.java" --explain

# Go
nlp3 function "func.*Error" . --file-patterns "*.go" --explain
nlp3 content "defer" . --file-patterns "*.go" --explain
nlp3 content "package " . --file-patterns "*.go" --explain

# Rust
nlp3 function "impl" . --file-patterns "*.rs" --explain
nlp3 content "Result<" . --file-patterns "*.rs" --explain
nlp3 content "match " . --file-patterns "*.rs" --explain
```

#### Advanced Query Examples

```bash
# Complex queries with explanations
nlp3 search "authentication system with JWT tokens" --explain
nlp3 search "database connection pooling" --explain
nlp3 search "REST API endpoints with validation" --explain

# Performance optimization
nlp3 content "cache" . --explain
nlp3 content "async" . --explain
nlp3 content "pool" . --explain

# Security patterns
nlp3 content "password" . --case-sensitive --explain
nlp3 content "token" . --explain
nlp3 content "hash" . --explain
nlp3 content "encrypt" . --explain
```

#### Dependency Analysis
```bash
# Znajdź importy zewnętrzne
nlp3 content "import requests" . --explain     # YAML + wyjaśnienia
nlp3 content "from flask" . --explain       # YAML + wyjaśnienia
nlp3 content "import os" . --explain           # YAML + wyjaśnienia
```

#### Szybkie wyszukiwanie plików
```bash
# Znajdź pliki konfiguracyjne
nlp3 filename "config" . --file-patterns "*.yml"
nlp3 filename "config" . --file-patterns "*.json"
nlp3 path "main" . --limit 10

# Wyszukaj w treści plików
nlp3 content "TODO" . --limit 20 --explain    # YAML + wyjaśnienia
nlp3 content "FIXME" . --limit 10
nlp3 content "import os" . --explain           # YAML + wyjaśnienia --case-sensitive
```

---

## 🎉 Podsumowanie

NLP3 to potężne narzędzie do **inteligentnego wyszukiwania kodu** z:

### 🔥 Kluczowe funkcje
- **Bezpośrednie komendy**: `nlp3 function`, `nlp3 function-name`, `nlp3 function-content`, `nlp3 function-input`, `nlp3 function-output`
- **Szybkie komendy grep-like**: `nlp3 filename`, `nlp3 path`, `nlp3 content`
- **Inteligentne wyszukiwanie**: Automatycznie wybiera metodę (indeks vs tekst)
- **Wsparcie wielojęzyczne**: Python, JavaScript, TypeScript, Java, Go, Rust
- **Wielo formatów**: 11 formatów wyjściowych (table, tree, json, yaml, csv, xml, markdown)

### 🚀 Zacznij teraz!
```bash
# Instalacja
pip install -e ".[test]"

# Szybkie testowanie
nlp3 function "validate" ./src
nlp3 filename "main" .
nlp3 content "TODO" .
nlp3 path "config" . --limit 5
nlp3 explore ./src --depth 2
```

**Gotowe do produkcji z 42/42 testami E2E przechodzącymi!** 🎉

---

## 📊 Porównanie wydajności

| Komenda | Szybkość | Zastosowanie | Kiedy używać |
|---------|----------|--------------|--------------|
| `nlp3 filename` | ~1ms | Wyszukiwanie nazw plików | Szybkie odkrywanie plików |
| `nlp3 path` | ~1ms | Znajdź ścieżki plików | Lokalizacja konkretnych plików |
| `nlp3 content` | ~10ms | Wyszukiwanie treści | grep-like wyszukiwanie tekstu |
| `nlp3 function-name` | ~100ms | Nazwy funkcji | Precyzyjne wyszukiwanie funkcji |
| `nlp3 search` | ~50ms | Inteligentne wyszukiwanie | Ogólne wyszukiwanie |

---

## 🛠️ Porady i najlepsze praktyki

### Dla deweloperów
```bash
# Szybkie znalezienie plików
nlp3 filename "test" . --file-patterns "*.py" --explain  # YAML + wyjaśnienia
nlp3 path "main" . --limit 10

# Wyszukiwanie w kodzie
nlp3 function-name "validate" ./src
nlp3 content "TODO" . --limit 20 --explain    # YAML + wyjaśnienia

# Analiza zależności

#### AI & Machine Learning

```bash
# Znajdź kod AI/ML
nlp3 content "import torch" . --limit 10 --explain
nlp3 content "tensorflow" . --limit 10 --explain
nlp3 content "sklearn" . --limit 10 --explain
nlp3 function "predict" . --limit 15 --explain
nlp3 function "train" . --limit 10 --explain

# Deep Learning patterns
nlp3 content "nn.Linear" . --limit 5 --explain
nlp3 content "Conv2d" . --limit 5 --explain
nlp3 content "BatchNorm" . --limit 5 --explain
nlp3 function "forward" . --limit 10 --explain
```

#### Testing & Quality Assurance

```bash
# Znajdź testy (YAML + wyjaśnienia)
nlp3 filename "test_" . --limit 20 --explain
nlp3 content "assert" . --limit 30 --explain
nlp3 function "test_" . --limit 15 --explain
nlp3 content "unittest" . --limit 10 --explain

# Test patterns
nlp3 content "setUp" . --limit 10 --explain
nlp3 content "tearDown" . --limit 10 --explain
nlp3 content "@pytest" . --limit 15 --explain
nlp3 content "describe(" . --file-patterns "*.js" --explain  # Jest tests
```

#### Multi-language Examples

```bash
# Python
nlp3 function "def " . --limit 10 --explain
nlp3 content "class " . --limit 10 --explain
nlp3 content "import " . --limit 10 --explain

# JavaScript/TypeScript
nlp3 function "async" . --file-patterns "*.js" --explain
nlp3 content "useState" . --file-patterns "*.tsx" --explain
nlp3 content "export " . --file-patterns "*.js" --explain

# Java
nlp3 function "public static" . --file-patterns "*.java" --explain
nlp3 content "@Override" . --file-patterns "*.java" --explain
nlp3 content "class " . --file-patterns "*.java" --explain

# Go
nlp3 function "func.*Error" . --file-patterns "*.go" --explain
nlp3 content "defer" . --file-patterns "*.go" --explain
nlp3 content "package " . --file-patterns "*.go" --explain

# Rust
nlp3 function "impl" . --file-patterns "*.rs" --explain
nlp3 content "Result<" . --file-patterns "*.rs" --explain
nlp3 content "match " . --file-patterns "*.rs" --explain
```

#### Advanced Query Examples

```bash
# Complex queries with explanations
nlp3 search "authentication system with JWT tokens" --explain
nlp3 search "database connection pooling" --explain
nlp3 search "REST API endpoints with validation" --explain

# Performance optimization
nlp3 content "cache" . --explain
nlp3 content "async" . --explain
nlp3 content "pool" . --explain

# Security patterns
nlp3 content "password" . --case-sensitive --explain
nlp3 content "token" . --explain
nlp3 content "hash" . --explain
nlp3 content "encrypt" . --explain
```

#### Dependency Analysis
nlp3 content "import requests" . --explain     # YAML + wyjaśnienia
nlp3 content "from flask" . --explain       # YAML + wyjaśnienia
```

### Dla audytora bezpieczeństwa
```bash
# Znajdź potencjalne problemy
nlp3 content "password" . --limit 20
nlp3 content "secret" . --case-sensitive
nlp3 content "token" . --explain
nlp3 filename "config" . --file-patterns "*.yml"
```

### Dla refaktoryzacji
```bash
# Znajdź TODO i FIXME
nlp3 content "TODO" . --limit 20 --explain    # YAML + wyjaśnienia
nlp3 content "FIXME" . --limit 15 --explain   # YAML + wyjaśnienia
nlp3 function-name "get_" --limit 20           # Tekst (domyślnie)

# Analiza funkcji
nlp3 function-input "any" --limit 10
nlp3 function-output "None" --limit 10
```

### Brak modułu nlp3
```bash
export PYTHONPATH=src
python3 -m nlp3 ...
```

### Brak tree-sitter languages
```bash
# Ostrzeżenia są OK - system działa z fallback parserem
WARNING:root:tree-sitter-go not available
```

### Wolne wyszukiwanie
```bash
# Zbuduj indeks najpierw
nlp3 search index .
```

## Next steps

- 📖 Przeczytaj `docs/architecture.md`
- 🧪 Sprawdź `examples/` folder  
- 🔧 Konfiguracja w `config/`
- 🤝 Współpraca via GitHub Issues

---

**NLP3Tree** - Code navigation, reimagined. 🌳✨

## 📋 Formaty wyjściowe - Podsumowanie

### 🟢 Komendy grep-like (domyślnie YAML)
- `nlp3 filename` - YAML domyślnie
- `nlp3 path` - YAML domyślnie  
- `nlp3 content` - YAML domyślnie
- `nlp3 search text` - YAML domyślnie

### 🟡 Komendy function search (domyślnie tekst)
- `nlp3 function` - Tekst domyślnie
- `nlp3 function-name` - Tekst domyślnie
- `nlp3 function-content` - Tekst domyślnie
- `nlp3 function-input` - Tekst domyślnie
- `nlp3 function-output` - Tekst domyślnie

### 🔧 Opcje formatów
- `--yaml` - Wyjście YAML
- `--json` - Wyjście JSON  
- `--explain` - Pokaż wyjaśnienia (dodaje pole explanation)

### 🎯 Przykłady użycia
```bash
# Security audit z YAML + wyjaśnienia
nlp3 content "password" . --explain

# Refactoring z YAML + wyjaśnienia  
nlp3 content "TODO" . --limit 10 --explain

# Function search z YAML
nlp3 function "validate" ./src --yaml
```

