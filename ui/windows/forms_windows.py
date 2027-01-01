from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

from ui.utils.path import *
from ui.widgets.SettingsWidgets import *

class AddSensorWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Sensor")
        self.resize(220, 320)
        
        self.win_layout = QVBoxLayout(self)
        self.win_layout.setContentsMargins(10, 10, 10, 0)
        self.win_layout.setSpacing(16)

        self.name_text_box = TextBox("Sensor Name", "Type the name here")
        self.sensor_type_dropdown = DropDown(["O1", "O2"], "Sensor Type", "Select the type of the sensor")

        self.btn_salvar = QPushButton("Confirmar e Salvar")
        self.btn_salvar.clicked.connect(self.validar_e_fechar)

        self.win_layout.addWidget(self.name_text_box)
        self.win_layout.addWidget(self.sensor_type_dropdown)
        self.win_layout.addWidget(self.btn_salvar)
        self.win_layout.addStretch()

    def validar_e_fechar(self):
        error = False
        if self.name_text_box.textbox.text().strip() == "":
            self.name_text_box.error_label.setText("Please, type the name!")
            error = True
        if self.sensor_type_dropdown.dropdown.currentIndex() == -1:
            self.sensor_type_dropdown.error_label.setText("Please, select an option!")
            error = True
        if not error:
            self.accept()

class AddActionWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add Action")
        self.resize(220, 320)
        
        self.win_layout = QVBoxLayout(self)
        self.win_layout.setContentsMargins(10, 10, 10, 0)
        self.win_layout.setSpacing(16)

        self.name_text_box = TextBox("Action name", "Type the name here")
        self.select_sensor = DropDown(["aa", "bb"], "Subject Sensor", "Select sensor")
        self.action_type_dropdown = DropDown(["O1", "O2"], "Action Type", "Select the type of the action")

        self.btn_salvar = QPushButton("Confirmar e Salvar")
        self.btn_salvar.clicked.connect(self.validar_e_fechar)

        self.win_layout.addWidget(self.name_text_box)
        self.win_layout.addWidget(self.select_sensor)
        self.win_layout.addWidget(self.action_type_dropdown)
        self.win_layout.addWidget(self.btn_salvar)
        self.win_layout.addStretch()

    def validar_e_fechar(self):
        error = False
        if self.name_text_box.textbox.text().strip() == "":
            self.name_text_box.error_label.setText("Please, type the name!")
            error = True
        if self.select_sensor.dropdown.currentIndex() == -1:
            self.select_sensor.error_label.setText("Please, select an option!")
            error = True
        if self.action_type_dropdown.dropdown.currentIndex() == -1:
            self.action_type_dropdown.error_label.setText("Please, select an option!")
            error = True
        if not error:
            self.accept()
