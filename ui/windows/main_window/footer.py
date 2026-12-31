from PySide6.QtCore import *
from PySide6.QtWidgets import *

class Footer(QFrame):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setMinimumHeight(30)
        self.setMaximumHeight(30)
        self.setStyleSheet("background-color: #282A36; color: #F8F8F2")

        self.bar_layout = QHBoxLayout(self)
        self.bar_layout.setContentsMargins(0, 0, 0, 0)
        self.bar_layout.setSpacing(0)

        self.create_version_label()
        self.create_content_footer()

    def create_version_label(self):
        self.version = QLabel("v1.0.0")
        self.version.setAlignment(Qt.AlignCenter)
        self.version.setStyleSheet("background-color: #181B28;")
        self.version.setFixedWidth(50)

        self.bar_layout.addWidget(self.version)

    def create_content_footer(self):
        self.content_footer = QFrame()
        self.content_footer_layout = QHBoxLayout(self.content_footer)
        self.content_footer_layout.setContentsMargins(10, 0, 10, 0)

        self.left_label = QLabel("Created by MateusV")
        self.right_label = QLabel("@2026")

        self.content_footer_layout.addWidget(self.left_label)
        self.content_footer_layout.addStretch()
        self.content_footer_layout.addWidget(self.right_label)

        self.bar_layout.addWidget(self.content_footer)