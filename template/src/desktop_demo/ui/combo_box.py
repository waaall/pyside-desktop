"""Flat text choices with a bounded native Qt popup."""

from PySide6.QtCore import QEvent, QPoint, Qt, QObject, QRectF
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QListView,
    QStyle,
    QStyledItemDelegate,
    QToolTip,
)
from .theme import LIGHT, DARK


def colors():
    return DARK if QApplication.instance().property("desktopMode") == "dark" else LIGHT


class OptionDelegate(QStyledItemDelegate):
    def __init__(self, combo, view):
        super().__init__(view)
        self.combo = combo

    def sizeHint(self, option, index):
        size = super().sizeHint(option, index)
        size.setHeight(max(34, option.fontMetrics.height() + 10))
        return size

    def helpEvent(self, event, view, option, index):
        if event.type() == QEvent.ToolTip and not index.data(Qt.ToolTipRole):
            text = str(index.data() or "")
            if option.fontMetrics.horizontalAdvance(text) > option.rect.width() - 40:
                QToolTip.showText(event.globalPos(), text, view)
                return True
        return super().helpEvent(event, view, option, index)

    def paint(self, painter, option, index):
        c = colors()
        enabled = bool(index.flags() & Qt.ItemIsEnabled)
        chosen = index.row() == self.combo.currentIndex()
        browsing = enabled and bool(
            option.state & (QStyle.State_Selected | QStyle.State_MouseOver)
        )
        rect = option.rect
        painter.save()
        painter.setRenderHint(QPainter.Antialiasing)
        if chosen or browsing:
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(c["tint" if chosen else "soft"]))
            painter.drawRoundedRect(rect, 4, 4)
        painter.setPen(QColor(c["disabled" if not enabled else "ink"]))
        text_rect = rect.adjusted(8, 0, -32, 0)
        text = option.fontMetrics.elidedText(
            str(index.data() or ""), Qt.ElideRight, max(0, text_rect.width())
        )
        painter.drawText(
            text_rect, Qt.AlignVCenter | Qt.AlignLeft | Qt.TextSingleLine, text
        )
        if chosen:
            painter.setPen(
                QPen(
                    QColor(c["focus" if enabled else "disabled"]),
                    1.8,
                    Qt.SolidLine,
                    Qt.RoundCap,
                    Qt.RoundJoin,
                )
            )
            center = QPoint(rect.right() - 15, rect.center().y())
            painter.drawPolyline(
                [center + QPoint(-5, 0), center + QPoint(-2, 3), center + QPoint(5, -4)]
            )
        painter.restore()


class PopupSurface(QObject):
    def eventFilter(self, window, event):
        if event.type() != QEvent.Paint:
            return False
        c = colors()
        painter = QPainter(window)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(QPen(QColor(c["line"]), 1))
        painter.setBrush(QColor(c["panel"]))
        painter.drawRoundedRect(
            QRectF(window.rect()).adjusted(0.5, 0.5, -0.5, -0.5), 8, 8
        )
        painter.end()
        return True


class ComboBox(QComboBox):
    def __init__(self, parent=None, *, shadow=False):
        super().__init__(parent)
        self.shadow = shadow
        view = QListView(self)
        view.setMouseTracking(True)
        view.setItemDelegate(OptionDelegate(self, view))
        view.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        view.setVerticalScrollMode(QListView.ScrollPerItem)
        view.setUniformItemSizes(True)
        self.setView(view)
        self.setMinimumContentsLength(6)
        self.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.setMaxVisibleItems(10)
        self.setProperty("arrow", True)

    def initStyleOption(self, option):
        super().initStyleOption(option)
        if not self.isEditable():
            option.currentText = option.fontMetrics.elidedText(
                option.currentText, Qt.ElideRight, max(0, self.width() - 52)
            )

    def wheelEvent(self, event):
        if self.view().isVisible():
            super().wheelEvent(event)
        else:
            event.ignore()

    def event(self, event):
        if (
            event.type() == QEvent.ToolTip
            and not self.toolTip()
            and self.fontMetrics().horizontalAdvance(self.currentText())
            > self.width() - 46
        ):
            QToolTip.showText(event.globalPos(), self.currentText(), self)
            return True
        return super().event(event)

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(
            QPen(
                QColor(colors()["muted" if self.isEnabled() else "disabled"]),
                1.6,
                Qt.SolidLine,
                Qt.RoundCap,
                Qt.RoundJoin,
            )
        )
        x = 16 if self.isRightToLeft() else self.width() - 16
        y = self.height() // 2
        d = -2 if self.view().isVisible() else 2
        painter.drawPolyline(
            [QPoint(x - 4, y - d), QPoint(x, y + d), QPoint(x + 4, y - d)]
        )
        painter.end()

    def showPopup(self):
        if not self.count():
            return
        view = self.view()
        popup = view.window()
        if not hasattr(popup, "surface"):
            popup.setWindowFlag(Qt.FramelessWindowHint, True)
            popup.setWindowFlag(Qt.NoDropShadowWindowHint, not self.shadow)
            popup.setAttribute(Qt.WA_TranslucentBackground)
            if isinstance(popup, QFrame):
                popup.setFrameShape(QFrame.NoFrame)
            popup.setContentsMargins(5, 5, 5, 5)
            popup.surface = PopupSurface(popup)
            popup.installEventFilter(popup.surface)
        super().showPopup()
        bounds = self.screen().availableGeometry()
        origin = self.mapToGlobal(QPoint())
        below = origin.y() + self.height() + 4
        above = origin.y() - 4
        available = bounds.bottom() + 1 - below
        top_space = above - bounds.top()
        row_height = max(34, view.sizeHintForRow(0))
        rows = min(self.maxVisibleItems(), self.count())
        upward = available < rows * row_height + 10 and top_space > available
        space = top_space if upward else available
        rows = min(rows, max(1, (space - 10) // row_height))
        width = min(bounds.width(), self.width())
        height = min(bounds.height(), rows * row_height + 10)
        x = max(bounds.left(), min(origin.x(), bounds.right() + 1 - width))
        y = above - height if upward else below
        popup.setGeometry(
            x, max(bounds.top(), min(y, bounds.bottom() + 1 - height)), width, height
        )
        view.setVerticalScrollBarPolicy(
            Qt.ScrollBarAlwaysOn if rows < self.count() else Qt.ScrollBarAsNeeded
        )
        view.scrollTo(view.currentIndex())
        self.update()
