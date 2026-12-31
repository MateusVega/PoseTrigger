from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

from ui.utils.path import *
from ui.widgets.py_push_button import PushButton

class LeftMenu(QFrame):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setFixedWidth(50)
        self.setStyleSheet("background-color: #282A36;")

        self.menu_layout = QVBoxLayout(self)
        self.menu_layout.setContentsMargins(0, 0, 0, 0)
        self.menu_layout.setSpacing(0)

        self.create_buttons()

        self.menu_layout.addStretch()

    def create_buttons(self):
        self.settings_button = PushButton(icon_path="settings.svg", width=50, height=50)
        self.sensors_button = PushButton(icon_path="vision.svg", width=50, height=50)
        self.actions_button = PushButton(icon_path="run.svg", width=50, height=50)

        self.menu_layout.addWidget(self.settings_button)
        self.menu_layout.addWidget(self.sensors_button)
        self.menu_layout.addWidget(self.actions_button)

class SettingsPanel(QFrame):
    def __init__(self):
        super().__init__()

        self.current_page = "settings"

        self.setup_ui()

    def setup_ui(self):
        self.setFixedWidth(0) # 250
        self.setStyleSheet("background-color: #181B28")

class CameraPanel(QFrame):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("background-color: white")