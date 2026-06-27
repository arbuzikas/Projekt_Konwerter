import sys
import os
import json

def load_json(filepath):
    """Task 2: Wczytywanie z pliku JSON i weryfikacja poprawności składni"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Błąd składni w pliku JSON: {e}")
    except Exception as e:
        raise IOError(f"Nie można otworzyć pliku: {e}")

def save_json(data, filepath):
    """Task 3: Zapis danych do pliku w formacie JSON"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Zapisano plik: {filepath}")
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku JSON: {e}")

# GLOWNA LOGIKA KONWERSJI
def convert_files(input_path, output_path):
    if not os.path.exists(input_path):
        print(f"Błąd: Plik wejściowy '{input_path}' nie istnieje!")
        return

    ext_in = os.path.splitext(input_path)[1].lower()
    ext_out = os.path.splitext(output_path)[1].lower()

    #obslugujemy .json
    try:
        if ext_in == '.json':
            data = load_json(input_path)
        else:
            print(f"Format wejściowy {ext_in} nie jest jeszcze obsługiwany.")
            return

        if ext_out == '.json':
            save_json(data, output_path)
        else:
            print(f"Format wyjściowy {ext_out} nie jest jeszcze obsługiwany.")
            return

    except Exception as e:
        print(f"Wystąpił błąd podczas konwersji: {e}")

# PUNKT WEJŚCIA - PARSOWANIE ARGUMENTÓW (Task 1)
if __name__ == '__main__':
    # Sprawdzamy czy użytkownik podał odpowiednią ilość argumentów (Task 1)
    # sys.argv[1] to pathFile1, sys.argv[2] to pathFile2
    if len(sys.argv) > 1:
        if len(sys.argv) == 3:
            path1 = sys.argv[1]
            path2 = sys.argv[2]
            convert_files(path1, path2)
        else:
            print("Błąd! Prawidłowe użycie: program.exe pathFile1.x pathFile2.y")
    else:
        # Miejsce na UI, które dodamy w Task 8
        print("Uruchomiono program bez argumentów. (Tu w przyszłości pojawi się UI)")