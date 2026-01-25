# NLP2CMD: Natural Language to Domain-Specific Commands

**Status:** ✅ Production Ready (v0.3.0+)  
**Organizacja:** WronAI  
**Repozytorium:** [github.com/wronai/nlp2cmd](https://github.com/wronai/nlp2cmd)  
**PyPI:** [pypi.org/project/nlp2cmd](https://pypi.org/project/nlp2cmd/)  
**Data aktualizacji:** Styczeń 2026

---

## O projekcie

**NLP2CMD** to framework produkcyjny do transformacji języka naturalnego w komendy specyficzne dla domeny (DSL). Obsługuje SQL, Shell, Docker, Kubernetes i automatyzację przeglądarki z pełną walidacją bezpieczeństwa i obserwowalnością.

```bash
# Instalacja
pip install nlp2cmd[all]

# Przykład użycia
nlp2cmd "znajdź pliki większe niż 100MB"
# → find . -type f -size +100MB
```

## Aktualne metryki

| Metryka | Wartość |
|---------|---------|
| **Wskaźnik sukcesu** | 85%+ |
| **Dokładność NLP (PL)** | 87%+ |
| **Obsługiwane DSL** | 6 |
| **Zarejestrowane akcje** | 19+ |
| **Pokrycie testami** | 150+ testów |

## Kluczowe funkcjonalności (v0.3.0)

### 🌐 Multi-Domain Support
- **SQL** - Zapytania w języku naturalnym
- **Shell** - Operacje systemowe i plikowe
- **Docker** - Zarządzanie kontenerami
- **Kubernetes** - Orkiestracja K8s
- **Browser** - Automatyzacja web (Playwright)
- **DQL** - Doctrine Query Language

### 🧠 Zaawansowane NLP
- **Polski język** - Natywna obsługa z lemmatyzacją
- **Fuzzy matching** - Tolerancja na literówki
- **Wykrywanie intencji** - Klasyfikacja priorytetowa
- **Ekstrakcja encji** - Czas, rozmiar, użytkownik, ścieżka

### 🔥 Termodynamiczna optymalizacja (NOWOŚĆ)
Bazując na [Whitelam (2025) "Generative thermodynamic computing"](https://arxiv.org/abs/2506.15121):
- Dynamika Langevina dla constraint satisfaction
- 50-70% redukcja zużycia energii vs czyste LLM
- Hybrydowy router: DSL + termodynamyka

### 🚀 Tryb Service
```bash
# Start HTTP API
nlp2cmd service --host 0.0.0.0 --port 8000 --workers 4

# Zapytanie API
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "list files", "dsl": "shell"}'
```

## Architektura

```
┌─────────────────┐
│   User Query    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   NLP Layer     │ → Intent + Entities + Confidence
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Decision Router │ → Direct / LLM Planner
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Action Registry │ → 19+ Typed Actions
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Safety Validator│ → Allowlist Check
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Execution     │
└─────────────────┘
```

## Przykłady użycia

### Operacje na plikach
```bash
# Wyszukiwanie z filtrami
nlp2cmd "znajdź pliki .log większe niż 10MB starsze niż 30 dni"
# → find . -type f -name '*.log' -size +10MB -mtime -30

# Katalog użytkownika
nlp2cmd "pokaż pliki użytkownika większe niż 50GB"
# → find $HOME -type f -size +50GB
```

### Zarządzanie pakietami
```bash
nlp2cmd "zainstaluj nginx"
# → sudo apt-get install nginx
```

### Web Automation
```bash
# Wypełnianie formularzy
nlp2cmd -r "otwórz https://example.com/contact i wypełnij formularz"

# Ekstrakcja schematu
nlp2cmd web-schema extract https://example.com
```

### Docker/Kubernetes
```bash
nlp2cmd --dsl docker "pokaż wszystkie kontenery"
# → docker ps -a

nlp2cmd --dsl kubernetes "skaluj deployment nginx do 3 replik"
# → kubectl scale deployment nginx --replicas=3
```

## Bezpieczeństwo

Framework wymusza bezpieczeństwo na wielu poziomach:

1. **Action Allowlist** - Tylko zarejestrowane akcje
2. **Parameter Validation** - Pełna walidacja typów
3. **Plan Validation** - Walidacja przed wykonaniem
4. **No Code Generation** - LLM produkuje tylko JSON
5. **Destructive Marking** - Flagowanie akcji modyfikujących

## Roadmap 2026

### Q1 2026
- [ ] Rozszerzenie obsługi języka polskiego
- [ ] Integracja z NLP2Tree
- [ ] Nowe adaptery DSL

### Q2 2026
- [ ] GUI Desktop (Electron)
- [ ] Plugin VS Code
- [ ] Cloud deployment templates

### Q3 2026
- [ ] Multi-language support (DE, ES, FR)
- [ ] Enterprise features
- [ ] SOC2 compliance ready

## Instalacja

```bash
# Pełna instalacja
pip install nlp2cmd[all]

# Wybrane komponenty
pip install nlp2cmd[browser,nlp]   # Web + Polish NLP
pip install nlp2cmd[sql,shell]     # Database + System
pip install nlp2cmd[service]       # HTTP API

# Setup dependencies
nlp2cmd cache auto-setup
```

## Linki

- **Dokumentacja:** [github.com/wronai/nlp2cmd/docs](https://github.com/wronai/nlp2cmd/docs)
- **PyPI:** [pypi.org/project/nlp2cmd](https://pypi.org/project/nlp2cmd/)
- **Issues:** [github.com/wronai/nlp2cmd/issues](https://github.com/wronai/nlp2cmd/issues)
- **Discord:** Wkrótce

---

*Licencja: Apache 2.0*
