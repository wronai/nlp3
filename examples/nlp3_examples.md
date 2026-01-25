# NLP3 - Przykłady użycia

Przykłady demonstrujące możliwości NLP3 - Universal Context Navigator.

## 📁 System plików

### Podstawowe wyszukiwanie
```bash
# Znajdź wszystkie pliki Python
nlp3 query "znajdź pliki .py" ./src

# Znajdź pliki konfiguracyjne
nlp3 query "znajdź pliki .json" ./config

# Znajdź pliki README
nlp3 query "znajdź README" . --preload
```

### Filtrowanie po rozmiarze
```bash
# Pliki większe niż 10KB
nlp3 query "pliki większe niż 10KB" ./docs

# Pliki mniejsze niż 1KB
nlp3 query "pliki mniejsze niż 1KB" ./src

# Pliki między 5KB a 20KB
nlp3 query "pliki między 5KB a 20KB" ./src
```

### Filtrowanie po dacie modyfikacji
```bash
# Zmodyfikowane w ostatnim tygodniu
nlp3 query "pliki zmodyfikowane w ostatnim tygodniu" ./src

# Zmodyfikowane wczoraj
nlp3 query "pliki zmodyfikowane wczoraj" ./src

# Zmodyfikowane w ostatnich 3 dniach
nlp3 query "pliki zmodyfikowane w ostatnich 3 dniach" ./src
```

### Filtrowanie po nazwie
```bash
# Pliki z nazwą "config"
nlp3 query "pliki z nazwą config" ./etc

# Pliki zawierające "test"
nlp3 query "pliki zawierające test" ./tests

# Pliki zaczynające się na "main"
nlp3 query "pliki zaczynające się od main" ./src
```

### Złożone zapytania
```bash
# Pliki Python większe niż 5KB zmodyfikowane wczoraj
nlp3 query "pliki python większe niż 5KB zmodyfikowane wczoraj" ./src

# Pliki JSON lub YAML z rozmiarem > 2KB
nlp3 query "pliki json lub yaml większe niż 2KB" ./config

# Pliki konfiguracyjne nie zmodyfikowane w ostatnim miesiącu
nlp3 query "pliki konfiguracyjne nie zmodyfikowane w ostatnim miesiącu" ./config
```

## 🌐 HTML i dokumenty

### Nawigacja po HTML
```bash
# Znajdź wszystkie nagłówki H1
nlp3 query "znajdź tag h1" ./docs/index.html

# Znajdź elementy z klasą "navigation"
nlp3 query "znajdź class navigation" ./docs/index.html

# Znajdź elementy z ID "main-content"
nlp3 query "znajdź id main-content" ./docs/index.html

# Znajdź wszystkie linki
nlp3 query "znajdź tag a" ./docs/index.html

# Znajdź obrazy
nlp3 query "znajdź tag img" ./docs/index.html
```

### Analiza dokumentacji
```bash
# Znajdź sekcje artykułów
nlp3 query "znajdź tag article" ./docs/index.html

# Znajdź przyciski do kodu
nlp3 query "znajdź tag code" ./docs/index.html

# Znajdź tabele
nlp3 query "znajdź tag table" ./docs/index.html

# Znajdź elementy z atrybutem data-
nlp3 query "znajdź atrybut data-" ./docs/index.html
```

### Złożone zapytania HTML
```bash
# Znajdź nagłówki H1 z klasą "title"
nlp3 query "znajdź tag h1 class title" ./docs/index.html

# Znajdź linki w nawigacji
nlp3 query "znajdź tag a w tag nav" ./docs/index.html

# Znajdź obrazy z atrybutem alt
nlp3 query "znajdź tag img z atrybutem alt" ./docs/index.html
```

## 🚀 REST API

### Analiza odpowiedzi API
```bash
# Sprawdź status HTTP
nlp3 query "znajdź status" https://httpbin.org/status/200

# Analizuj dane JSON
nlp3 query "znajdź data" https://httpbin.org/json

# Znajdź nagłówki odpowiedzi
nlp3 query "znajdź headers" https://httpbin.org/json

# Znajdź URL odpowiedzi
nlp3 query "znajdź url" https://httpbin.org/json
```

### Testowanie endpointów
```bash
# Sprawdź status 200
nlp3 query "znajdź status 200" https://httpbin.org/status/200

# Sprawdź status 404
nlp3 query "znajdź status 404" https://httpbin.org/status/404

# Sprawdź status 500
nlp3 query "znajdź status 500" https://httpbin.org/status/500

# Sprawdź status 403
nlp3 query "znajdź status 403" https://httpbin.org/status/403
```

### Analiza danych z API
```bash
# Znajdź użytkowników
nlp3 query "znajdź users" https://jsonplaceholder.typicode.com/users

# Znajdź posty
nlp3 query "znajdź posts" https://jsonplaceholder.typicode.com/posts

# Znajdź komentarze
nlp3 query "znajdź comments" https://jsonplaceholder.typicode.com/comments

# Znajdź albumy
nlp3 query "znajdź albums" https://jsonplaceholder.typicode.com/albums
```

### Złożone zapytania API
```bash
# Znajdź użytkowników z ID > 5
nlp3 query "znajdź users z id większym niż 5" https://jsonplaceholder.typicode.com/users

# Znajdź posty z tytułem zawierającym "sunt"
nlp3 query "znajdź posts z tytułem zawierającym sunt" https://jsonplaceholder.typicode.com/posts

# Znajdź komentarze do postów z ID 1
nlp3 query "znajdź comments do postów z id 1" https://jsonplaceholder.typicode.com/comments?postId=1
```

## 📄 Formaty JSON i YAML

### Praca z plikami JSON
```bash
# Znajdź klucz "database" w pliku JSON
nlp3 query "znajdź klucz database" ./config/database.json

# Znajdź wartość "port" w konfiguracji
nlp3 query "znajdź wartość port" ./config/database.json

# Znajdź hosty w liście serwerów
nlp3 query "znajdź hosty" ./config/servers.json

# Znajdź środowiska deweloperskie
nlp3 query "znajdź środowiska deweloperskie" ./config/environments.json
```

### Praca z plikami YAML
```bash
# Znajdź usługi w Docker Compose
nlp3 query "znajdź usługi" ./docker-compose.yml

# Znajdź porty w konfiguracji
nlp3 query "znajdź porty" ./docker-compose.yml

# Znajdź obrazy Docker
nlp3 query "znajdź obrazy" ./docker-compose.yml

# Znajdź wolumeny danych
nlp3 query "znajdź volumes" ./docker-compose.yml
```

### Konwersja między formatami
```bash
# JSON jako string
nlp3 query "znajdź użytkowników" '{"users": [{"name": "Jan", "city": "Warszawa"}]}'

# Zagnieżdżony JSON
nlp3 query "znajdź użytkowników z Warszawy" '{"users": [{"name": "Jan", "city": "Warszawa"}, {"name": "Anna", "city": "Kraków"}]}'

# YAML jako string
nlp3 query "znajdź usług" 'services:\n  web:\n    image: nginx\n  ports:\n      - "80:80"'

# Zagnieżdżony YAML
nlp3 query "znajdź port 8080" 'services:\n  app:\n    ports:\n      - "8080:8080"'
```

## 🔍 Eksploracja i inspekcja

### Eksploracja struktury
```bash
# Eksploruj katalog z głębokością 3
nlp3 explore ./src --depth 3

# Eksploruj w formacie drzewa
nlp3 explore ./docs --format tree --depth 2

# Eksploruj w formacie tabeli
nlp3 explore ./src --format table --depth 2

# Eksploruj plik JSON
nlp3 explore ./config/database.json --depth 3
```

### Inspekcja metadanych
```bash
# Inspekcja pliku HTML
nlp3 inspect ./docs/index.html --depth 2

# Inspekcja odpowiedzi API
nlp3 inspect https://httpbin.org/json --depth 3

# Inspekcja katalogu z głębokością 4
nlp3 inspect ./src --depth 4

# Inspekcja pliku konfiguracyjnego
nlp3 inspect ./config/database.yaml --depth 2
```

### Analiza zapytań NLP
```bash
# Analiza prostego zapytania
nlp3 parse "znajdź pliki .py"

# Analiza złożonego zapytania
nlp3 parse "znajdź pliki python większe niż 5KB zmodyfikowane wczoraj"

# Analiza zapytania z wieloma predykatami
nlp3 parse "znajdź tag h1 class title w pliku html"

# Analiza zapytania o API
nlp3 parse "znajdź status 200 z endpointu /api/users"
```

## 📊 Różne formaty wyjściowe

### Tabela (domyślna)
```bash
# Format tabeli
nlp3 query "znajdź pliki .py" ./src --format table

# Tabela z pełnymi ścieżkami
nlp3 query "znajdź pliki .py" ./src --format table
```

### Drzewo
```bash
# Format drzewa
nlp3 explore ./src --format tree --depth 2

# Drzewo z metadanymi
nlp3 explore ./src --format tree --depth 3
```

### JSON
```bash
# Format JSON
nlp3 query "znajdź pliki .py" ./src --format json

# JSON do dalszego przetwarzania
nlp3 query "znajdź pliki .py" ./src --format json | jq '.[].name'
```

### YAML
```bash
# Format YAML
nlp3 query "znajdź pliki .py" ./src --format yaml

# YAML do konfiguracji
nlp3 query "znajdź pliki .py" ./src --format yml
```

### CSV
```bash
# Format CSV
nlp3 query "znajdź pliki .py" ./src --format csv

# CSV do Excel
nlp3 query "znajdź pliki .py" ./src --format csv > pliki.csv
```

### Markdown
```bash
# Format Markdown
nlp3 query "znajdź pliki .py" ./src --format markdown

# Markdown z aliasem
nlp3 query "znajdź pliki .py" ./src --format md

# Markdown z aliasem "toon"
nlp3 query "znajdź pliki .py" ./src --format toon

# Zapisz do pliku
nlp3 query "znajdź pliki .py" ./src --format markdown > raport.md
```

### XML
```bash
# Format XML
nlp3 query "znajdź pliki .py" ./src --format xml

# XML do integracji systemowej
nlp3 query "znajdź pliki .py" ./src --format xml > dane.xml
```

### HTML
```bash
# Generuj raport HTML
nlp3 query "znajdź pliki .py" ./src --format html

# Raport HTML z metadanymi
nlp3 inspect ./src --depth 2 --format html
```

## 🎯 Praktyczne scenariusze

### Analiza logów
```bash
# Znajdź błędy w logach aplikacji
nlp3 query "znajdź ERROR" ./logs/application.log

# Znajdź ostrzeżenia w logach
nlp3 query "znajdź WARNING" ./logs/

# Znajdź błędy z ostatniej godziny
nlp3 query "znajdź ERROR z ostatniej godziny" ./logs/

# Znajdź logi większe niż 1MB
nlp3 query "znajdź logi większe niż 1MB" ./logs/
```

### Analiza konfiguracji
```bash
# Znajdź wszystkie porty w konfiguracji
nlp3 query "znajdź port" ./config/

# Znajdź hasła bazy danych
nlp3 query "znajdź host" ./config/database.yml

# Znajdź klucze API
nlp3 query "znajdź klucz api" ./config/secrets.json

# Znajdź ścieżki do plików
nlp3 query "znajdź ścieżki" ./config/paths.yml
```

### Analiza dokumentacji
```bash
# Znajdź wszystkie API w dokumentacji
nlp3 query "znajdź tag a" ./docs/api.html

# Znajdź przykłady kodu
nlp3 query "znajdź tag pre" ./docs/examples.html

# Znajdź tabele z danymi
nlp3 query "znajdź tag table" ./docs/data.html

# Generuj spis treści dokumentacji
nlp3 explore ./docs --format markdown --depth 2 > spis_tresci.md
```

### Testowanie API
```bash
# Sprawdź status endpointu
nlp3 query "znajdź status" https://api.example.com/health

# Analizuj odpowiedzi API
nlp3 inspect https://api.example.com/users/1 --depth 2

# Znajdź dane użytkownika
nlp3 query "znajdź dane użytkownika" https://api.example.com/users/1

# Porównaj odpowiedzi API
nlp3 query "znajdź status" https://api.example.com/users/1
nlp3 query "znajdź status" https://api.example.com/posts/1
```

## 🔧 Zaawansowane techniki

### Wyrażenia regularne w zapytaniach
```bash
# Używanie wyrażeń regularnych
nlp3 query "znajdź pliki .*\.py$" ./src

# Znajdź pliki z numerami w nazwie
nlp3 query "znajdź pliki \d+\.py$" ./src

# Znajdź pliki z myślnikami
nlp3 query "znajdź pliki .*test.*\.py$" ./tests
```

### Operatory logiczne
```bash
# Operatory AND (domyślnie)
nlp3 query "znajdź pliki python i większe niż 10KB" ./src

# Operatory OR (planowane)
# nlp3 query "znajdź pliki python lub javascript" ./src

# Operatory NOT (planowane)
# nlp3 query "znajdź pliki python nie test" ./src
```

### Zagnieżdżone struktury
```bash
# Znajdź elementy w zagnieżdżonych strukturach
nlp3 query "znajdź tag a w tag nav" ./docs/index.html

# Znajdź pola w formularzach
nlp3 query "znajdź tag input w tag form" ./docs/contact.html

# Znajdź elementy listy w kontenerach
nlp3 query "znajdź tag li w tag ul" ./docs/navigation.html
```

## 🚀 Przykłady z rzeczywistych projektów

### Analiza projektu Python
```bash
# Znajdź moduły główne
nlp3 query "znajdź __init__.py" ./src

# Znajdź pliki konfiguracyjne
nlp3 query "znajdź config" ./src --preload

# Znajdź pliki testowe
nlp3 query "znajdź test" ./tests

# Znajdź pliki z dokumentacją
nlp3 query "znajdź readme" . --preload

# Znajdź pliki z wymaganiami
nlp3 query "znajdź requirements" . --preload
```

### Analiza projektu web
```bash
# Znajdź pliki HTML
nlp3 query "znajdź pliki .html" ./public

# Znajdź pliki CSS
nlp3 query "znajdź pliki .css" ./public

# Znajdź pliki JavaScript
nlp3 query "znajdź pliki .js" ./public

# Znajdź obrazy i ikony
nlp3 query "znajdź pliki .png .jpg .ico .svg" ./assets
```

### Analiza danych
```bash
# Znajdź pliki CSV z danymi
nlp3 query "znajdź pliki .csv" ./data

# Znajdź pliki Excel
nlp3 query "znajdź pliki .xlsx .xls" ./data

# Znajdź pliki PDF
nlp3 query "znajdź pliki .pdf" ./documents

# Znajdź pliki XML
nlp3 query "znajdź pliki .xml" ./data
```

---

## 💡 Wskazówki

1. **Używaj języka naturalnego** - NLP3 rozumie polski i angielski
2. **Bądź konkretny** - "znajdź pliki .py" jest lepsze niż "znajdź pliki"
3. **Kombinuj filtry** - "pliki python większe niż 10KB zmodyfikowane wczoraj"
4. **Wybierz odpowiedni format** - `--format table` do podglądu, `--format json` do dalszego przetwarzania
5. **Używaj inspekcji** - `nlp3 inspect` do analizy nieznanych struktur

NLP3 to potężne narzędzie do eksploracji danych - używaj go mądrze! 🚀
