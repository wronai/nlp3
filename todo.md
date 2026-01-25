# TODO List - NLP2Tree Project

## 📋 Podsumowanie z dokumentacji

Na podstawie dokumentacji z `docs/` został zidentyfikowany następujący stan projektów:

### 🎯 Aktualny stan projektów

| Projekt | Status | Priorytet | Opis |
|---------|--------|-----------|------|
| **NLP2CMD** | ✅ Production | Wysoki | Framework NLP do komend DSL - gotowy produkcyjnie |
| **Data API Tester** | ✅ Gotowy | Średni | Docker do testowania API - ukończony |
| **NLP2Tree** | 🔬 Koncepcja | **Kluczowy** | Uniwersalny nawigator drzew - główny cel |

---

## 🚀 NLP2Tree - Plan implementacji

### Faza 1: Core (Q1 2026) - **HIGH PRIORITY**
- [ ] **Unified Tree Interface (UTI)**
  - [ ] Definicja protokołu `TreeNode`
  - [ ] Podstawowe operacje: navigate, filter, search, transform
  - [ ] Metadane i typy węzłów
- [ ] **Filesystem Adapter**
  - [ ] Obsługa katalogów i plików
  - [ ] Metadane: size, modified, permissions
  - [ ] Wyszukiwanie z filtrami
- [ ] **JSON/YAML Adapter**
  - [ ] Parsowanie struktur zagnieżdżonych
  - [ ] Obsługa tablic i obiektów
  - [ ] Wartości skalarne jako liście
- [ ] **Basic NLP Engine**
  - [ ] Intencje nawigacyjne (find, list, filter, count)
  - [ ] Predykaty (size, name, type, contains, modified)
  - [ ] Polski + angielski (spaCy)
- [ ] **CLI Interface**
  - [ ] Podstawowe komendy
  - [ ] Formatowanie wyników (Rich)

### Faza 2: Web (Q2 2026) - **MEDIUM PRIORITY**
- [ ] **HTML DOM Adapter**
  - [ ] Parser HTML (BeautifulSoup/lxml)
  - [ ] Obsługa atrybutów i tekstów
  - [ ] Dynamiczne strony (Playwright)
- [ ] **REST API Adapter**
  - [ ] Klient HTTP (httpx)
  - [ ] Cache wyników
  - [ ] Obsługa paginacji
- [ ] **OpenAPI/Swagger Adapter**
  - [ ] Parsowanie specyfikacji
  - [ ] Nawigacja po endpointach
  - [ ] Analiza schematów
- [ ] **GraphQL Adapter**
  - [ ] Parser schematów GraphQL
  - [ ] Nawigacja po typach i polach

### Faza 3: Advanced (Q3 2026) - **LOW PRIORITY**
- [ ] **Git Tree Adapter**
  - [ ] Nawigacja po commitach
  - [ ] Struktura plików w repo
  - [ ] Branches i tags
- [ ] **Database Schema Adapter**
  - [ ] Schematy tabel i kolumn
  - [ ] Relacje między tabelami
- [ ] **Cloud Storage Adapters**
  - [ ] S3/GCS integracja
  - [ ] Wirtualne drzewa plików
- [ ] **Tree Diff/Comparison**
  - [ ] Porównywanie dwóch drzew
  - [ ] Znajdowanie różnic

### Faza 4: Intelligence (Q4 2026) - **FUTURE**
- [ ] **LLM-powered Complex Queries**
  - [ ] Zrozumienie złożonych intencji
  - [ ] Kontekstowe zapytania
- [ ] **Automatic Schema Discovery**
  - [ ] Detekcja struktury danych
  - [ ] Sugestie nawigacji
- [ ] **Cross-source Joins**
  - [ ] Łączenie danych z różnych źródeł
- [ ] **Caching & Optimization**
  - [ ] Inteligentne cache
  - [ ] Optymalizacja zapytań

---

## 🔗 Integracje

### NLP2CMD Integration
- [ ] Połączenie NLP2Tree z NLP2CMD
- [ ] Wspólne workflow: nawigacja → akcja
- [ ] Ujednolicony interfejs

### Data API Tester Integration
- [ ] Adapter OpenAPI dla Data API Tester
- [ ] Nawigacja po wynikach testów
- [ ] Walidacja struktur API

---

## 🛠️ Technologie do zaimplementowania

### Core Dependencies
- [ ] **Python 3.10+** - Base language
- [ ] **spaCy** - NLP processing (pl_core_news_md, en_core_web_md)
- [ ] **Pydantic** - Data validation
- [ ] **Rich** - Terminal UI
- [ ] **Click** - CLI framework

### Web & HTTP
- [ ] **httpx** - Async HTTP client
- [ ] **lxml/BeautifulSoup** - HTML parsing
- [ ] **Playwright** - Browser automation

### Storage & Data
- [ ] **aiofiles** - Async file operations
- [ ] **GitPython** - Git operations
- [ ] **SQLAlchemy** - Database schemas

---

## 📝 Przykłady użycia do implementacji

### System plików
```python
nav.query("znajdź wszystkie pliki .py większe niż 1MB", root="/home/user/projects")
```

### JSON/API
```python
nav.query("pokaż użytkowników z Warszawy", source=api_response)
```

### HTML DOM
```python
nav.query("znajdź wszystkie formularze z polem email", source="https://example.com")
```

### GraphQL Schema
```python
nav.query("które typy mają pole 'createdAt'?", source=graphql_schema)
```

---

## 🎯 Milestones

### MVP (v0.1.0) - Koniec Q1 2026
- Filesystem Adapter + JSON Adapter
- Basic NLP (polski)
- CLI interface

### v0.2.0 - Koniec Q2 2026
- HTML DOM Adapter
- REST API Adapter
- OpenAPI integration

### v1.0.0 - Koniec Q3 2026
- Pełny zestaw adapterów
- Stabilne API
- Dokumentacja

---

## 📚 Zasoby

### Dokumentacja
- [NLP2CMD Production Ready](docs/nlp2cmd-production-ready-nlp-framework.md)
- [Data API Tester](docs/data-api-tester-universal-validation.md)
- [NLP2Tree Concept](docs/nlp2tree-universal-context-navigator.md)

### Linki zewnętrzne
- [Whitelam (2025) "Generative thermodynamic computing"](https://arxiv.org/abs/2506.15121)
- [WronAI Organization](https://github.com/wronai)
- [prototypowanie.pl](https://www.prototypowanie.pl)

---

*Ostatnia aktualizacja: Styczeń 2026*
*Status: Aktywny rozwój - Faza 1 (Core)*
