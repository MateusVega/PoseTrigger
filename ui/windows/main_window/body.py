from PySide6.QtCore import *
from PySide6.QtWidgets import *

from ui.widgets.bodyWidgets import *

pages = {
    "settings": 0,
    "sensors": 1,
    "actions" : 2
}

class Body(QFrame):
    def __init__(self):
        super().__init__()

        self.setup_ui()

        self.left_menu.settings_button.clicked.connect(lambda: self.toggle_settings_panel("settings"))
        self.left_menu.sensors_button.clicked.connect(lambda: self.toggle_settings_panel("sensors"))
        self.left_menu.actions_button.clicked.connect(lambda: self.toggle_settings_panel("actions"))

    def setup_ui(self):

        self.body_layout = QHBoxLayout(self)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(0)

        self.left_menu = LeftMenu()
        self.settings_panel = SettingsPanel()
        self.camera_panel = CameraPanel()

        self.body_layout.addWidget(self.left_menu)
        self.body_layout.addWidget(self.settings_panel)
        self.body_layout.addWidget(self.camera_panel)

    def toggle_settings_panel(self, page):
        current_width = self.settings_panel.width()

        # Se aberto e cliquei na mesma página, FECHE
        if current_width > 0 and self.settings_panel.current_page == page:
            target_width = 0
        else: # Caso estiver FECHADO ou for de páginas diferentes, deixe ABERTO
            target_width = 250
            self.settings_panel.current_page = page
            self.settings_panel.setCurrentIndex(pages[page])

        self.reset_selection()

        if target_width > 0:
            getattr(self.left_menu, f"{page}_button").set_active(True)

        self.animation = QPropertyAnimation(
            self.settings_panel,
            b"minimumWidth"
        )

        self.animation.setDuration(250)
        self.animation.setStartValue(current_width)
        self.animation.setEndValue(target_width)
        self.animation.setEasingCurve(QEasingCurve.InOutCirc)
        self.animation.start()


    def reset_selection(self):
        for btn in self.left_menu.findChildren(QPushButton):
            try:
                btn.set_active(False)
            except:
                pass
