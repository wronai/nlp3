#!/usr/bin/env python3
"""
NLP3 Examples Runner

Uruchamia 30 przykładowych komend NLP3 do demonstracji możliwości.
"""

import subprocess
import sys
import time
from pathlib import Path

def run_command(cmd, description):
    """Uruchom komendę i wyświetl wynik"""
    print(f"\n{'='*60}")
    print(f"🔍 {description}")
    print(f"📋 Komenda: {cmd}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(
            cmd, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=30
        )
        
        if result.stdout:
            print(result.stdout)
        
        if result.stderr and result.returncode != 0:
            print(f"❌ Błąd: {result.stderr}")
        
        return result.returncode == 0
        
    except subprocess.TimeoutExpired:
        print("⏰ Timeout - komenda trwała zbyt długo")
        return False
    except Exception as e:
        print(f"❌ Błąd: {e}")
        return False

def main():
    """Główna funkcja uruchamiająca przykłady"""
    print("🚀 NLP3 - Universal Context Navigator")
    print("📋 Uruchamianie 30 przykładowych komend...")
    
    examples = [
        # 📁 System plików (10 przykładów)
        ("nlp3 query \"znajdź pliki .py\" ../src", "Podstawowe wyszukiwanie plików Python"),
        ("nlp3 query \"pliki większe niż 10KB\" ../docs", "Filtrowanie po rozmiarze"),
        ("nlp3 query \"pliki mniejsze niż 1KB\" ../src", "Pliki mniejsze niż 1KB"),
        ("nlp3 query \"pliki zmodyfikowane w ostatnim tygodniu\" ../src", "Filtrowanie po dacie"),
        ("nlp3 query \"pliki z nazwą config\" ../src", "Filtrowanie po nazwie"),
        ("nlp3 query \"pliki zawierające test\" ../tests", "Pliki zawierające 'test'"),
        ("nlp3 explore ../src --depth 2 --format tree", "Eksploracja w formacie drzewa"),
        ("nlp3 explore ../docs --depth 2 --format table", "Eksploracja w formacie tabeli"),
        ("nlp3 inspect ../src --depth 2", "Inspekcja katalogu"),
        ("nlp3 parse \"znajdź pliki python większe niż 5KB\"", "Analiza zapytania NLP"),
        
        # 🌐 HTML i dokumenty (5 przykładów)
        ("nlp3 query \"znajdź tag h1\" ../docs/index.html", "Nawigacja po HTML - nagłówki"),
        ("nlp3 query \"znajdź class navigation\" ../docs/index.html", "Elementy z klasą CSS"),
        ("nlp3 query \"znajdź id main-content\" ../docs/index.html", "Elementy z ID"),
        ("nlp3 query \"znajdź tag a\" ../docs/index.html", "Wyszukiwanie linków"),
        ("nlp3 inspect ../docs/index.html --depth 2", "Inspekcja pliku HTML"),
        
        # 🚀 REST API (5 przykładów)
        ("nlp3 query \"znajdź status\" https://httpbin.org/status/200", "Status HTTP 200"),
        ("nlp3 query \"znajdź data\" https://httpbin.org/json", "Dane JSON z API"),
        ("nlp3 query \"znajdź headers\" https://httpbin.org/json", "Nagłówki odpowiedzi"),
        ("nlp3 query \"znajdź url\" https://httpbin.org/json", "URL odpowiedzi"),
        ("nlp3 inspect https://httpbin.org/json --depth 2", "Inspekcja odpowiedzi API"),
        
        # 📄 Formaty wyjściowe (5 przykładów)
        ("nlp3 query \"znajdź pliki .py\" ../src --format json", "Format JSON"),
        ("nlp3 query \"znajdź pliki .py\" ../src --format yaml", "Format YAML"),
        ("nlp3 query \"znajdź pliki .py\" ../src --format csv", "Format CSV"),
        ("nlp3 query \"znajdź pliki .py\" ../src --format markdown", "Format Markdown"),
        ("nlp3 query \"znajdź pliki .py\" ../src --format xml", "Format XML"),
        
        # 🎯 Praktyczne scenariusze (5 przykładów)
        ("nlp3 query \"znajdź __init__.py\" ../src", "Analiza projektu Python - moduły"),
        ("nlp3 query \"znajdź readme\" .. --preload", "Pliki dokumentacji"),
        ("nlp3 query \"znajdź config\" ../src --preload", "Pliki konfiguracyjne"),
        ("nlp3 query \"znajdź tag code\" ../docs/index.html", "Przykłady kodu w dokumentacji"),
        ("nlp3 query \"znajdź tag table\" ../docs/index.html", "Tabele w dokumentacji"),
    ]
    
    success_count = 0
    total_count = len(examples)
    
    start_time = time.time()
    
    for i, (cmd, description) in enumerate(examples, 1):
        print(f"\n📍 Przykład {i}/{total_count}")
        
        if run_command(cmd, description):
            success_count += 1
            print("✅ Sukces")
        else:
            print("❌ Błąd")
        
        # Mała przerwa między komendami
        time.sleep(0.5)
        
        # Opcjonalnie: zapytaj czy kontynuować (tylko w trybie interaktywnym)
        if i % 10 == 0 and sys.stdin.isatty():
            try:
                response = input(f"\n⏸️  Kontynuować? (Enter/N, aby zatrzymać): ")
                if response.lower() == 'n':
                    break
            except (EOFError, KeyboardInterrupt):
                print("\n⏹️  Zatrzymano przez użytkownika")
                break
    
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"\n{'='*60}")
    print(f"📊 Podsumowanie")
    print(f"{'='*60}")
    print(f"✅ Pomyślne komendy: {success_count}/{total_count}")
    print(f"❌ Błędne komendy: {total_count - success_count}/{total_count}")
    print(f"⏱️  Czas wykonania: {duration:.2f} sekund")
    print(f"🚀 NLP3 - Universal Context Navigator")
    
    if success_count == total_count:
        print("🎉 Wszystkie przykłady zadziałały poprawnie!")
    elif success_count >= total_count * 0.8:
        print("👍 Większość przykładów zadziałała poprawnie!")
    else:
        print("⚠️  Wiele przykładów nie zadziałało - sprawdź konfigurację")
    
    return success_count == total_count

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
