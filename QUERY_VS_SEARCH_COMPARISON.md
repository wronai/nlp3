# 🔍 Porównanie: nlp3 query vs nlp3 search

## 📊 Performance Comparison

| Metryka | nlp3 query | nlp3 search |
|---------|------------|-------------|
| **Szybkość (1k plików)** | 10-30s | 0.1-0.5s |
| **Szybkość (10k plików)** | 60-180s | 0.3-1s |
| **Szybkość (100k plików)** | 5-20min | 1-2s |
| **Pamięć RAM** | Niska | Średnia |
| **Setup** | Brak | Indeksowanie |
| **Aktualność** | 100% | Zależy od indeksu |

## 🏗️ Architektura

### nlp3 query (Real-time)
```
Zapytanie → Parsowanie plików → NLP → Filtrowanie → Wyniki
    ↓           ↓            ↓        ↓        ↓
  Natychmiast  Każdy raz  Za każdym  Na żywo  Bez cache
```

### nlp3 search (Indexed)
```
Zapytanie → Query Cache → Indeks Odwrócony → Vector Index → Wyniki
    ↓           ↓            ↓              ↓           ↓
  Błyskawiczny  Cache       Pre-indexed    Pre-indexed  Cache
```

## 🔧 Kluczowe różnice

### nlp3 query
**✅ Zalety:**
- **Real-time parsing** - zawsze aktualne wyniki
- **Brak setupu** - działa od razu
- **Uniwersalny** - działa z dowolnym źródłem danych
- **Prosty** - jedna komenda

**❌ Wady:**
- **Wolny** - parsuje pliki za każdym razem
- **Brak cache** - nie zapamiętuje wyników
- **Brak semantyki** - tylko keyword search
- **Ograniczone filtrowanie**

### nlp3 search
**✅ Zalety:**
- **Błyskawiczny** - 100x+ szybszy
- **Semantic search** - wyszukiwanie based na znaczeniu
- **Zaawansowane filtrowanie** - typy, języki, patterns
- **Inteligentny cache** - query result caching
- **Statystyki** - szczegółowe metryki repozytorium

**❌ Wady:**
- **Wymaga indeksowania** - jednorazowy setup
- **Przestarzały indeks** - wymaga aktualizacji
- **Ograniczony do kodu** - specjalizowany

## 🚀 Propozycje optymalizacji nlp3 query

### 1. 🗄️ Intelligent Caching Layer

```python
# Dodaj cache do nlp3 query
class QueryCache:
    def __init__(self):
        self.cache = {}
        self.file_mtimes = {}
    
    def get_cached_result(self, query, source_path):
        cache_key = f"{query}:{source_path}"
        if cache_key in self.cache:
            cached_result, cached_mtime = self.cache[cache_key]
            current_mtime = self.get_source_mtime(source_path)
            if current_mtime == cached_mtime:
                return cached_result
        return None
    
    def cache_result(self, query, source_path, result):
        cache_key = f"{query}:{source_path}"
        mtime = self.get_source_mtime(source_path)
        self.cache[cache_key] = (result, mtime)
```

### 2. ⚡ Lazy Indexing

```python
# Buduj indeks w tle podczas pierwszego zapytania
class LazyIndexer:
    def __init__(self, source_path):
        self.source_path = source_path
        self.index = None
        self.indexing = False
    
    def ensure_indexed(self):
        if self.index is None and not self.indexing:
            self.indexing = True
            # Build index in background
            self.index = self.build_index()
            self.indexing = False
        return self.index
```

### 3. 🧠 Hybrid NLP + Semantic Search

```python
# Dodaj semantic search do nlp3 query
class HybridSearchEngine:
    def __init__(self):
        self.keyword_search = KeywordSearch()
        self.semantic_search = SemanticSearch()
    
    def search(self, query, source):
        # Keyword search (fast)
        keyword_results = self.keyword_search.search(query, source)
        
        # Semantic search (if available)
        semantic_results = []
        if self.semantic_search.available:
            semantic_results = self.semantic_search.search(query, source)
        
        # Combine results
        return self.merge_results(keyword_results, semantic_results)
```

### 4. 📊 Incremental Parsing

```python
# Parsuj tylko zmienione pliki
class IncrementalParser:
    def __init__(self):
        self.parsed_files = {}
        self.file_mtimes = {}
    
    def parse_if_changed(self, file_path):
        current_mtime = file_path.stat().st_mtime
        if (file_path not in self.parsed_files or 
            file_path not in self.file_mtimes or
            current_mtime != self.file_mtimes[file_path]):
            
            # Parse file only if changed
            ast = self.parse_file(file_path)
            self.parsed_files[file_path] = ast
            self.file_mtimes[file_path] = current_mtime
        
        return self.parsed_files[file_path]
```

### 5. 🎯 Smart Query Optimization

```python
# Optymalizuj zapytania based na typie
class QueryOptimizer:
    def optimize_query(self, query, source_type):
        if source_type == "filesystem":
            # Use filesystem-specific optimizations
            return self.optimize_filesystem_query(query)
        elif source_type == "code":
            # Use code-specific optimizations
            return self.optimize_code_query(query)
        else:
            return query
```

## 🔄 Integration Strategy

### Option 1: Enhanced nlp3 query
```bash
# Zachowaj prostotę, dodaj optymalizacje
nlp3 query "znajdź funkcje" --cache --semantic
```

### Option 2: Hybrid Command
```bash
# Automatycznie wybierz najlepszą metodę
nlp3 smart-query "znajdź funkcje"  # Auto-detect i optymalizacja
```

### Option 3: Unified Interface
```bash
# Połącz oba podejścia
nlp3 query "znajdź funkcje" --indexed  # Użyj indeksu jeśli dostępny
nlp3 query "znajdź funkcje" --realtime  # Wymuś real-time
```

## 📈 Implementation Priority

### Phase 1: Quick Wins (1-2 dni)
1. **Query Result Cache** - cache wyników zapytań
2. **File MTimestamp Tracking** - śledzenie zmian plików
3. **Smart Query Routing** - wybór optymalnej metody

### Phase 2: Medium Effort (3-5 dni)
1. **Lazy Indexing** - buduj indeks w tle
2. **Incremental Parsing** - parsuj tylko zmiany
3. **Hybrid Search** - keyword + semantic

### Phase 3: Advanced (1-2 tygodnie)
1. **Full Semantic Integration** - sentence-transformers
2. **Advanced Caching** - multi-level cache
3. **Performance Monitoring** - metrics i profiling

## 🎯 Recommended Approach

**Najlepsza strategia:**

1. **Zachowaj nlp3 query** jako prosty, uniwersalny interface
2. **Dodaj inteligentny cache** dla często używanych zapytań
3. **Integruj z nlp3 search** jako backend dla dużych repozytoriów
4. **Auto-detect** - automatycznie użyj nlp3 search dla kodu

```bash
# Proste zapytania - nlp3 query (szybkie setup)
nlp3 query "znajdź pliki .py" ./src

# Złożone zapytania - auto-switch do nlp3 search
nlp3 query "znajdź funkcje walidujące dane" ./src  # Auto użycie indeksu

# Jawnie wybierz metodę
nlp3 query "znajdź TODO" --force-realtime  # Zawsze real-time
nlp3 query "znajdź TODO" --force-indexed    # Zawsze z indeksu
```

## 🔍 Code Examples

### Enhanced nlp3 query with caching
```python
async def enhanced_query(query_text, source_obj, use_cache=True):
    # Check cache first
    if use_cache:
        cached_result = query_cache.get(query_text, source_obj)
        if cached_result:
            return cached_result
    
    # Check if indexed search is available
    if is_code_repository(source_obj) and has_index(source_obj):
        return await indexed_search(query_text, source_obj)
    
    # Fallback to real-time parsing
    result = await realtime_query(query_text, source_obj)
    
    # Cache result
    if use_cache:
        query_cache.set(query_text, source_obj, result)
    
    return result
```

### Smart query routing
```python
def should_use_indexed_search(query, source):
    # Use indexed search for:
    # - Large repositories (>100 files)
    # - Complex queries (multiple predicates)
    # - Code repositories with existing index
    # - Semantic queries
    
    file_count = count_files(source)
    query_complexity = analyze_query_complexity(query)
    has_index = check_index_exists(source)
    
    return (file_count > 100 or 
            query_complexity > 0.7 or 
            (has_index and is_semantic_query(query)))
```

## 🎉 Conclusion

**nlp3 query** = prostota, uniwersalność, real-time
**nlp3 search** = performance, semantyka, zaawansowane funkcje

**Najlepsze rozwiązanie:** hybrydowe podejście z inteligentnym routingiem, które automatycznie wybiera optymalną metodę based na kontekście zapytania i źródła danych.
