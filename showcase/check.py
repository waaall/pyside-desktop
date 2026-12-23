import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from main import Gallery, QApplication
from PySide6.QtCore import Qt, QTimer
from PySide6.QtTest import QTest
from pathlib import Path

from PySide6.QtGui import QFontDatabase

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
w.options.showPopup()
app.processEvents()
assert w.options.view().isVisible()
QTest.keyClick(w.options.view(), Qt.Key_Escape)
assert not w.options.view().isVisible()
w.validate()
assert w.entry.property("invalid")
w.entry.setText("demo")
w.validate()
assert not w.entry.property("invalid")
w.select(3)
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
