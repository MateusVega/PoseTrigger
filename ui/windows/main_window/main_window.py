from PySide6.QtCore import *
from PySide6.QtWidgets import *

from ui.windows.main_window.main_window_ui import UI_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        self.ui = UI_MainWindow()
        self.ui.setup_ui(self)

        self.show()