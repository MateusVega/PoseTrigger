import sys

from PySide6.QtCore import *
from PySide6.QtWidgets import *
from PySide6.QtSvgWidgets import QSvgWidget

from ui.utils.path import ICONS_DIR
from ui.widgets.py_push_button import HeaderButton

class Header(QFrame):
    def __init__(self, parent):
        super().__init__()
        self.parent_window = parent

        self.setup_ui()

        self.minimizeButton.clicked.connect(self.parent_window.showMinimized)
        self.maximizeButton.clicked.connect(self.maximize)
        self.closeButton.clicked.connect(self.parent_window.close)

    def setup_ui(self):
        self.setFixedHeight(30)
        self.setObjectName("Header")
        self.setStyleSheet("""
            QFrame#Header {
                background-color: #282A36;
            }
            QLabel#headerTitle {
                color: #F8F8F2;
                font-size: 14px;
                font-weight: 600;
            }
        """)

        self.header_layout = QHBoxLayout(self)
        self.header_layout.setContentsMargins(10, 0, 0, 0)

        self.create_left_section()
        self.header_layout.addStretch()
        self.create_right_section()

    def create_left_section(self):
        self.left = QFrame()

        self.left_layout = QHBoxLayout(self.left)
        self.left_layout.setContentsMargins(0, 0, 0, 0)
        self.left_layout.setSpacing(8)

        logo_path = ICONS_DIR / "logo.svg"
        self.logo_icon = QSvgWidget(str(logo_path), self.left)
        self.logo_icon.setFixedSize(20, 20)

        self.title_label = QLabel("Pose Trigger", self.left)
        self.title_label.setObjectName("headerTitle")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        self.left_layout.addWidget(self.logo_icon)
        self.left_layout.addWidget(self.title_label)

        self.header_layout.addWidget(self.left)

    def create_right_section(self):

        self.right = QFrame()

        self.right_layout = QHBoxLayout(self.right)
        self.right_layout.setContentsMargins(0, 0, 0, 0)
        self.right_layout.setSpacing(0)

        self.minimizeButton = HeaderButton(icon_path="minimize.svg")
        self.maximizeButton = HeaderButton(icon_path="maximize.svg")
        self.closeButton = HeaderButton(icon_path="close.svg", btn_hover="#FF5555", btn_pressed="#D93838")

        self.right_layout.addWidget(self.minimizeButton)
        self.right_layout.addWidget(self.maximizeButton)
        self.right_layout.addWidget(self.closeButton)

        self.header_layout.addWidget(self.right)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.window().windowHandle().startSystemMove()
            self.maximizeButton.change_icon("maximize.svg")

        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.maximize()

    def maximize(self):
        if self.parent_window.isMaximized():
            self.parent_window.showNormal()
            self.maximizeButton.change_icon("maximize.svg")
        else:
            self.parent_window.showMaximized()
            self.maximizeButton.change_icon("restore.svg")