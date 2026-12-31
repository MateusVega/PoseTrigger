from PySide6.QtCore import *
from PySide6.QtWidgets import *

class Body(QFrame):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setMinimumHeight(30)
        self.setMaximumHeight(30)

        self.bar_layout = QHBoxLayout(self)
        self.bar_layout.setContentsMargins(10, 0, 10, 0)