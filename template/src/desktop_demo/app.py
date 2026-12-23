import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
)
from .application import Items
from .ui.theme import apply_theme
from .ui.widgets import button


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("清单示例")
        self.resize(420, 380)
        self.items = Items()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)
        self.entry = QLineEdit()
        self.entry.setPlaceholderText("输入名称后按回车")
        self.message = QLabel("本次会话有效")
        self.listing = QListWidget()
        self.submit = button("添加项目", "primary")
        for w in (self.entry, self.submit, self.message, self.listing):
            layout.addWidget(w)
        self.entry.returnPressed.connect(self.add)
        self.submit.clicked.connect(self.add)

    def add(self):
        try:
            value = self.items.add(self.entry.text())
        except ValueError as error:
            self.message.setText(str(error))
            return
        self.listing.addItem(value)
        self.entry.clear()
        self.message.setText(f"共 {self.listing.count()} 项")


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    apply_theme(app)
    window = Window()
    window.show()
    if "--self-check" in sys.argv:
        app.processEvents()
        window.entry.setText("示例")
        window.submit.click()
        return 0 if window.listing.count() == 1 else 1
    return app.exec()
