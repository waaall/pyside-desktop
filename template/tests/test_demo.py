import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
import pytest
from PySide6.QtWidgets import QApplication
from desktop_demo.application import Items
from desktop_demo.app import Window
from desktop_demo.ui.theme import apply_theme
from desktop_demo.ui.widgets import ComboBox


def test_names():
    items = Items()
    assert items.add("  A ") == "A"
    for invalid in [" ", "A"]:
        with pytest.raises(ValueError):
            items.add(invalid)
    assert items.names == ["A"]


def test_ui():
    app = QApplication.instance() or QApplication([])
    for mode in ("light", "dark"):
        apply_theme(app, mode)
        w = Window()
        w.entry.setText("示例")
        w.submit.click()
        w.submit.click()
        assert w.listing.count() == 1
        assert w.message.text() == "请输入名称"
        combo = ComboBox()
        combo.addItems(["一", "二"])
        combo.setCurrentIndex(1)
        assert combo.currentText() == "二"
        w.close()
