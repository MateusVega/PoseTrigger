from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

from ui.utils.path import *

class TextBox(QFrame):
    def __init__(
            self,
            label,
            placeholder
        ):
        super().__init__()

        self.label = label
        self.placeholder = placeholder

        self.setup_ui()

    def setup_ui(self):
        self.frame_layout = QVBoxLayout(self)
        self.frame_layout.setContentsMargins(0, 0, 0, 0)
        self.frame_layout.setSpacing(6)

        # LABEL
        self.label = QLabel(self.label)
        self.frame_layout.addWidget(self.label)
        self.error_label = QLabel()

        # TEXT BOX
        self.textbox = QLineEdit()
        self.textbox.setPlaceholderText(self.placeholder)
        self.frame_layout.addWidget(self.textbox)
        self.frame_layout.addWidget(self.error_label)

        #self.textbox.textChanged.connect(lambda texto: print(texto))
        #self.textbox.returnPressed.connect(lambda: print("Enviado"))

        self.setMinimumWidth(160)

class DropDown(QFrame):
    def __init__(
            self,
            items,
            label,
            placeholder
        ):
        super().__init__()

        self.items = items
        self.label = label
        self.placeholder = placeholder

        self.setup_ui()

    def setup_ui(self):
        self.frame_layout = QVBoxLayout(self)
        self.frame_layout.setContentsMargins(0, 0, 0, 0)
        self.frame_layout.setSpacing(6)

        # LABEL
        self.label = QLabel(self.label)
        self.frame_layout.addWidget(self.label)

        # DROPDOWN
        self.dropdown = QComboBox()
        self.dropdown.addItems(self.items)
        self.dropdown.setPlaceholderText(self.placeholder)
        self.dropdown.setCurrentIndex(-1)
        self.frame_layout.addWidget(self.dropdown)

        self.error_label = QLabel()
        self.frame_layout.addWidget(self.error_label)

        #self.dropdown.currentTextChanged.connect(lambda label: print(label))

        self.setMinimumWidth(160)

class CheckBox(QCheckBox):
    def __init__(self, label):
        super().__init__(label)

        self.setup_ui()

    def setup_ui(self):
        self.setMinimumWidth(80)
        
        self.setStyleSheet("""
            QCheckBox {
                spacing: 8px;
                color: #e0e0e0;
            }
            /* Caixa padrão (desmarcada) */
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border: 2px solid #888888;
                border-radius: 4px;
                background-color: transparent;
            }
            /* Quando marcado */
            QCheckBox::indicator:checked {
                background-color: #2196F3;
                border-color: #2196F3;
            }
            /* Enquanto o botão do mouse está pressionado */
            QCheckBox::indicator:pressed {
                background-color: #1565C0;
                border-color: #ffffff;
            }
        """)