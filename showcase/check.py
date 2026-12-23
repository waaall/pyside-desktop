import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from main import Gallery, QApplication
from PySide6.QtCore import Qt, QTimer
from PySide6.QtTest import QTest
from pathlib import Path

from PySide6.QtGui import QFontDatabase, QWheelEvent
from PySide6.QtCore import QPoint


def scroll(widget):
    center = widget.rect().center()
    event = QWheelEvent(
        center,
        widget.mapToGlobal(center),
        QPoint(),
        QPoint(0, -120),
        Qt.NoButton,
        Qt.NoModifier,
        Qt.NoScrollPhase,
        False,
    )
    QApplication.sendEvent(widget, event)


app = QApplication([])
if not QFontDatabase.families():
    for name in ["msyh.ttc", "msyhbd.ttc", "segoeui.ttf", "segoeuib.ttf"]:
        QFontDatabase.addApplicationFont("C:/Windows/Fonts/" + name)
assert QFontDatabase.families(), "Install a font for offscreen tests"
app.setStyle("Fusion")
w = Gallery()
w.show()
out = Path(__file__).resolve().parents[1] / "build" / "screens"
out.mkdir(parents=True, exist_ok=True)
for mode in range(2):
    w.theme.setCurrentIndex(mode)
    for i in range(w.pages.count()):
        w.group.button(i).click()
        app.processEvents()
        assert w.pages.currentIndex() == i
        assert w.pages.currentWidget().horizontalScrollBar().maximum() == 0
        assert w.grab().save(str(out / f"{mode}-{i}.png"))
w.select(1)
for mode in range(2):
    w.theme.setCurrentIndex(mode)
    for name in ["standard", "options", "long_text", "filtered"]:
        box = getattr(w, name)
        box.showPopup()
        app.processEvents()
        view = box.view()
        popup = view.window()
        bar = view.verticalScrollBar()
        assert view.viewport().height() <= 10 * view.sizeHintForRow(0)
        popup.grab().save(str(out / f"popup-{mode}-{name}.png"))
        assert view.isVisible()
        assert popup.width() == box.width()
        assert bar.isVisible() == (name == "options")
        before = box.currentIndex()
        if name == "options":
            bar.setValue(0)
            scroll(view.viewport())
            assert bar.value() > 0
            for _ in range(65):
                scroll(view.viewport())
            assert bar.value() == bar.maximum()
        QTest.keyClick(view, Qt.Key_End)
        app.processEvents()
        assert box.currentIndex() == before
        if name == "options":
            assert bar.value() > 0
        QTest.keyClick(view, Qt.Key_Escape)
        scroll(box)
        assert not view.isVisible() and box.currentIndex() == before
    w.filtered.showPopup()
    QTest.keyClick(w.filtered.view(), Qt.Key_Home)
    QTest.keyClick(w.filtered.view(), Qt.Key_Down)
    QTest.keyClick(w.filtered.view(), Qt.Key_Return)
    assert w.filtered.currentIndex() == 2
w.select(2)
w.validate()
assert w.entry.property("invalid")
w.entry.setText("demo")
w.validate()
assert not w.entry.property("invalid")
w.select(4)
QTimer.singleShot(50, lambda: app.activeModalWidget().reject())
w.ask()
assert w.answer.text() == "已取消"
w.begin.click()
w.stop.click()
assert not w.timer.isActive() and w.begin.isEnabled()
w.begin.click()
for _ in range(100):
    w.advance()
assert w.percent.text() == "已完成"
w.close()
print("OK", w.devicePixelRatio())
