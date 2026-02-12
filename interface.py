import json
import webbrowser
from morse_code import MorseCode
import sys
from pathlib import Path
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLineEdit,
                               QHBoxLayout, QStyle, QMessageBox)

BASE_DIR = Path(__file__).resolve().parent

# Function to create app and main window instance and execute app
def run_app():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()

# Function to open wikipedia page for Morse code
def open_morse_wiki_page():
    webbrowser.open('https://en.wikipedia.org/wiki/Morse_code')

class MainWindow(QMainWindow):

    label: QLabel  # <-- class-level type hint (no assignment here)
    user_input: QLineEdit # <-- class-level type hint (no assignment here)
    convert_button: QPushButton # <-- class-level type hint (no assignment here)
    reset_button: QPushButton # <-- class-level type hint (no assignment here)
    converted_code: QLineEdit # <-- class-level type hint (no assignment here)
    help_btn: QPushButton # <-- class-level type hint (no assignment here)

    def __init__(self):
        super().__init__()
        self.app_window_color = '#1E1E1E' #App window background color
        self.setWindowTitle("Morse Code Converter")
        self.vert_layout = QVBoxLayout()
        self.hor_layout = QHBoxLayout()
        self.create_app_widgets()
        self.app_window()
        self.app_window_styling()
        try:
            self.morse_code_ins = MorseCode() # <-- Invoke Morse Code class instance
        except (FileNotFoundError,json.JSONDecodeError, ValueError, TypeError) as e:
            self.morse_code_ins = None
            self.convert_button.setEnabled(False)
            self.converted_code.setText("Morse file failed to load.")
            QMessageBox.critical(self,"Error",f"Morse file failed to load. - {e}")

    def create_app_widgets(self) -> None:

        # Define label for app
        self.label = QLabel()
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setPixmap(QPixmap(str(BASE_DIR / "static" / "app_image.png")).scaled(350,80))

        # Define Line Edit for app
        self.user_input = QLineEdit()
        self.user_input.setMaxLength(50)
        self.user_input.setPlaceholderText("Enter your text here!")

        # Define Read only field for app
        self.converted_code = QLineEdit()
        self.converted_code.setPlaceholderText("Converted morse code")
        self.converted_code.setReadOnly(True)

        # Define Convert Button for app
        self.convert_button = QPushButton("Convert!")
        self.convert_button.setFixedSize(90,40)
        self.convert_button.clicked.connect(self.get_morse_code)

        # Define Reset Button for app
        self.reset_button = QPushButton("Reset")
        self.reset_button.setFixedSize(90,40)
        self.reset_button.clicked.connect(self.reset_fields)

        # Define help icon for morse code wikipedia url
        self.help_btn = QPushButton()
        self.help_btn.setToolTip("Morse code?")
        self.help_btn.setIcon(self.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxQuestion))
        self.help_btn.setFixedSize(QSize(25, 25))
        self.help_btn.clicked.connect(open_morse_wiki_page)

    def app_window(self) -> None:
        # Widget list for vertical layout
        vert_widgets = [
            self.label,
            self.user_input,
            self.converted_code,
        ]
        # Widget list for horizontal layout
        hor_widgets = [
            self.convert_button,
            self.reset_button,
            self.help_btn
        ]

        for widget in vert_widgets:    # Loop widget list to add to vertical layout
            self.vert_layout.addWidget(widget)
        for widget in hor_widgets:      # Loop widget list to add to horizontal layout
            self.hor_layout.addWidget(widget)

        # Create main widget object and add horizontal layout to vertical layout
        main_widget = QWidget()
        self.vert_layout.addLayout(self.hor_layout)
        main_widget.setLayout(self.vert_layout)
        self.setCentralWidget(main_widget)

    def app_window_styling(self) -> None:
        self.resize(400, 200)
        self.setStyleSheet(f"background-color: {self.app_window_color};")

    def get_morse_code(self) -> None:
        if self.morse_code_ins is None:
            return
        user_input = self.user_input.text()
        morse_code = self.morse_code_ins.convert_str_to_morse_code(user_input)
        self.converted_code.setText(morse_code)

    def reset_fields(self) -> None:
        self.user_input.clear()
        self.converted_code.clear()

