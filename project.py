import sys
import os
import json
import yaml
import xml.etree.ElementTree as ET  # Wbudowana biblioteka do obsługi XML (Task 6)
from xml.dom import minidom  # Służy do ładnego formatowania wcięć w XML (Task 7)

# ==========================================
# FUNKCJE DLA FORMATU JSON (Task 2 & Task 3)
# ==========================================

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

# ==========================================
# FUNKCJE DLA FORMATU YAML (Task 4 & Task 5)
# ==========================================

def load_yaml(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except yaml.YAMLError as e:
        raise ValueError(f"Błąd składni w pliku YAML: {e}")
    except Exception as e:
        raise IOError(f"Nie można otworzyć pliku: {e}")

def save_yaml(data, filepath):
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            yaml.safe_dump(data, f, allow_unicode=True, default_flow_style=False)
        print(f"Zapisano plik: {filepath}")
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku YAML: {e}")

# ==========================================
# FUNKCJE DLA FORMATU XML (Task 6 & Task 7)
# ==========================================

def xml_element_to_dict(element):
    """Funkcja pomocnicza zamieniająca strukturę XML na słownik Pythona"""
    if len(element) == 0:
        return element.text
    d = {}
    for child in element:
        child_data = xml_element_to_dict(child)
        if child.tag in d:
            if not isinstance(d[child.tag], list):
                d[child.tag] = [d[child.tag]]
            d[child.tag].append(child_data)
        else:
            d[child.tag] = child_data
    return d

def dict_to_xml_element(tag, d):
    """Funkcja pomocnicza zamieniająca słownik Pythona na strukturę XML"""
    elem = ET.Element(tag)
    if isinstance(d, dict):
        for key, val in d.items():
            child = dict_to_xml_element(key, val)
            elem.append(child)
    elif isinstance(d, list):
        for item in d:
            child = dict_to_xml_element('item', item)
            elem.append(child)
    else:
        elem.text = str(d)
    return elem

def load_xml(filepath):
    """Task 6: Wczytywanie z pliku XML i weryfikacja poprawności składni"""
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        return {root.tag: xml_element_to_dict(root)}
    except ET.ParseError as e:
        raise ValueError(f"Błąd składni w pliku XML: {e}")
    except Exception as e:
        raise IOError(f"Nie można otworzyć pliku: {e}")

def save_xml(data, filepath):
    """Task 7: Zapis danych do pliku w formacie XML"""
    try:
        # Ustalamy główny znacznik (root tag) pliku XML
        root_key = list(data.keys())[0] if data else "root"
        root_elem = dict_to_xml_element(root_key, data[root_key])
        
        # Ładne formatowanie dokumentu XML
        xml_str = ET.tostring(root_elem, encoding='utf-8')
        parsed_str = minidom.parseString(xml_str).toprettyxml(indent="  ")
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(parsed_str)
        print(f"Zapisano plik: {filepath}")
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku XML: {e}")

# ==========================================
# GŁÓWNA LOGIKA KONWERSJI
# ==========================================

def convert_files(input_path, output_path):
    if not os.path.exists(input_path):
        print(f"Błąd: Plik wejściowy '{input_path}' nie istnieje!")
        return

    ext_in = os.path.splitext(input_path)[1].lower()
    ext_out = os.path.splitext(output_path)[1].lower()

    try:
        # Wczytywanie danych (JSON / YAML / XML)
        if ext_in == '.json':
            data = load_json(input_path)
        elif ext_in in ['.yml', '.yaml']:
            data = load_yaml(input_path)
        elif ext_in == '.xml':
            data = load_xml(input_path)
        else:
            print(f"Format wejściowy {ext_in} nie jest obsługiwany.")
            return

        # Zapisywanie danych (JSON / YAML / XML)
        if ext_out == '.json':
            save_json(data, output_path)
        elif ext_out in ['.yml', '.yaml']:
            save_yaml(data, output_path)
        elif ext_out == '.xml':
            save_xml(data, output_path)
        else:
            print(f"Format wyjściowy {ext_out} nie jest obsługiwany.")
            return

    except Exception as e:
        print(f"Wystąpił błąd podczas konwersji: {e}")

# ==========================================
# PUNKT WEJŚCIA - PARSOWANIE ARGUMENTÓW (Task 1)
# ==========================================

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