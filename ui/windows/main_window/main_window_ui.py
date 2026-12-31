from PySide6.QtCore import *
from PySide6.QtWidgets import *

from ui.windows.main_window.header import Header
from ui.windows.main_window.body import Body
from ui.windows.main_window.footer import Footer

class UI_MainWindow(object):
    def setup_ui(self, parent):
        if not parent.objectName():
            parent.setObjectName("MainWindow")

        parent.resize(1080, 648)
        parent.setMinimumSize(960, 540)

        # main_frame  --------------------------------------------------- #
        self.main_frame = QFrame()

        self.main_layout = QVBoxLayout(self.main_frame)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.header = Header(parent)
        #self.body = Body()
        self.footer = Footer()

        self.main_layout.addWidget(self.header)
        #self.main_layout.addWidget(self.body)
        self.main_layout.addStretch()
        self.main_layout.addWidget(self.footer)
        
        # --------------------------------------------------------------- #

        parent.setCentralWidget(self.main_frame)