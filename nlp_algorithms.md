# 🧠 Algorytmy NLP dla korekty literówek w języku polskim

## 📋 Podstawowe algorytmy

### 1. **Levenshtein Distance**
- **Opis**: Odległość edycyjna między dwoma stringami
- **Zastosowanie**: Podstawowe dopasowywanie literówek
- **Wydajność**: O(n*m) gdzie n,m to długości stringów

```python
from Levenshtein import distance as lev_distance

def suggest_command(query, commands):
    suggestions = []
    for cmd in commands:
        dist = lev_distance(query.lower(), cmd.lower())
        if dist <= 2 and dist > 0:
            suggestions.append((cmd, dist))
    return sorted(suggestions, key=lambda x: x[1])
```

### 2. **Damerau-Levenshtein**
- **Opis**: Rozszerzenie Levenshtein o transpozycję liter
- **Zastosowanie**: Lepsze dla literówek z zamienionymi literami (np. "alp" → "lap")
- **Polski**: Idealny dla polskich literówek z transpozycją

```python
import textdistance

def suggest_with_transposition(query, commands):
    suggestions = []
    for cmd in commands:
        dist = textdistance.damerau_levenshtein(query.lower(), cmd.lower())
        if dist <= 2:
            suggestions.append((cmd, dist))
    return sorted(suggestions, key=lambda x: x[1])
```

### 3. **Jaro-Winkler Distance**
- **Opis**: Podobieństwo dla podobnych nazw
- **Zastosowanie**: Dopasowywanie nazw plików, komend
- **Wydajność**: Szybki dla krótkich stringów

```python
from jellyfish import jaro_winkler_similarity

def suggest_jaro_winkler(query, commands):
    suggestions = []
    for cmd in commands:
        similarity = jaro_winkler_similarity(query.lower(), cmd.lower())
        if similarity >= 0.8:  # 80% podobieństwa
            suggestions.append((cmd, similarity))
    return sorted(suggestions, key=lambda x: -x[1])  # malejąco
```

### 4. **N-gramy (2-gram, 3-gram)**
- **Opis**: Kontekstowe podobieństwo based na n-gramach
- **Zastosowanie**: Dopasowywanie przy dużych literówkach
- **Polski**: Dobry dla polskich słów z podobnymi fragmentami

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def suggest_ngrams(query, commands):
    # Przygotowanie n-gramów
    vectorizer = TfidfVectorizer(analyzer='char', ngram_range=(2, 3))
    corpus = [query] + commands
    tfidf = vectorizer.fit_transform(corpus)
    
    # Porównanie zapytania z komendami
    similarities = cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()
    
    suggestions = []
    for i, similarity in enumerate(similarities):
        if similarity >= 0.3:  # 30% podobieństwa
            suggestions.append((commands[i], similarity))
    
    return sorted(suggestions, key=lambda x: -x[1])
```

## 🚀 Zaawansowane algorytmy

### 5. **SymSpell**
- **Opis**: Szybka korekta literówek bazująca na słowniku
- **Zastosowanie**: Produkcja korekta literówek
- **Wydajność**: O(1) dla korekty

```python
from symspellpy import SymSpell, Verbosity

def setup_symspell():
    sym_spell = SymSpell(max_dictionary_edit_distance=2, prefix_length=7)
    
    # Dodanie polskiego słownika
    # sym_spell.load_dictionary("polish_words.txt", term_index=0, count_index=1)
    
    # Dla NLP3 - dodanie komend
    commands = ["query", "explore", "parse", "inspect", "find", "list", "count"]
    for cmd in commands:
        sym_spell.create_dictionary_entry(cmd, 1)
    
    return sym_spell

def correct_with_symspell(query, sym_spell):
    suggestions = sym_spell.lookup(query, Verbosity.CLOSEST, max_edit_distance=2)
    return [(s.term, s.distance) for s in suggestions]
```

### 6. **Hunspell**
- **Opis**: Słownik ortograficzny z regułami morfologicznymi
- **Zastosowanie**: Profesjonalna korekta polskiego
- **Polski**: Wspiera polskie odmiany, gramatykę

```python
import hunspell

def setup_hunspell():
    # Wymaga polskiego słownika Hunspell
    hunspell_checker = hunspell.HunSpell('pl_PL.dic', 'pl_PL.aff')
    return hunspell_checker

def suggest_with_hunspell(word, hunspell_checker):
    if not hunspell_checker.spell(word):
        suggestions = hunspell_checker.suggest(word)
        return suggestions[:5]  # Top 5 sugestii
    return [word]  # Słowo poprawne
```

### 7. **BERT/Transformery**
- **Opis**: Kontekstowe korekty bazujące na modelach językowych
- **Zastosowanie**: Najbardziej zaawansowana korekta
- **Polski**: Modele BERT dla języka polskiego

```python
from transformers import pipeline

def setup_bert_corrector():
    # Model BERT dla języka polskiego
    corrector = pipeline("fill-mask", model="allegro/herbert-base-cased")
    return corrector

def contextual_correction(query, corrector):
    # Maskowanie potencjalnych literówek
    words = query.split()
    corrected_words = []
    
    for word in words:
        # Sprawdzenie czy słowo wymaga korekty
        if len(word) > 3:  # Tylko słowa dłuższe niż 3 litery
            masked = f"{word[:2]}<mask>{word[3:]}"
            suggestions = corrector(masked)
            if suggestions:
                corrected_words.append(suggestions[0]['token_str'])
            else:
                corrected_words.append(word)
        else:
            corrected_words.append(word)
    
    return " ".join(corrected_words)
```

## 🎯 Implementacja dla NLP3

### 🏗️ Architektura korekty w NLP3

```python
class NLP3SpellChecker:
    def __init__(self):
        self.levenshtein_suggester = suggest_command
        self.ngram_suggester = suggest_ngrams
        self.symspell = setup_symspell()
        
        # Słownik komend NLP3
        self.commands = [
            "query", "explore", "parse", "inspect", 
            "find", "list", "count", "show", "search"
        ]
        
        # Słownik polskich słów kluczowych
        self.keywords = [
            "znajdź", "wszystkie", "pliki", "katalogu", 
            "pokaż", "moduły", "zmodyfikowane", "tygodniu"
        ]
    
    def correct_query(self, query):
        words = query.split()
        corrected_words = []
        
        for word in words:
            corrected = self.correct_word(word)
            corrected_words.append(corrected)
        
        return " ".join(corrected_words)
    
    def correct_word(self, word):
        # 1. Sprawdzenie czy słowo jest poprawne
        if word.lower() in self.commands or word.lower() in self.keywords:
            return word
        
        # 2. Sugestie Levenshtein
        lev_suggestions = self.levenshtein_suggester(word, self.commands + self.keywords)
        if lev_suggestions and lev_suggestions[0][1] <= 1:
            return lev_suggestions[0][0]
        
        # 3. Sugestie SymSpell
        sym_suggestions = correct_with_symspell(word, self.symspell)
        if sym_suggestions and sym_suggestions[0][1] <= 2:
            return sym_suggestions[0][0]
        
        # 4. N-gramy dla dużych literówek
        ngram_suggestions = self.ngram_suggester(word, self.commands + self.keywords)
        if ngram_suggestions and ngram_suggestions[0][1] >= 0.7:
            return ngram_suggestions[0][0]
        
        return word  # Brak sugestii
```

### 📊 Przykłady użycia

```python
# Inicjalizacja korektora
spell_checker = NLP3SpellChecker()

# Przykłady literówek
examples = [
    "znajdz pliki .py",           # "znajdź"
    "explore ./src --dpth 2",     # "depth"
    "quer status https://...",    # "query"
    "pars znajdz pliki",          # "parse"
    "inspekt ./docs"              # "inspect"
]

for example in examples:
    corrected = spell_checker.correct_query(example)
    print(f"ORYGINAŁ: {example}")
    print(f"KOREKTA:  {corrected}")
    print()
```

## 📈 Wydajność i optymalizacja

### 🚀 Optymalizacje dla NLP3

1. **Cache'owanie sugestii**
   - Pamięć podręczna dla częstych zapytań
   - TTL dla cache'a

2. **Wstępne filtrowanie**
   - Długość słowa > 2
   - Tylko słowa nieznajome

3. **Priorytety algorytmów**
   - Levenshtein dla małych literówek
   - N-gramy dla dużych literówek
   - SymSpell dla szybkości

4. **Kontekstowe dopasowanie**
   - Analiza całego zapytania
   - Dopasowanie do wzorców

## 🎯 Rekomendacje dla NLP3

### 🥇 Najlepsze algorytmy dla polskiego:

1. **Levenshtein** - Podstawowy, szybki
2. **Damerau-Levenshtein** - Z transpozycją
3. **N-gramy** - Dla dużych błędów
4. **SymSpell** - Produkcja, szybkość
5. **BERT** - Najlepsza jakość (opcjonalnie)

### 🔧 Implementacja:

```python
# Prosta implementacja dla NLP3
from Levenshtein import distance as lev_distance
from collections import defaultdict

class SimpleSpellChecker:
    def __init__(self):
        self.commands = ["query", "explore", "parse", "inspect"]
        self.keywords = ["znajdź", "wszystkie", "pliki", "pokaż"]
        self.vocabulary = self.commands + self.keywords
        self.cache = defaultdict(list)
    
    def suggest(self, word, max_distance=2):
        if word in self.cache:
            return self.cache[word]
        
        suggestions = []
        for vocab_word in self.vocabulary:
            dist = lev_distance(word.lower(), vocab_word.lower())
            if 0 < dist <= max_distance:
                suggestions.append((vocab_word, dist))
        
        suggestions.sort(key=lambda x: x[1])
        self.cache[word] = suggestions[:3]  # Top 3
        return suggestions
```

**🚀 Ta implementacja jest idealna dla NLP3 - szybka, prosta i efektywna!**
