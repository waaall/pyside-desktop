# PySide Desktop

双击 **start.cmd** 打开展示程序。默认用仓库根目录的 .venv，未找到时使用 py -3.12。当前示例基于 Windows x64 和 Qt Fusion。

首次安装可在仓库根目录运行以下 PowerShell 命令。

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -e "./template[dev]"
.\start.cmd
~~~

- [showcase](showcase/main.py) 提供按钮与操作、下拉框、输入与选择、表格与页签、对话框与反馈、颜色与排版六页示例。右上角切换主题。数据仅在内存中。
- [template](template/README.md) 可以单独复制。展示程序直接读取它的 [主题](template/src/desktop_demo/ui/theme.py) 和 [控件](template/src/desktop_demo/ui/widgets.py)，模板没有指向展示程序的依赖。
- 只想复用外观时，将模板的 ui 目录复制到项目包中。在创建 QApplication 后选择 Fusion 并调用 apply_theme(app, "light")。已有应用请先检查全局 QSS 与弹窗的影响。

## 开发顺序

1. [工程规范](docs/工程规范.md) 和 [架构设计](docs/架构设计.md) 用于确定职责与数据流。
2. [UI 设计语言](docs/UI设计语言.md) 和 [交互设计](docs/交互设计.md) 配合展示程序使用。
3. 复制模板，在独立目录运行一个用例，再按 [测试与验收](docs/测试与验收.md) 检查。
4. 按 [构建与发布](docs/构建与发布.md) 验证最终压缩包。

设计取材于 TrendDigitizer 的分层与明暗主题、modbus_dev 的控件细节，以及相机工作台的原生模块构建流程。三个项目均无需安装。
