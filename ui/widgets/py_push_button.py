import os
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from ui.utils.path import *

class PushButton(QPushButton):
    def __init__(
            self,
            name = "",
            width = 35,
            height = 30,
            icon_path = "",
            icon_color = "#c3ccdf",
            btn_color = "#282A36",
            btn_hover = "#363948",
            btn_pressed = "#44475A",
        ):

        super().__init__()

        self.icon_path = icon_path
        self.icon_color = icon_color
        self.btn_color = btn_color
        self.btn_hover = btn_hover
        self.btn_pressed = btn_pressed

        self.setFixedSize(width, height)
        self.setCursor(Qt.PointingHandCursor)

        self.set_style(
            btn_color = self.btn_color,
            btn_hover = self.btn_hover,
            btn_pressed = self.btn_pressed,
        )

    def set_active(self, is_active_menu):
        self.set_style(
            btn_color = self.btn_color,
            btn_hover = self.btn_hover,
            btn_pressed = self.btn_pressed,
            is_active = is_active_menu
        )

    def set_style(self, btn_color, btn_hover, btn_pressed, is_active = False):
        style = f"""
        QPushButton {{
            background-color: {btn_color};
            border: none;
        }}
        QPushButton:hover {{
            background-color: {btn_hover};
        }}
        QPushButton:pressed {{
            background-color: {btn_pressed};
        }}
        """

        active_style = f"""
        QPushButton {{
            background-color: {btn_hover};
            border-right: 5px solid #282a36;
        }}
        """

        if not is_active:
            self.setStyleSheet(style)
        else:
            self.setStyleSheet(style + active_style)

    def paintEvent(self, event):
        # Recuperar css, pois o "paintEvent"sobrepõe o css
        QPushButton.paintEvent(self, event)

        qp = QPainter()
        qp.begin(self)
        qp.setRenderHint(QPainter.Antialiasing)
        qp.setPen(Qt.NoPen)

        rect = QRect(0, 0, self.width(), self.height())
        self.draw_icon(qp, self.icon_path, rect, self.icon_color)

        qp.end()

    def draw_icon(self, qp, image, rect, color):
        icon_path = ICONS_DIR / image

        icon = QPixmap(str(icon_path))

        icon_size = int(rect.height() * 0.6)

        icon = icon.scaled(
            icon_size,
            icon_size,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        painter = QPainter(icon)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(icon.rect(), color)
        qp.drawPixmap(
            (rect.width() - icon.width()) / 2,
            (rect.height() - icon.height()) / 2,
            icon
        )

        painter.end()

    def change_icon(self, icon_path):
        if self.icon_color != icon_path:
            self.icon_path = icon_path
            self.update()