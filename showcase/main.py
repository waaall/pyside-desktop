from pathlib import Path
import sys
from PySide6.QtCore import QTimer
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
    ("输入与选择", "检查输入校验和下拉列表，使用 Tab 在控件间移动。"),
    ("表格与页签", "切换数据范围，检查选中行与列宽。"),
    ("对话框与反馈", "体验确认、取消和任务进度。"),
    ("颜色与排版", "查看当前主题的语义颜色和文字层级。"),
]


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
        rail.setStyleSheet("""
        #rail {background:#13223b}
        #rail QLabel {color:#eff5ff}
        #rail QLabel[role=muted] {color:#9daec9}
        #rail QPushButton {text-align:left;background:transparent;color:#c3d1e9;padding:9px 12px;border:1px solid transparent;border-radius:6px}
        #rail QPushButton:hover {background:#223755}
        #rail QPushButton:checked {background:#285ad3;color:white}
        #rail QPushButton:focus {border-color:#92baff}
        """)
        root.addWidget(rail)
        nav = QVBoxLayout(rail)
        nav.setContentsMargins(18, 32, 18, 24)
        nav.setSpacing(7)
        nav.addWidget(label("  PySide Desktop", "heading"))
        nav.addWidget(label("   DESIGN   /   01", "muted"))
        nav.addSpacing(32)
        self.group = QButtonGroup(self)
        for i, (title, _) in enumerate(PAGES):
            b = button(f"0{i + 1}     {title}")
            b.setCheckable(True)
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

    def select(self, i):
        self.group.button(i).setChecked(True)
        self.pages.setCurrentIndex(i)
        self.title.setText(PAGES[i][0])
        self.subtitle.setText(PAGES[i][1])

    def recolor(self, index):
        apply_theme(QApplication.instance(), ["light", "dark"][index])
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
        group = card(page, "下拉列表", "使用 ↑ ↓ 选择，按 Esc 收起列表。")
        self.options = combo([f"选项 {n:02d}" for n in range(1, 25)])
        off = combo(["禁用状态"])
        off.setEnabled(False)
        row(group, self.options, off)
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
    window.show()
    sys.exit(app.exec())
