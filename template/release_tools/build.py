import hashlib
import json
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path
from .config import APP, ARCHIVE, ROOT, SRC, PACKAGE, environment, run
from .compile import inventory, compile_modules


def tests(stage, source, label):
    env = environment(stage)
    env.update(
        PYTHONPATH=str(source),
        QT_QPA_PLATFORM="offscreen",
        PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
    )
    run(
        stage,
        label,
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "-p",
            "no:cacheprovider",
            "-o",
            "pythonpath=",
            ROOT / "tests",
        ],
        env=env,
    )


def bundle(stage, native, imports):
    entry = stage / "launcher.py"
    entry.write_text(
        f"from {PACKAGE}.app import main\nraise SystemExit(main())\n", encoding="utf8"
    )
    args = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--windowed",
        "--onedir",
        "--noupx",
        "--name",
        APP,
        "--paths",
        native,
        "--manifest",
        ROOT / "release_tools/windows.manifest",
    ]
    for name in imports:
        args.extend(["--hidden-import", name])
    run(stage, "bundle", [*args, entry])
    return stage / "dist" / APP


def audit(directory, modules):
    lib = directory / "_internal"
    for name in modules:
        base = lib.joinpath(*name.split("."))
        if (
            not list(base.parent.glob(base.name + ".*.pyd"))
            and not base.with_suffix(".pyd").exists()
        ):
            raise RuntimeError(f"缺少扩展 {name}")
    if list(directory.rglob("*.py")):
        raise RuntimeError("包内包含 Python 源文件")
    if not list(lib.rglob("qwindows.dll")):
        raise RuntimeError("缺少 Windows 平台插件")


def build():
    if sys.platform != "win32" or sys.maxsize < 2**32:
        raise RuntimeError("需要 Windows x64")
    (ROOT / "build").mkdir(exist_ok=True)
    stage = Path(tempfile.mkdtemp(dir=ROOT / "build"))
    modules, imports = inventory()
    tests(stage, SRC, "source")
    native = compile_modules(stage, modules)
    tests(stage, native, "compiled")
    package = bundle(stage, native, imports)
    audit(package, modules)
    archive = Path(
        shutil.make_archive(str(stage / ARCHIVE), "zip", package.parent, APP)
    )
    with zipfile.ZipFile(archive) as z:
        z.extractall(stage / "unpacked")
    unpacked = stage / "unpacked" / APP
    audit(unpacked, modules)
    env = environment(stage)
    env["QT_QPA_PLATFORM"] = "offscreen"
    run(
        stage, "smoke", [unpacked / (APP + ".exe"), "--self-check"], env=env, timeout=45
    )
    with archive.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    shutil.copyfile(archive, dist / archive.name)
    (dist / (archive.name + ".sha256")).write_text(f"{digest}  {archive.name}\n")
    (dist / (archive.name + ".json")).write_text(
        json.dumps(
            dict(
                sha256=digest,
                modules=modules,
                python=sys.version,
                checks=["source", "compiled", "audit", "unpacked", "smoke"],
            ),
            indent=2,
        )
    )
    print(dist / archive.name)
