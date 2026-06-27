import sys
import os
import json
import yaml
import xml.etree.ElementTree as ET
from xml.dom import minidom
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QHBoxLayout, QWidget, QFileDialog, QLabel, QTextEdit
from PyQt5.QtCore import QThread, pyqtSignal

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
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku YAML: {e}")

# ==========================================
# FUNKCJE DLA FORMATU XML (Task 6 & Task 7)
# ==========================================

def xml_element_to_dict(element):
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
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        return {root.tag: xml_element_to_dict(root)}
    except ET.ParseError as e:
        raise ValueError(f"Błąd składni w pliku XML: {e}")
    except Exception as e:
        raise IOError(f"Nie można otworzyć pliku: {e}")

def save_xml(data, filepath):
    try:
        root_key = list(data.keys())[0] if data else "root"
        root_elem = dict_to_xml_element(root_key, data[root_key])
        xml_str = ET.tostring(root_elem, encoding='utf-8')
        parsed_str = minidom.parseString(xml_str).toprettyxml(indent="  ")
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(parsed_str)
    except Exception as e:
        raise IOError(f"Błąd zapisu pliku XML: {e}")

# ==========================================
# LOGIKA STEROWANIA KONWERSJĄ
# ==========================================

def convert_files(input_path, output_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Plik wejściowy nie istnieje: {input_path}")

    ext_in = os.path.splitext(input_path)[1].lower()
    ext_out = os.path.splitext(output_path)[1].lower()

    if ext_in == '.json':
        data = load_json(input_path)
    elif ext_in in ['.yml', '.yaml']:
        data = load_yaml(input_path)
    elif ext_in == '.xml':
        data = load_xml(input_path)
    else:
        raise ValueError(f"Nieobsługiwany format wejściowy: {ext_in}")

    if ext_out == '.json':
        save_json(data, output_path)
    elif ext_out in ['.yml', '.yaml']:
        save_yaml(data, output_path)
    elif ext_out == '.xml':
        save_xml(data, output_path)
    else:
        raise ValueError(f"Nieobsługiwany format wyjściowy: {ext_out}")

# ==========================================
# ASYNCHRONICZNE UI (Task 8 & Task 9)
# ==========================================

class ConversionThread(QThread):
    """Task 9: Osoby wątek do asynchronicznej konwersji plików"""
    finished_signal = pyqtSignal(bool, str)

    def __init__(self, in_path, out_path):
        super().__init__()
        self.in_path = in_path
        self.out_path = out_path

    def run(self):
        try:
            convert_files(self.in_path, self.out_path)
            self.finished_signal.emit(True, f"Sukces! Skonwertowano plik do:\n{self.out_path}")
        except Exception as e:
            self.finished_signal.emit(False, f"Wystąpił błąd:\n{str(e)}")

class ConverterApp(QMainWindow):
    """Task 8: Główne okno graficzne aplikacji"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konwerter Danych (JSON/YAML/XML)")
        self.setGeometry(300, 300, 550, 300)
        self.input_file = ""
        self.output_file = ""
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.label_in = QLabel("Nie wybrano pliku wejściowego")
        btn_in = QPushButton("Wybierz plik źródłowy")
        btn_in.clicked.connect(self.select_input)

        self.label_out = QLabel("Nie wybrano miejsca zapisu")
        btn_out = QPushButton("Wybierz docelowy format i miejsce")
        btn_out.clicked.connect(self.select_output)

        self.btn_convert = QPushButton("Rozpocznij Konwersję")
        self.btn_convert.clicked.connect(self.start_conversion)
        self.btn_convert.setEnabled(False)

        self.status_log = QTextEdit()
        self.status_log.setReadOnly(True)
        self.status_log.setPlaceholderText("Status operacji...")

        h_box1 = QHBoxLayout()
        h_box1.addWidget(self.label_in, stretch=3)
        h_box1.addWidget(btn_in, stretch=1)

        h_box2 = QHBoxLayout()
        h_box2.addWidget(self.label_out, stretch=3)
        h_box2.addWidget(btn_out, stretch=1)

        layout.addLayout(h_box1)
        layout.addLayout(h_box2)
        layout.addWidget(self.btn_convert)
        layout.addWidget(self.status_log)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def select_input(self):
        file_filter = "Obsługiwane formaty (*.json *.yml *.yaml *.xml);;JSON (*.json);;YAML (*.yml *.yaml);;XML (*.xml)"
        self.input_file, _ = QFileDialog.getOpenFileName(self, "Otwórz plik", "", file_filter)
        if self.input_file:
            self.label_in.setText(os.path.basename(self.input_file))
            self.check_ready()

    def select_output(self):
        file_filter = "JSON (*.json);;YAML (*.yml);;XML (*.xml)"
        self.output_file, _ = QFileDialog.getSaveFileName(self, "Zapisz jako", "", file_filter)
        if self.output_file:
            self.label_out.setText(os.path.basename(self.output_file))
            self.check_ready()

    def check_ready(self):
        if self.input_file and self.output_file:
            self.btn_convert.setEnabled(True)

    def start_conversion(self):
        self.status_log.append("Konwertowanie w tle (asynchronicznie)...")
        self.btn_convert.setEnabled(False)
        
        # Uruchomienie Task 9
        self.thread = ConversionThread(self.input_file, self.output_file)
        self.thread.finished_signal.connect(self.on_conversion_finished)
        self.thread.start()

    def on_conversion_finished(self, success, message):
        self.status_log.append(message)
        self.btn_convert.setEnabled(True)

# ==========================================
# URUCHOMIENIE (CLI lub GUI)
# ==========================================

if __name__ == '__main__':
    # Jeśli podano argumenty w terminalu -> uruchom CLI (Task 1)
    if len(sys.argv) > 1:
        if len(sys.argv) == 3:
            path1 = sys.argv[1]
            path2 = sys.argv[2]
            try:
                convert_files(path1, path2)
                print("Konwersja zakończona sukcesem.")
            except Exception as e:
                print(f"Błąd: {e}")
        else:
            print("Błąd! Prawidłowe użycie: program.exe pathFile1.x pathFile2.y")
    else:
        # Brak argumentów -> Uruchom interfejs okienkowy UI (Task 8)
        app = QApplication(sys.argv)
        window = ConverterApp()
        window.show()
        sys.exit(app.exec_())