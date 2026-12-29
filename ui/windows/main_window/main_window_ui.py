from PySide6.QtCore import *
from PySide6.QtWidgets import *

#from ui.pages.ui_pages import Ui_application_pages

class UI_MainWindow(object):
    def setup_ui(self, parent):
        if not parent.objectName():
            parent.setObjectName("MainWindow")

        parent.resize(1080, 648)
        parent.setMinimumSize(960, 540)

        # main_frame  --------------------------------------------------- #
        self.central_frame = QFrame()

        self.main_layout = QVBoxLayout(self.central_frame)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # --------------------------------------------------------------- #

        parent.setCentralWidget(self.central_frame)