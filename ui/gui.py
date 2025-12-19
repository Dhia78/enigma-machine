import sys
from typing import Optional
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QComboBox, QMessageBox,
    QGridLayout, QStackedWidget, QFrame, QScrollArea
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from src.enigma_machine import EnigmaMachine
from src.rotor import Rotor
class EnigmaGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.machine: Optional[EnigmaMachine] = None
        self.saved_config = None
        self.plugboard_pairs = {}
        self.alphabet = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        
        self.setWindowTitle("Enigma")
        self.setMinimumSize(900, 600)
        self.resize(1000, 700)
        
        self.apply_stylesheet()
        self.setup_ui()
        
    def setup_ui(self):
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        self.stacked_widget.addWidget(self.create_menu_screen())
        self.stacked_widget.addWidget(self.create_config_screen())
        self.stacked_widget.addWidget(self.create_encode_screen())
        
        self.stacked_widget.setCurrentIndex(0)

    def create_card(self):
        card = QFrame()
        card.setObjectName("Card")
        return card

    def create_menu_screen(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        card = self.create_card()
        card.setFixedWidth(450)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(40, 50, 40, 50)
        card_layout.setSpacing(20)

        title = QLabel("ENIGMA")
        title.setStyleSheet("font-size: 48px; font-weight: 900; letter-spacing: 5px; color: #00D1FF;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(title)
        
        subtitle = QLabel("Military encryption machine")
        subtitle.setStyleSheet("font-size: 12px; color: #888; letter-spacing: 2px;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(subtitle)
        
        card_layout.addSpacing(30)
        
        btn_config = QPushButton("Configuration")
        btn_config.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        card_layout.addWidget(btn_config)
        
        btn_encode = QPushButton("Encoding interface")
        btn_encode.setProperty("class", "primary")
        btn_encode.clicked.connect(self.go_to_encode)
        card_layout.addWidget(btn_encode)
        
        btn_exit = QPushButton("Quit Application")
        btn_exit.setObjectName("btn_exit")
        btn_exit.clicked.connect(self.close)
        card_layout.addWidget(btn_exit)
        
        layout.addWidget(card)
        return widget

    def create_config_screen(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(50, 50, 50, 50)
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #09090B;
            }
            QScrollBar:vertical {
                background-color: #09090B;
                border: 1px solid #27272A;
                border-radius: 6px;
                width: 12px;
            }
            QScrollBar::handle:vertical {
                background-color: #3F3F46;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #52525B;
            }
        """)
        
        card = self.create_card()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(30, 30, 30, 30)
        
        title = QLabel("ROTOR CONFIGURATION")
        title.setObjectName("SectionTitle")
        card_layout.addWidget(title)

        grid = QGridLayout()
        grid.setVerticalSpacing(20)
        grid.setHorizontalSpacing(30)
        
        grid.addWidget(QLabel("ROTOR TYPES"), 0, 1)
        grid.addWidget(QLabel("GROUND SETTINGS (A-Z)"), 0, 2)
        grid.addWidget(QLabel("RING SETTINGS (A-Z)"), 0, 3)

        self.config_rotors = []
        self.config_positions = []
        self.config_rings = []

        rotor_names = list(Rotor.WIRINGS.keys())
        
        for i in range(3):
            grid.addWidget(QLabel(f"LOCATION {1+i}"), i+1, 0)
            
            combo = QComboBox()
            combo.addItems(rotor_names)
            combo.setCurrentIndex(i)
            self.config_rotors.append(combo)
            grid.addWidget(combo, i+1, 1)
            
            pos_combo = QComboBox()
            pos_combo.addItems(self.alphabet)
            self.config_positions.append(pos_combo)
            grid.addWidget(pos_combo, i+1, 2)
            
            ring_combo = QComboBox()
            ring_combo.addItems(self.alphabet)
            self.config_rings.append(ring_combo)
            grid.addWidget(ring_combo, i+1, 3)

        card_layout.addLayout(grid)
        card_layout.addSpacing(20)
        
        reflector_layout = QHBoxLayout()
        reflector_layout.addWidget(QLabel("REFLECTOR TYPE:"))
        self.config_reflector = QComboBox()
        self.config_reflector.addItems(["B", "C"])
        reflector_layout.addWidget(self.config_reflector)
        reflector_layout.addStretch()
        card_layout.addLayout(reflector_layout)
        
        card_layout.addSpacing(30)
        
        plugboard_label = QLabel("PLUGBOARD CONNECTIONS")
        plugboard_label.setObjectName("SectionTitle")
        card_layout.addWidget(plugboard_label)
        
        plugboard_layout = QHBoxLayout()
        plugboard_layout.setSpacing(10)
        
        self.plugboard_combo1 = QComboBox()
        self.plugboard_combo1.addItems(self.alphabet)
        plugboard_layout.addWidget(self.plugboard_combo1)
        
        plugboard_layout.addWidget(QLabel("<->"))
        
        self.plugboard_combo2 = QComboBox()
        self.plugboard_combo2.addItems(self.alphabet)
        self.plugboard_combo2.setCurrentIndex(1)
        plugboard_layout.addWidget(self.plugboard_combo2)
        
        btn_add_pair = QPushButton("Add Pair")
        btn_add_pair.setMinimumHeight(35)
        btn_add_pair.clicked.connect(self.add_plugboard_pair)
        plugboard_layout.addWidget(btn_add_pair)
        
        plugboard_layout.addStretch()
        card_layout.addLayout(plugboard_layout)
        
        self.plugboard_list = QTextEdit()
        self.plugboard_list.setMaximumHeight(80)
        self.plugboard_list.setReadOnly(True)
        self.plugboard_list.setObjectName("OutputField")
        card_layout.addWidget(self.plugboard_list)
        
        btn_clear_plugboard = QPushButton("Clear Plugboard")
        btn_clear_plugboard.setMinimumHeight(35)
        btn_clear_plugboard.clicked.connect(self.clear_plugboard)
        card_layout.addWidget(btn_clear_plugboard)
        
        card_layout.addSpacing(20)
        card_layout.addStretch()
        
        btn_save = QPushButton("Save Configuration")
        btn_save.setProperty("class", "primary")
        btn_save.clicked.connect(self.apply_config_and_return)
        card_layout.addWidget(btn_save)
        
        btn_back = QPushButton("Cancel")
        btn_back.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        card_layout.addWidget(btn_back)
        
        scroll_area.setWidget(card)
        layout.addWidget(scroll_area)
        return widget

    def create_encode_screen(self):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(30)

        left_card = self.create_card()
        left_layout = QVBoxLayout(left_card)
        
        left_layout.addWidget(QLabel("INPUT"))
        self.encode_input = QTextEdit()
        self.encode_input.setPlaceholderText("Enter message to encode (A-Z only)")
        self.encode_input.textChanged.connect(self.filter_input)
        left_layout.addWidget(self.encode_input)
        
        encode_btn = QPushButton("Encode input")
        encode_btn.setMinimumHeight(45)
        encode_btn.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        encode_btn.setProperty("class", "primary")
        encode_btn.clicked.connect(self.encode_current_message)
        left_layout.addWidget(encode_btn)
        
        left_layout.addWidget(QLabel("OUTPUT"))
        self.encode_output = QTextEdit()
        self.encode_output.setReadOnly(True)
        self.encode_output.setObjectName("OutputField")
        left_layout.addWidget(self.encode_output)
        
        btn_row = QHBoxLayout()
        btn_copy = QPushButton("Copy Output")
        btn_copy.clicked.connect(self.copy_encoded)
        btn_menu = QPushButton("Menu")
        btn_menu.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        btn_row.addWidget(btn_menu)
        btn_row.addWidget(btn_copy)
        left_layout.addLayout(btn_row)

        right_card = self.create_card()
        right_card.setFixedWidth(300)
        right_layout = QVBoxLayout(right_card)
        
        right_layout.addWidget(QLabel("MACHINE STATUS"))
        self.status_display = QTextEdit()
        self.status_display.setReadOnly(True)
        self.status_display.setObjectName("OutputField")
        right_layout.addWidget(self.status_display)
        
        btn_row_right = QHBoxLayout()
        btn_row_right.setSpacing(8)
        
        btn_reset = QPushButton("Reset")
        btn_reset.setMinimumHeight(40)
        btn_reset.clicked.connect(self.reset_machine)
        btn_row_right.addWidget(btn_reset)
        
        btn_modify = QPushButton("Edit")
        btn_modify.setMinimumHeight(40)
        btn_modify.setProperty("class", "primary")
        btn_modify.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        btn_row_right.addWidget(btn_modify)
        
        right_layout.addLayout(btn_row_right)

        layout.addWidget(left_card, 2)
        layout.addWidget(right_card, 1)
        return widget

    def apply_stylesheet(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #09090B;
            }
            
            QWidget {
                color: #E4E4E7;
                font-family: 'Segoe UI', sans-serif;
            }
            
            #Card {
                background-color: #18181B;
                border: 1px solid #27272A;
                border-radius: 12px;
            }
            
            QLabel {
                font-size: 13px;
                font-weight: 600;
                color: #A1A1AA;
                margin-bottom: 4px;
            }
            
            #SectionTitle {
                font-size: 18px;
                color: #FFFFFF;
                font-weight: bold;
                margin-bottom: 15px;
            }
            
            QPushButton {
                background-color: #27272A;
                border: 1px solid #3F3F46;
                color: white;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 13px;
            }
            
            QPushButton:hover {
                background-color: #3F3F46;
            }
            
            QPushButton.primary {
                background-color: #00D1FF;
                color: #000000;
                border: none;
            }
            
            QPushButton.primary:hover {
                background-color: #00B8E6;
            }
            
            #btn_exit {
                color: #F87171;
                background-color: transparent;
                border: 1px solid #450a0a;
            }

            QTextEdit, QSpinBox, QComboBox {
                background-color: #09090B;
                border: 1px solid #27272A;
                border-radius: 6px;
                padding: 8px;
                color: #FFFFFF;
                font-family: 'Consolas', monospace;
            }
            
            QTextEdit:focus, QSpinBox:focus {
                border: 1px solid #00D1FF;
            }
            
            #OutputField {
                background-color: #121214;
                color: #00D1FF;
            }
            
            QComboBox::drop-down {
                border: none;
            }
        """)

    def add_plugboard_pair(self):
        char1 = self.plugboard_combo1.currentText()
        char2 = self.plugboard_combo2.currentText()
        
        try:
            if char1 == char2:
                QMessageBox.warning(self, "Error", "Cannot pair a letter with itself!")
                return
            
            if char1 in self.plugboard_pairs or char2 in self.plugboard_pairs:
                QMessageBox.warning(self, "Error", "One of these letters is already paired!")
                return
            
            if len(self.plugboard_pairs) >= 20:
                QMessageBox.warning(self, "Error", "Maximum 10 pairs allowed!")
                return
            
            self.plugboard_pairs[char1] = char2
            self.plugboard_pairs[char2] = char1
            self.update_plugboard_display()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
    
    def clear_plugboard(self):
        self.plugboard_pairs = {}
        self.update_plugboard_display()
    
    def update_plugboard_display(self):
        if not self.plugboard_pairs:
            self.plugboard_list.setText("(empty)")
            return
        
        pairs_text = ", ".join(f"{k}<->{v}" for k, v in sorted(self.plugboard_pairs.items()) if k < v)
        self.plugboard_list.setText(pairs_text)

    def apply_config_and_return(self):
        try:
            rotors = [combo.currentText() for combo in self.config_rotors]
            
            positions = [self.alphabet.index(combo.currentText()) for combo in self.config_positions]
            rings = [self.alphabet.index(combo.currentText()) for combo in self.config_rings]
            
            reflector = self.config_reflector.currentText()
            
            self.machine = EnigmaMachine(
                rotor_names=rotors,
                rotor_positions=positions,
                rotor_rings=rings,
                reflector_name=reflector
            )
            
            for char1, char2 in list(self.plugboard_pairs.items()):
                if char1 < char2:
                    self.machine.plugboard.add_connection(char1, char2)
            
            self.store_machine_config()
            QMessageBox.information(self, "Success", "Configuration applied!")
            self.stacked_widget.setCurrentIndex(0)
        except ValueError as e:
            QMessageBox.critical(self, "Error", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def go_to_encode(self):
        if not self.machine:
            QMessageBox.warning(self, "Error", "Please configure the machine first.")
            return
        self.update_status_display()
        self.stacked_widget.setCurrentIndex(2)
    
    def store_machine_config(self):
        if self.machine:
            config = self.machine.get_configuration()
            self.saved_config = {
                'rotors': config['rotors'],
                'positions': [int(ord(p) - ord('A')) for p in config['positions']],
                'rings': self.machine.ring_settings,
                'reflector': config['reflector'],
                'plugboard': dict(self.plugboard_pairs)
            }

    def reset_machine(self):
        if not self.machine:
            return
        
        try:
            self.machine = EnigmaMachine(
                rotor_names=self.saved_config['rotors'],
                rotor_positions=self.saved_config['positions'],
                rotor_rings=self.saved_config['rings'],
                reflector_name=self.saved_config['reflector']
            )
            
            for char1, char2 in list(self.saved_config.get('plugboard', {}).items()):
                if char1 < char2:
                    self.machine.plugboard.add_connection(char1, char2)
            
            self.encode_input.clear()
            self.encode_output.clear()
            self.update_status_display()
            QMessageBox.information(self, "Success", "Machine reset to initial configuration!")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def filter_and_encode(self):
        current_text = self.encode_input.toPlainText()
        filtered_text = ''.join(c.upper() for c in current_text if c.upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        
        if current_text != filtered_text:
            cursor_pos = self.encode_input.textCursor().position()
            self.encode_input.blockSignals(True)
            self.encode_input.setPlainText(filtered_text)
            text_cursor = self.encode_input.textCursor()
            text_cursor.setPosition(min(cursor_pos, len(filtered_text)))
            self.encode_input.setTextCursor(text_cursor)
            self.encode_input.blockSignals(False)
        
        self.do_encode()

    def filter_input(self):
        current_text = self.encode_input.toPlainText()
        filtered_text = ''.join(c.upper() for c in current_text if c.upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        
        if current_text != filtered_text:
            cursor_pos = self.encode_input.textCursor().position()
            self.encode_input.blockSignals(True)
            self.encode_input.setPlainText(filtered_text)
            text_cursor = self.encode_input.textCursor()
            text_cursor.setPosition(min(cursor_pos, len(filtered_text)))
            self.encode_input.setTextCursor(text_cursor)
            self.encode_input.blockSignals(False)

    def encode_current_message(self):
        if not self.machine:
            return
        
        input_text = self.encode_input.toPlainText().strip().upper()
        if not input_text:
            QMessageBox.warning(self, "Error", "Message empty!")
            return
        
        try:
            encoded = self.machine.encode_message(input_text)
            self.encode_output.setText(encoded)
            self.update_status_display()
            self.encode_input.clear()
        except Exception as e:
            self.encode_output.setText(f"Error: {str(e)}")

    def do_encode(self):
        if not self.machine:
            return
        
        input_text = self.encode_input.toPlainText().strip().upper()
        if not input_text:
            self.encode_output.setText("")
            self.status_display.setText("")
            return
        
        try:
            machine_temp = EnigmaMachine(
                rotor_names=self.saved_config['rotors'],
                rotor_positions=self.saved_config['positions'],
                rotor_rings=self.saved_config['rings'],
                reflector_name=self.saved_config['reflector']
            )
            encoded = machine_temp.encode_message(input_text)
            self.encode_output.setText(encoded)
            
            self.machine = machine_temp
            self.update_status_display()
        except Exception as e:
            self.encode_output.setText(f"Error: {str(e)}")

    def update_status_display(self):
        if not self.machine:
            self.status_display.setText("Not configured")
            return
        
        config = self.machine.get_configuration()
        status = f"""ROTORS
{' - '.join(config['rotors'])}

POSITIONS
{' '.join(config['positions'])}

RINGS
{' '.join(chr(ord('A') + r) for r in self.machine.ring_settings)}

REFLECTOR
{config['reflector']}

PLUGBOARD
{self.format_plugboard(config['plugboard'])}
        """.strip()
        
        self.status_display.setText(status)

    def format_plugboard(self, connections):
        if not connections:
            return "(empty)"
        return ", ".join(f"{k}<->{v}" for k, v in connections.items())

    def copy_encoded(self):
        text = self.encode_output.toPlainText()
        if text:
            QApplication.clipboard().setText(text)
            QMessageBox.information(self, "Success", "Copied to clipboard!")

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = EnigmaGUI()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()