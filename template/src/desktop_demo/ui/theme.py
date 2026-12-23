from PySide6.QtGui import QPalette, QColor

LIGHT = dict(
    bg="#f3f5f9",
    panel="#ffffff",
    ink="#19283e",
    muted="#57677e",
    line="#cbd4e0",
    soft="#e9eff7",
    accent="#2656ce",
    hover="#1943ab",
    pressed="#122f82",
    focus="#275cc8",
    tint="#e7eeff",
    danger="#b73244",
    success="#10745b",
    warning="#925600",
    disabled="#778397",
)
DARK = dict(
    bg="#101723",
    panel="#1b2637",
    ink="#edf3ff",
    muted="#adbbce",
    line="#455571",
    soft="#29374e",
    accent="#3567db",
    hover="#2959c9",
    pressed="#2149aa",
    focus="#96b8ff",
    tint="#293e66",
    danger="#ff97a2",
    success="#67d9b4",
    warning="#ffcb79",
    disabled="#8594ac",
)


def apply_theme(app, mode="light"):
    c = {"light": LIGHT, "dark": DARK}[mode]
    app.setProperty("desktopMode", mode)
    p = QPalette(QColor(c["panel"]))
    for role, key in [
        (QPalette.Window, "bg"),
        (QPalette.Base, "panel"),
        (QPalette.AlternateBase, "soft"),
        (QPalette.Button, "panel"),
        (QPalette.Text, "ink"),
        (QPalette.ButtonText, "ink"),
        (QPalette.WindowText, "ink"),
        (QPalette.Highlight, "accent"),
        (QPalette.PlaceholderText, "muted"),
    ]:
        p.setColor(role, QColor(c[key]))
    p.setColor(QPalette.HighlightedText, QColor("white"))
    app.setPalette(p)
    font = app.font()
    font.setFamilies(["Segoe UI", "Microsoft YaHei UI", "Noto Sans CJK SC"])
    font.setPointSize(10)
    app.setFont(font)
    app.setStyleSheet(STYLE % c)


STYLE = """
QWidget {color:%(ink)s}
QFrame[card=true] {background:%(panel)s;border:1px solid %(line)s;border-radius:10px}
QLabel[role=title] {font-size:24px;font-weight:700}
QLabel[role=heading] {font-size:16px;font-weight:600}
QLabel[role=muted] {color:%(muted)s}
QLabel[role=success] {color:%(success)s}
QLabel[role=warning] {color:%(warning)s}
QLabel[role=danger] {color:%(danger)s}
QPushButton,QLineEdit,QComboBox,QSpinBox {background:%(panel)s;border:1px solid %(line)s;border-radius:5px;min-height:24px;padding:3px 10px}
QPushButton {padding:3px 15px;font-weight:500}
QPushButton[role=text] {color:%(focus)s;border-color:transparent;background:transparent}
QPushButton[role=danger] {color:%(danger)s;border-color:%(danger)s}
QPushButton:hover:enabled {background:%(soft)s}
QPushButton:pressed:enabled,QPushButton:checked:enabled {background:%(tint)s;border-color:%(focus)s}
QPushButton[role=primary]:enabled {background:%(accent)s;color:white;border-color:%(accent)s}
QPushButton[role=primary]:enabled:hover {background:%(hover)s}
QPushButton[role=primary]:enabled:pressed {background:%(pressed)s}
QPushButton[role=primary]:enabled:focus {border-color:%(ink)s}
QLineEdit:read-only {background:%(soft)s}
QLineEdit:hover,QComboBox:hover,QSpinBox:hover {border-color:%(muted)s}
QPushButton:focus,QComboBox:focus,QComboBox:on,QLineEdit:focus,QSpinBox:focus {border-color:%(focus)s}
QLineEdit[invalid=true] {border-color:%(danger)s}
QComboBox[arrow=true] {combobox-popup:0;padding:5px 32px 5px 12px;border-radius:6px}
QComboBox[arrow=true]::drop-down {width:32px;border:none}
QComboBox[arrow=true]::down-arrow {image:none}
QComboBox[arrow=true] QLineEdit {border:none;padding:0;min-height:0;background:transparent}
QComboBox[arrow=true] QListView {background:%(panel)s;border:0;padding:0;outline:0;border-radius:0}
QComboBox[arrow=true] QScrollBar:vertical {background:transparent;width:10px;margin:0 0 0 4px}
QComboBox[arrow=true] QScrollBar::handle:vertical {background:%(line)s;min-height:24px;border-radius:3px}
QComboBox[arrow=true] QScrollBar::handle:vertical:hover {background:%(muted)s}
QComboBox[arrow=true] QScrollBar::add-line:vertical,QComboBox[arrow=true] QScrollBar::sub-line:vertical {height:0}
QComboBox[arrow=true] QScrollBar::add-page:vertical,QComboBox[arrow=true] QScrollBar::sub-page:vertical {background:transparent}
QAbstractItemView {background:%(panel)s;border:1px solid %(line)s;border-radius:6px;outline:0;selection-background-color:%(tint)s;selection-color:%(ink)s}
QListView::item {padding:4px 10px}
QListView::item:hover {background:%(soft)s}
QListView::item:selected {background:%(tint)s;color:%(ink)s}
QHeaderView::section {background:%(soft)s;border:0;padding:8px;color:%(muted)s}
QTabWidget::pane {border:0}
QTabBar::tab {padding:8px 16px;color:%(muted)s;border-bottom:2px solid transparent}
QTabBar::tab:selected {color:%(ink)s;border-bottom-color:%(focus)s}
QProgressBar {border:0;background:%(soft)s;border-radius:4px;height:8px}
QProgressBar::chunk {background:%(accent)s;border-radius:4px}
QPushButton:disabled,QComboBox:disabled,QLineEdit:disabled,QSpinBox:disabled {color:%(disabled)s;background:%(soft)s;border-color:%(line)s}
QCheckBox:disabled,QRadioButton:disabled {color:%(disabled)s}
QSpinBox[stepper=true]::up-button,QSpinBox[stepper=true]::down-button {width:22px;background:%(soft)s;border:1px solid %(line)s}
QSpinBox[stepper=true]::up-button:hover,QSpinBox[stepper=true]::down-button:hover {background:%(tint)s}
QCheckBox::indicator,QRadioButton::indicator {width:14px;height:14px}
QRadioButton::indicator {border:1px solid %(muted)s;border-radius:8px;background:%(panel)s}
QRadioButton::indicator:checked {border:5px solid %(focus)s;width:6px;height:6px;background:%(panel)s}
QToolTip {background:%(panel)s;color:%(ink)s;border:1px solid %(line)s;padding:5px}
"""
