import os
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from ui.utils.path import *
from PySide6.QtSvg import QSvgRenderer

class PushButton(QPushButton):
    def __init__(
            self, 
            text = "", 
            height = 40, 
            minimum_width = 50, 
            text_padding = 55, 
            text_color = "#c3ccdf",
            icon_path = "",
            icon_color = "#c3ccdf",
            btn_color = "#44475a",
            btn_hover = "#4f5368",
            btn_pressed = "#282a36",
            is_active = False
        ):

        super().__init__()

        self.setText(text)
        self.setMaximumHeight(height)
        self.setMinimumHeight(height)
        self.setCursor(Qt.PointingHandCursor)

        self.minimum_width = minimum_width
        self.text_padding = text_padding
        self.text_color = text_color
        self.icon_path = icon_path
        self.icon_color = icon_color
        self.btn_color = btn_color
        self.btn_hover = btn_hover
        self.btn_pressed = btn_pressed
        self.is_active = is_active

        self.set_style(
            text_padding = self.text_padding,
            text_color = self.text_color,
            btn_color = self.btn_color,
            btn_hover = self.btn_hover,
            btn_pressed = self.btn_pressed,
            is_active = self.is_active
        )

    def set_active(self, is_active_menu):
        self.set_style(
            text_padding = self.text_padding,
            text_color = self.text_color,
            btn_color = self.btn_color,
            btn_hover = self.btn_hover,
            btn_pressed = self.btn_pressed,
            is_active = is_active_menu
        )

    def set_style(
            self, 
            text_padding = 55, 
            text_color = "#c3ccdf", 
            btn_color = "#44475a",
            btn_hover = "#4f5368",
            btn_pressed = "#282a36",
            is_active = False
        ):

        style = f"""
        QPushButton {{
            color: {text_color};
            background-color: {btn_color};
            padding-left: {text_padding}px;
            text-align: left;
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

        rect = QRect(0, 0, self.minimum_width, self.height())
        self.draw_icon(qp, self.icon_path, rect, self.icon_color)

        qp.end()

    def draw_icon(self, qp, image, rect, color):
        icon_path = ICONS_DIR / image

        icon = QPixmap(str(icon_path))
        painter = QPainter(icon)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(icon.rect(), color)
        qp.drawPixmap(
            (rect.width() - icon.width()) / 2,
            (rect.height() - icon.height()) / 2,
            icon
        )

        painter.end()

class HeaderButton(QPushButton):
    def __init__(
            self, 
            size = 30, 
            icon_path = "",
            icon_color = "#c3ccdf",
            btn_color = "#282A36",
            btn_hover = "#363948",
            btn_pressed = "#44475A",
        ):

        super().__init__()

        self.size = size
        self.icon_path = icon_path
        self.icon_color = icon_color
        self.btn_color = btn_color
        self.btn_hover = btn_hover
        self.btn_pressed = btn_pressed

        self.setFixedSize(size+5, size)
        self.setCursor(Qt.PointingHandCursor)

        self.set_style(
            btn_color = self.btn_color,
            btn_hover = self.btn_hover,
            btn_pressed = self.btn_pressed,
        )

    def set_style(self, btn_color, btn_hover, btn_pressed):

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

        self.setStyleSheet(style)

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