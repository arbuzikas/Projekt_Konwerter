import sys
import os
import json
import yaml  # Import biblioteki do obsługi YAML (zainstalowanej w Task 0)

# FUNKCJE DLA FORMATU JSON (Task 2 & Task 3)


def load_json(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Błąd składni w pliku JSON: {e}")
    except Exception as e:
        raise IOError(f"Nie można otworzyć pliku: {e}")

def save_json(data, filepath):
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Zapisano plik: {filepath}")
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku JSON: {e}")

# FUNKCJE DLA FORMATU YAML (Task 4 & Task 5)
def load_yaml(filepath):
    """Task 4: Wczytywanie z pliku YAML i weryfikacja poprawności składni"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except yaml.YAMLError as e:
        raise ValueError(f"Błąd składni w pliku YAML: {e}")
    except Exception as e:
        raise IOError(f"Nie można otworzyć pliku: {e}")

def save_yaml(data, filepath):
    """Task 5: Zapis danych do pliku w formacie YAML"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            yaml.safe_dump(data, f, allow_unicode=True, default_flow_style=False)
        print(f"Zapisano plik: {filepath}")
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku YAML: {e}")

# GŁOWNA LOGIKA KONWERSJI
def convert_files(input_path, output_path):
    if not os.path.exists(input_path):
        print(f"Błąd: Plik wejściowy '{input_path}' nie istnieje!")
        return

    ext_in = os.path.splitext(input_path)[1].lower()
    ext_out = os.path.splitext(output_path)[1].lower()

    try:
        # Rozbudowane wczytywanie (JSON / YAML) (Task 2 & Task 4)
        if ext_in == '.json':
            data = load_json(input_path)
        elif ext_in in ['.yml', '.yaml']:
            data = load_yaml(input_path)
        else:
            print(f"Format wejściowy {ext_in} nie jest obsługiwany.")
            return

        # Rozbudowany zapis (JSON / YAML) (Task 3 & Task 5)
        if ext_out == '.json':
            save_json(data, output_path)
        elif ext_out in ['.yml', '.yaml']:
            save_yaml(data, output_path)
        else:
            print(f"Format wyjściowy {ext_out} nie jest obsługiwany.")
            return

    except Exception as e:
        print(f"Wystąpił błąd podczas konwersji: {e}")

# PUNKT WEJŚCIA - PARSOWANIE ARGUMENTÓW (Task 1)
if __name__ == '__main__':
    if len(sys.argv) > 1:
        if len(sys.argv) == 3:
            path1 = sys.argv[1]
            path2 = sys.argv[2]
            convert_files(path1, path2)
        else:
            print("Błąd! Prawidłowe użycie: program.exe pathFile1.x pathFile2.y")
    else:
        print("Uruchomiono program bez argumentów. (Tu w przyszłości pojawi się UI)")