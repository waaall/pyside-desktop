from PySide6.QtWidgets import QSpinBox, QStyle, QStyleOptionSpinBox
from PySide6.QtGui import QPainter, QPen, QPalette
from PySide6.QtWidgets import QPushButton
from .combo_box import ComboBox as ComboBox


def button(text, role="secondary"):
    widget = QPushButton(text)
    widget.setProperty("role", role)
    return widget


class SpinBox(QSpinBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setProperty("stepper", True)

    def paintEvent(self, event):
        super().paintEvent(event)
        option = QStyleOptionSpinBox()
        self.initStyleOption(option)
        painter = QPainter(self)
        painter.setPen(QPen(self.palette().color(QPalette.ButtonText), 1))
        for control in [QStyle.SC_SpinBoxUp, QStyle.SC_SpinBoxDown]:
            rect = self.style().subControlRect(QStyle.CC_SpinBox, option, control, self)
            x, y = rect.center().x(), rect.center().y()
            painter.drawLine(x - 3, y, x + 3, y)
            if control == QStyle.SC_SpinBoxUp:
                painter.drawLine(x, y - 3, x, y + 3)
        painter.end()
