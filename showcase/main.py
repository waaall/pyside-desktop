from pathlib import Path
import sys
from PySide6.QtCore import QTimer, Qt, QRectF
from PySide6.QtGui import QPainter, QColor, QPen, QPalette
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QFrame,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QStackedWidget,
    QCheckBox,
    QRadioButton,
    QLineEdit,
    QTabWidget,
    QTableWidget,
    QHeaderView,
    QTableWidgetItem,
    QMessageBox,
    QProgressBar,
    QScrollArea,
    QSizePolicy,
    QButtonGroup,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "template" / "src"))
from desktop_demo.ui.theme import apply_theme, LIGHT, DARK
from desktop_demo.ui.widgets import ComboBox, SpinBox, button


def label(text, role=""):
    w = QLabel(text)
    w.setProperty("role", role)
    return w


def row(parent, *widgets):
    layout = QHBoxLayout()
    layout.setSpacing(12)
    for w in widgets:
        if w is None:
            layout.addStretch()
        else:
            layout.addWidget(w)
    parent.addLayout(layout)
    return layout


def card(parent, title, subtitle=""):
    panel = QFrame()
    panel.setProperty("card", True)
    layout = QVBoxLayout(panel)
    layout.setContentsMargins(22, 20, 22, 20)
    layout.setSpacing(14)
    layout.addWidget(label(title, "heading"))
    if subtitle:
        layout.addWidget(label(subtitle, "muted"))
    parent.addWidget(panel)
    return layout


def combo(items):
    w = ComboBox()
    w.addItems(items)
    w.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
    return w


PAGES = [
    ("按钮与操作", "区分操作优先级，体验焦点、按下和执行中的反馈。"),
    ("下拉框", "用方向键浏览，按 Enter 确认，按 Esc 取消。"),
    ("输入与选择", "检查输入校验，使用 Tab 在控件间移动。"),
    ("表格与页签", "切换数据范围，检查选中行与列宽。"),
    ("对话框与反馈", "体验确认、取消和任务进度。"),
    ("颜色与排版", "查看当前主题的语义颜色和文字层级。"),
]


class Brand(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(30, 30)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#305fce"))
        p.drawRoundedRect(self.rect(), 8, 8)
        for x, y, w, h in [(6, 7, 5, 16), (13, 7, 11, 7), (13, 16, 11, 7)]:
            p.setBrush(QColor("#b6d4ff" if x == 6 else "#ffffff"))
            p.drawRoundedRect(QRectF(x, y, w, h), 1.5, 1.5)
        p.end()


class NavButton(QPushButton):
    def __init__(self, title, number):
        super().__init__(title)
        self.number = number
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)

    def paintEvent(self, event):
        super().paintEvent(event)
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        color = (
            self.property("activeColor")
            if self.isChecked()
            else self.palette().color(QPalette.ButtonText)
        )
        if self.isChecked():
            p.setPen(Qt.NoPen)
            p.setBrush(color)
            p.drawRoundedRect(QRectF(0, self.height() / 2 - 8, 3, 16), 1.5, 1.5)
        p.translate(13, self.height() / 2 - 10)
        p.setBrush(Qt.NoBrush)
        p.setPen(QPen(color, 1.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        if self.number == 0:
            p.drawRoundedRect(2, 5, 16, 10, 3, 3)
            p.drawLine(7, 10, 13, 10)
        elif self.number == 1:
            p.drawRoundedRect(2, 3, 16, 14, 3, 3)
            p.drawLine(7, 9, 10, 12)
            p.drawLine(10, 12, 13, 9)
        elif self.number == 2:
            for y, x in [(6, 7), (14, 13)]:
                p.drawLine(2, y, x - 2, y)
                p.drawLine(x + 2, y, 18, y)
                p.drawEllipse(x - 2, y - 2, 4, 4)
        elif self.number == 3:
            p.drawRoundedRect(2, 3, 16, 14, 2, 2)
            p.drawLine(2, 8, 18, 8)
            p.drawLine(8, 8, 8, 17)
        elif self.number == 4:
            for a, b, c, d in [
                (5, 3, 15, 3),
                (18, 6, 18, 11),
                (15, 14, 10, 14),
                (10, 14, 5, 18),
                (5, 18, 5, 14),
                (2, 11, 2, 6),
                (7, 8, 13, 8),
            ]:
                p.drawLine(a, b, c, d)
            for x, y, start in [(2, 3, 90), (12, 3, 0), (12, 8, 270), (2, 8, 180)]:
                p.drawArc(x, y, 6, 6, start * 16, 90 * 16)
        else:
            for x, y in [(6, 2), (2, 9), (10, 9)]:
                p.drawEllipse(x, y, 8, 8)
        p.end()


class Gallery(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide Desktop  ·  设计语言")
        self.resize(1040, 740)
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        rail = QFrame()
        rail.setObjectName("rail")
        rail.setFixedWidth(222)
        self.rail = rail
        root.addWidget(rail)
        nav = QVBoxLayout(rail)
        nav.setContentsMargins(14, 28, 14, 24)
        nav.setSpacing(4)
        brand = row(nav, Brand(), label("PySide Desktop", "heading"), None)
        brand.setContentsMargins(10, 0, 0, 0)
        brand.setSpacing(9)
        nav.addSpacing(29)
        self.group = QButtonGroup(self)
        for i, (title, _) in enumerate(PAGES):
            if i in (0, 5):
                if i:
                    nav.addSpacing(20)
                caption = label("组件" if i == 0 else "设计基础", "muted")
                caption.setContentsMargins(14, 0, 0, 6)
                nav.addWidget(caption)
            b = NavButton(title, i)
            self.group.addButton(b, i)
            nav.addWidget(b)
        nav.addStretch()
        nav.addWidget(label("  界面参考   /   v0.1", "muted"))
        body = QVBoxLayout()
        body.setContentsMargins(32, 26, 32, 20)
        body.setSpacing(14)
        root.addLayout(body, 1)
        self.title = label("", "title")
        self.theme = combo(["浅色主题", "深色主题"])
        self.theme.setFixedWidth(136)
        self.theme.setAccessibleName("主题")
        row(body, self.title, None, self.theme)
        self.subtitle = label("", "muted")
        body.addWidget(self.subtitle)
        self.pages = QStackedWidget()
        body.addWidget(self.pages, 1)
        self.swatches = {}
        for populate in (
            self.actions,
            self.dropdowns,
            self.fields,
            self.tables,
            self.feedback,
            self.tokens,
        ):
            area = QScrollArea()
            area.setWidgetResizable(True)
            area.setFrameShape(QFrame.NoFrame)
            content = QWidget()
            layout = QVBoxLayout(content)
            layout.setContentsMargins(0, 6, 6, 4)
            layout.setSpacing(16)
            populate(layout)
            layout.addStretch()
            area.setWidget(content)
            self.pages.addWidget(area)
        self.group.idClicked.connect(self.select)
        self.theme.currentIndexChanged.connect(self.recolor)
        self.recolor(0)
        self.select(0)
        self.setFocus()

    def select(self, i):
        self.group.button(i).setChecked(True)
        self.pages.setCurrentIndex(i)
        self.title.setText(PAGES[i][0])
        self.subtitle.setText(PAGES[i][1])

    def recolor(self, index):
        apply_theme(QApplication.instance(), ["light", "dark"][index])
        colors = dict(
            LIGHT,
            panel="#e6ebf3",
            nav="#394b65",
            muted="#5d6f88",
            soft="#dce4ef",
            selected="#ffffff",
            active="#2455c3",
            divider="#d9e0eb",
        )
        if index:
            colors.update(
                panel="#13223b",
                ink="#eff5ff",
                muted="#9daec9",
                nav="#c3d1e9",
                soft="#223755",
                selected="#285ad3",
                active="white",
                focus="#92baff",
                divider="#13223b",
            )
        for item in self.group.buttons():
            item.setProperty("activeColor", QColor(colors["active"]))
        self.rail.setStyleSheet(
            """
        #rail {background:%(panel)s;border-right:1px solid %(divider)s}
        #rail QLabel {color:%(ink)s}
        #rail QLabel[role=muted] {color:%(muted)s}
        #rail QPushButton {text-align:left;background:transparent;color:%(nav)s;padding:7px 10px 7px 44px;border:1px solid transparent;border-radius:7px;font-size:14px}
        #rail QPushButton:hover {background:%(soft)s}
        #rail QPushButton:checked {background:%(selected)s;color:%(active)s;font-weight:600}
        #rail QPushButton:focus {border-color:%(focus)s}
        """
            % colors
        )
        for key, (block, code) in self.swatches.items():
            color = (LIGHT, DARK)[index][key]
            block.setStyleSheet(f"background:{color};border-radius:5px")
            code.setText(color.upper())

    def actions(self, page):
        group = card(
            page, "操作层级", "同一操作区只突出一个主操作。点击按钮查看触发结果。"
        )
        result = label("等待操作", "muted")
        buttons = []
        for title, role in [
            ("保存更改", "primary"),
            ("取消", "secondary"),
            ("删除", "danger"),
            ("了解更多", "text"),
        ]:
            b = button(title, role)
            b.setToolTip(f"演示 {role} 按钮")
            b.clicked.connect(
                lambda checked=False, t=title: result.setText("已触发  ·  " + t)
            )
            buttons.append(b)
        row(group, *buttons, None)
        group.addWidget(result)
        group = card(page, "控件状态")
        toggle = button("可切换")
        toggle.setCheckable(True)
        toggle.setChecked(True)
        disabled = button("不可用")
        disabled.setEnabled(False)
        busy = button("处理中…", "primary")
        busy.setEnabled(False)
        row(group, toggle, disabled, busy, None)
        group = card(page, "异步操作", "运行期间锁定入口，完成后恢复。")
        self.run = button("运行示例", "primary")
        self.run.clicked.connect(self.start)
        self.status = label("就绪", "muted")
        row(group, self.run, self.status, None)

    def start(self):
        self.run.setEnabled(False)
        self.status.setText("正在运行…")
        QTimer.singleShot(1200, self.finish)

    def finish(self):
        self.run.setEnabled(True)
        self.status.setText("已完成")

    def dropdowns(self, page):
        group = card(page, "标准下拉框", "左侧无阴影，右侧使用系统阴影。")
        choices = ["按名称排序", "按修改时间排序", "按创建时间排序", "按大小排序"]
        self.standard = combo(choices)
        self.standard.setCurrentIndex(1)
        shadow = ComboBox(shadow=True)
        shadow.addItems(choices)
        shadow.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        row(group, self.standard, shadow)
        group = card(
            page,
            "长列表与长文本",
            "共 60 项，最多显示 10 行。文字省略时，悬停可查看全文。",
        )
        self.options = combo([f"选项 {n:02d}" for n in range(1, 61)])
        self.options.setCurrentIndex(3)
        self.long_text = combo(
            [
                "这是一条超出控件宽度的选项，用于检查窄窗口中的省略、悬停提示和完整内容显示",
                "短选项",
            ]
        )
        row(group, self.options, self.long_text)
        group = card(page, "占位、禁用与编辑")
        placeholder = combo(["默认", "紧凑", "宽松"])
        placeholder.setPlaceholderText("请选择显示密度")
        placeholder.setCurrentIndex(-1)
        disabled = combo(["不可用"])
        disabled.setEnabled(False)
        row(group, placeholder, disabled)
        self.filtered = combo(["全部项目", "暂不可选", "已收藏"])
        self.filtered.model().item(1).setEnabled(False)
        editable = combo(["自定义名称", "选项 A", "选项 B"])
        editable.setEditable(True)
        editable.setInsertPolicy(ComboBox.NoInsert)
        row(group, self.filtered, editable)

    def fields(self, page):
        group = card(page, "文本与数值")
        self.entry = QLineEdit()
        self.entry.setPlaceholderText("请输入名称")
        self.hint = label("", "danger")
        check = button("校验", "primary")
        check.clicked.connect(self.validate)
        self.entry.returnPressed.connect(self.validate)
        self.entry.textEdited.connect(self.validate)
        row(group, label("名称"), self.entry, check)
        group.addWidget(self.hint)
        fixed = QLineEdit("只读内容")
        fixed.setReadOnly(True)
        spin = SpinBox()

        spin.setRange(1, 100)
        spin.setValue(15)
        row(group, label("标识"), fixed, label("数量"), spin)

        group = card(page, "单选与多选")
        radio = QRadioButton("自动")
        radio.setChecked(True)
        row(group, radio, QRadioButton("手动"), None)
        row(group, QCheckBox("显示说明"), QCheckBox("记住选择"), None)

    def validate(self):
        invalid = not self.entry.text().strip()
        self.entry.setProperty("invalid", invalid)
        self.entry.style().unpolish(self.entry)
        self.entry.style().polish(self.entry)
        self.entry.update()
        self.hint.setText("名称不能为空" if invalid else "")

    def tables(self, page):
        group = card(page, "项目列表")
        tabs = QTabWidget()
        group.addWidget(tabs)
        for title, indices in [("全部", range(1, 17)), ("已完成", range(2, 17, 2))]:
            table = QTableWidget(len(indices), 3)
            table.setHorizontalHeaderLabels(["名称", "状态", "进度"])
            table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            table.verticalHeader().hide()
            table.verticalHeader().setDefaultSectionSize(38)
            table.setSelectionBehavior(QTableWidget.SelectRows)
            table.setEditTriggers(QTableWidget.NoEditTriggers)
            table.setShowGrid(False)
            table.setMinimumHeight(390)
            for i, n in enumerate(indices):
                for j, value in enumerate(
                    [
                        f"项目 {n:02d}",
                        "进行中" if n % 2 else "已完成",
                        f"{n * 5 if n % 2 else 100}%",
                    ]
                ):
                    table.setItem(i, j, QTableWidgetItem(value))
            table.selectRow(0)
            tabs.addTab(table, title)

    def feedback(self, page):
        group = card(page, "操作确认")
        dialog = button("打开对话框")
        self.answer = label("等待确认", "muted")
        dialog.clicked.connect(self.ask)
        row(group, dialog, self.answer, None)
        group = card(page, "任务进度")
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setValue(0)
        group.addWidget(self.progress)
        self.begin = button("开始", "primary")
        self.stop = button("取消")
        self.stop.setEnabled(False)
        self.percent = label("就绪")
        row(group, self.begin, self.stop, self.percent, None)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.advance)
        self.begin.clicked.connect(self.begin_task)
        self.stop.clicked.connect(self.end_task)
        group = card(page, "状态信息")
        for role, text in [
            ("success", "成功    更改已保存"),
            ("warning", "注意    仍有未保存的内容"),
            ("danger", "错误    请检查输入后重试"),
        ]:
            group.addWidget(label(text, role))

    def ask(self):
        dialog = QMessageBox(
            QMessageBox.Question, "操作确认", "确认应用此更改？", parent=self
        )
        ok = dialog.addButton("确认", QMessageBox.AcceptRole)
        dialog.addButton("取消", QMessageBox.RejectRole)
        dialog.exec()
        self.answer.setText("已确认" if dialog.clickedButton() == ok else "已取消")

    def begin_task(self):
        self.begin.setEnabled(False)
        self.stop.setEnabled(True)
        self.progress.setValue(0)
        self.percent.setText("0%")
        self.timer.start(50)

    def advance(self):
        n = self.progress.value() + 1
        self.progress.setValue(n)
        self.percent.setText(f"{n}%")
        if n == 100:
            self.end_task()

    def end_task(self):
        self.timer.stop()
        self.begin.setEnabled(True)
        self.stop.setEnabled(False)
        self.percent.setText("已完成" if self.progress.value() == 100 else "已取消")

    def tokens(self, page):
        group = card(page, "语义颜色")
        for key, title in [
            ("accent", "主操作"),
            ("ink", "正文"),
            ("muted", "辅助信息"),
            ("line", "边框"),
            ("success", "成功"),
            ("warning", "警告"),
            ("danger", "错误"),
        ]:
            block = QLabel()
            block.setFixedSize(44, 24)
            code = label("", "muted")
            self.swatches[key] = (block, code)
            row(group, block, label(title), label(key, "muted"), None, code)
        group = card(page, "文字层级")
        group.addWidget(label("页面标题", "title"))
        group.addWidget(label("分组标题", "heading"))
        group.addWidget(label("正文  /  Desktop 0123456789"))
        group.addWidget(label("辅助信息  /  说明与提示", "muted"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = Gallery()
    if "--combo" in sys.argv:
        window.select(1)
    window.show()
    sys.exit(app.exec())
