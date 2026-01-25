# NLP3 - Examples

Przykłady demonstrujące możliwości NLP3 - Universal Context Navigator.

## 📁 Directory Structure

```
examples/
├── nlp3_examples.md         # 30 przykładowych komend NLP3
├── run_examples.py         # Skrypt do uruchamiania wszystkich przykładów
└── README.md              # Ten plik
```

## 🚀 Quick Start

```bash
# Uruchom wszystkie 30 przykładów
python3 examples/run_examples.py

# Uruchom pojedyncze przykłady
nlp3 query "znajdź pliki .py" ./src
nlp3 query "znajdź tag h1" ./docs/index.html
nlp3 query "znajdź status" https://httpbin.org/status/200
```

## 📋 30 Przykładów NLP3

### 📁 System plików (10 przykładów)

1. **Podstawowe wyszukiwanie plików Python**
   ```bash
   nlp3 query "znajdź pliki .py" ./src
   ```

2. **Filtrowanie po rozmiarze**
   ```bash
   nlp3 query "pliki większe niż 10KB" ./docs
   ```

3. **Pliki mniejsze niż 1KB**
   ```bash
   nlp3 query "pliki mniejsze niż 1KB" ./src
   ```

4. **Filtrowanie po dacie modyfikacji**
   ```bash
   nlp3 query "pliki zmodyfikowane w ostatnim tygodniu" ./src
   ```

5. **Filtrowanie po nazwie**
   ```bash
   nlp3 query "pliki z nazwą config" ./etc
   ```

6. **Pliki zawierające "test"**
   ```bash
   nlp3 query "pliki zawierające test" ./tests
   ```

7. **Eksploracja w formacie drzewa**
   ```bash
   nlp3 explore ./src --depth 2 --format tree
   ```

8. **Eksploracja w formacie tabeli**
   ```bash
   nlp3 explore ./docs --depth 2 --format table
   ```

9. **Inspekcja katalogu**
   ```bash
   nlp3 inspect ./src --depth 2
   ```

10. **Analiza zapytania NLP**
    ```bash
    nlp3 parse "znajdź pliki python większe niż 5KB"
    ```

### 🌐 HTML i dokumenty (5 przykładów)

11. **Nawigacja po HTML - nagłówki**
    ```bash
    nlp3 query "znajdź tag h1" ./docs/index.html
    ```

12. **Elementy z klasą CSS**
    ```bash
    nlp3 query "znajdź class navigation" ./docs/index.html
    ```

13. **Elementy z ID**
    ```bash
    nlp3 query "znajdź id main-content" ./docs/index.html
    ```

14. **Wyszukiwanie linków**
    ```bash
    nlp3 query "znajdź tag a" ./docs/index.html
    ```

15. **Inspekcja pliku HTML**
    ```bash
    nlp3 inspect ./docs/index.html --depth 2
    ```

### 🚀 REST API (5 przykładów)

16. **Status HTTP 200**
    ```bash
    nlp3 query "znajdź status" https://httpbin.org/status/200
    ```

17. **Dane JSON z API**
    ```bash
    nlp3 query "znajdź data" https://httpbin.org/json
    ```

18. **Nagłówki odpowiedzi**
    ```bash
    nlp3 query "znajdź headers" https://httpbin.org/json
    ```

19. **URL odpowiedzi**
    ```bash
    nlp3 query "znajdź url" https://httpbin.org/json
    ```

20. **Inspekcja odpowiedzi API**
    ```bash
    nlp3 inspect https://httpbin.org/json --depth 2
    ```

### 📄 Formaty wyjściowe (5 przykładów)

21. **Format JSON**
    ```bash
    nlp3 query "znajdź pliki .py" ./src --format json
    ```

22. **Format YAML**
    ```bash
    nlp3 query "znajdź pliki .py" ./src --format yaml
    ```

23. **Format CSV**
    ```bash
    nlp3 query "znajdź pliki .py" ./src --format csv
    ```

24. **Format Markdown**
    ```bash
    nlp3 query "znajdź pliki .py" ./src --format markdown
    ```

25. **Format XML**
    ```bash
    nlp3 query "znajdź pliki .py" ./src --format xml
    ```

### 🎯 Praktyczne scenariusze (5 przykładów)

26. **Analiza projektu Python - moduły**
    ```bash
    nlp3 query "znajdź __init__.py" ./src
    ```

27. **Pliki dokumentacji**
    ```bash
    nlp3 query "znajdź readme" . --preload
    ```

28. **Pliki konfiguracyjne**
    ```bash
    nlp3 query "znajdź config" ./src --preload
    ```

29. **Przykłady kodu w dokumentacji**
    ```bash
    nlp3 query "znajdź tag code" ./docs/index.html
    ```

30. **Tabele w dokumentacji**
    ```bash
    nlp3 query "znajdź tag table" ./docs/index.html
    ```

## 🔧 Uruchamianie przykładów

### Automatyczny runner

```bash
# Uruchom wszystkie 30 przykładów
python3 examples/run_examples.py

# Uruchom z podsumowaniem
python3 examples/run_examples.py | tail -10
```

### Ręczne uruchamianie

```bash
# Wybierz kategorię
cd examples

# System plików
nlp3 query "znajdź pliki .py" ../src

# HTML
nlp3 query "znajdź tag h1" ../docs/index.html

# REST API
nlp3 query "znajdź status" https://httpbin.org/status/200

# Formaty wyjściowe
nlp3 query "znajdź pliki .py" ../src --format json
```

## 📊 Wyniki

Przykłady demonstrują:

- ✅ **Wyszukiwanie plików** po rozmiarze, dacie, nazwie
- ✅ **Nawigacja HTML** po tagach, klasach, ID
- ✅ **Analiza REST API** z metadanymi
- ✅ **11 formatów wyjściowych** (table, tree, json, yaml, csv, markdown, xml, html)
- ✅ **Eksploracja i inspekcja** struktur
- ✅ **NLP w języku polskim** i angielskim

## 🎯 Funkcjonalności pokazane

### Predykaty NLP
- `size` - filtrowanie po rozmiarze (KB, MB, GB)
- `name` - filtrowanie po nazwie
- `modified` - filtrowanie po dacie modyfikacji
- `tag` - filtrowanie HTML po tagu
- `class` - filtrowanie HTML po klasie CSS
- `id` - filtrowanie HTML po ID

### Formaty wyjściowe
- `table` - Rich tabela (domyślny)
- `tree` - Drzewiasta wizualizacja
- `json` - Struktura JSON
- `yaml`/`yml` - Konfiguracja
- `csv` - Dane tabelaryczne
- `markdown`/`md`/`toon` - Dokumentacja
- `xml` - Integracja systemowa
- `html` - Raporty HTML

### Komendy CLI
- `query` - wyszukiwanie NLP
- `explore` - eksploracja struktury
- `inspect` - inspekcja metadanych
- `parse` - analiza zapytań

## 💡 Wskazówki

1. **Używaj języka naturalnego** - NLP3 rozumie polski i angielski
2. **Kombinuj filtry** - "pliki python większe niż 5KB zmodyfikowane wczoraj"
3. **Wybierz format** - `--format table` do podglądu, `--format json` do przetwarzania
4. **Używaj inspekcji** - `nlp3 inspect` do analizy nieznanych struktur

## 📚 Related Documentation

- [Main README](../README.md)
- [NLP3 Core](../src/nlp3/)
- [CLI Reference](../src/nlp3/cli.py)
- [Output Formats](../src/nlp3/output/)

---

**NLP3 - Universal Context Navigator** 🚀

*Navigate anything with natural language.*
