# 清单示例

复制此目录到一个新目录，跳过 build、dist、缓存、虚拟环境与 egg-info。以下 PowerShell 命令在副本根目录执行。

~~~powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m desktop_demo
.\.venv\Scripts\python -m pytest -q
.\.venv\Scripts\python build_release.py
~~~

构建需要 Windows x64、MSVC C++ 工具和 Windows SDK。检查 dist 下的 ZIP、SHA256 和 JSON。程序只保存当前会话中的清单，空名称或重复名称会显示提示。

改名时同步调整 src 下的包目录、测试导入、pyproject.toml 中的名称和入口、release_tools/config.py 中的 PACKAGE 与 APP。替换 app.py 的窗口和 --self-check 后再构建。发布脚本默认只收集代码，数据文件和动态导入要在 release_tools/build.py 的 bundle 中列明。
