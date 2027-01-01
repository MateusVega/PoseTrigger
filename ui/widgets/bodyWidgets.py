from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

from ui.utils.path import *
from ui.widgets.py_push_button import PushButton
from ui.widgets.SettingsWidgets import *
from ui.windows.forms_windows import *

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

class SettingsPanel(QStackedWidget):
    def __init__(self):
        super().__init__()
        self.current_page = "settings"

        self.setup_ui()

    def setup_ui(self):
        self.setFixedWidth(0) # 250
        self.setStyleSheet("background-color: #181B28")

        self.create_settings_page()
        self.create_sensors_page()
        self.create_actions_page()

    def create_settings_page(self):
        self.settings_page = QFrame()
        self.settings_layout = QVBoxLayout(self.settings_page)
        self.settings_layout.setContentsMargins(10, 10, 10, 0)
        self.settings_layout.setSpacing(16)

        # ------------------------- WIDGETS CONFIG ------------------------- #
        self.settings_title = QLabel("Settings")
        self.cam_source = DropDown([], "Camera Source", "Select a camera")
        self.pose_model = DropDown([], "Pose Model", "Select a Pose Model")
        self.enable_cam = CheckBox("Enable Camera")
        self.enable_detection = CheckBox("Enable Pose Detection")
        self.show_grid = CheckBox("Show Grid")
        self.show_landmarks = CheckBox("Show Landmarks")
        self.show_angles = CheckBox("Show Joint Angles")
        self.show_body_points = CheckBox("Show Body Keypoints")
        self.show_body_lines = CheckBox("Show Skeleton Connections")

        # ------------------------- ADD WIDGETS ------------------------- #
        self.settings_layout.addWidget(self.cam_source)
        self.settings_layout.addWidget(self.pose_model)
        self.settings_layout.addWidget(self.enable_cam)
        self.settings_layout.addWidget(self.enable_detection)
        self.settings_layout.addWidget(self.show_grid)
        self.settings_layout.addWidget(self.show_landmarks)
        self.settings_layout.addWidget(self.show_angles)
        self.settings_layout.addWidget(self.show_body_points)
        self.settings_layout.addWidget(self.show_body_lines)
        self.settings_layout.addStretch()

        self.addWidget(self.settings_page)

    def create_sensors_page(self):
        self.sensors_page = QFrame()
        self.sensors_layout = QVBoxLayout(self.sensors_page)

        self.sensors_title = QLabel("Sensors")

        self.add_sensor_btn = QPushButton("Add Sensor")
        self.add_sensor_btn.clicked.connect(self.open_sensor_win)
        
        self.sensors_layout.addWidget(self.sensors_title)
        self.sensors_layout.addWidget(self.add_sensor_btn)
        self.sensors_layout.addStretch()

        self.addWidget(self.sensors_page)

    def create_actions_page(self):
        self.actions_page = QFrame()
        self.actions_layout = QVBoxLayout(self.actions_page)

        self.actions_title = QLabel("Actions")

        self.add_action_btn = QPushButton("Add Action")
        self.add_action_btn.clicked.connect(self.open_action_win)

        self.actions_layout.addWidget(self.actions_title)
        self.actions_layout.addWidget(self.add_action_btn)
        self.actions_layout.addStretch()

        self.addWidget(self.actions_page)

    def open_sensor_win(self):
        form = AddSensorWindow(self)

        if form.exec():
            name = form.name_text_box.textbox.text()
            type = form.sensor_type_dropdown.dropdown.currentText()

            print(name, type)

    def open_action_win(self):
        form = AddActionWindow(self)

        if form.exec():
            name = form.name_text_box.textbox.text()
            sensor = form.select_sensor.dropdown.currentText()
            type = form.action_type_dropdown.dropdown.currentText()

            print(name, sensor, type)

class CameraPanel(QFrame):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("background-color: white")