from PySide6.QtWidgets import QSpinBox, QStyle, QStyleOptionSpinBox
from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QPainter, QPen, QPalette
from PySide6.QtWidgets import QComboBox, QListView, QPushButton, QStyledItemDelegate


def button(text, role="secondary"):
    widget = QPushButton(text)
    widget.setProperty("role", role)
    return widget


class OptionDelegate(QStyledItemDelegate):
    def sizeHint(self, option, index):
        size = super().sizeHint(option, index)
        size.setHeight(max(34, size.height()))
        return size


class ComboBox(QComboBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        view = QListView(self)
        view.setMouseTracking(True)
        view.setItemDelegate(OptionDelegate(view))
        self.setView(view)
        self.setMaxVisibleItems(10)
        self.setProperty("arrow", True)

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(
            QPen(
                self.palette().color(QPalette.ButtonText),
                1.6,
                Qt.SolidLine,
                Qt.RoundCap,
                Qt.RoundJoin,
            )
        )
        x = 16 if self.isRightToLeft() else self.width() - 16
        y = self.height() // 2
        painter.drawPolyline(
            [QPoint(x - 4, y - 2), QPoint(x, y + 2), QPoint(x + 4, y - 2)]
        )
        painter.end()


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
