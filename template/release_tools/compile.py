"""编译应用模块，发布目录只保留扩展和包入口。"""

import ast
from importlib.machinery import EXTENSION_SUFFIXES
from pathlib import Path
import shutil
import sys

from .config import PACKAGES, run


def inventory():
    modules = []
    hidden = set()
    for pkg, root in PACKAGES.items():
        for path in sorted((root / pkg).rglob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf8"))
            rel = path.relative_to(root)
            if path.name == "__init__.py":
                if any(
                    isinstance(
                        n,
                        (
                            ast.ClassDef,
                            ast.FunctionDef,
                            ast.AsyncFunctionDef,
                            ast.Lambda,
                        ),
                    )
                    for n in ast.walk(tree)
                ):
                    raise ValueError(f"包初始化含业务定义：{path}")
            else:
                modules.append(".".join(rel.with_suffix("").parts))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    hidden.update(alias.name for alias in node.names)
                elif (
                    isinstance(node, ast.ImportFrom) and not node.level and node.module
                ):
                    hidden.add(node.module)
    hidden.discard("__future__")
    return modules, sorted(hidden.union(modules))


def compile_modules(stage, modules):
    native = stage / "native"
    for pkg, root in PACKAGES.items():
        for path in (root / pkg).rglob("*.py"):
            rel = path.relative_to(root)
            target = stage / "source" / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            if path.name == "__init__.py":
                (native / rel.parent).mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, native / rel)
    setup = stage / "setup_native.py"
    setup.write_text(
        f"""
from Cython.Build import cythonize
from Cython.Compiler import Options
from setuptools import Extension, setup
Options.docstrings = False
extensions = [Extension(name, ['source/' + name.replace('.', '/') + '.py'])
              for name in {modules!r}]
setup(name="desktop-native", packages=[], ext_modules=cythonize(extensions,
      build_dir="cython", compiler_directives=dict(language_level=3, annotation_typing=False,
      binding=True, boundscheck=True, wraparound=True, cdivision=False)))
""",
        encoding="utf8",
    )
    run(
        stage,
        "compile",
        [
            sys.executable,
            setup,
            "build_ext",
            "--build-lib",
            native,
            "--build-temp",
            "objects",
            "--parallel",
            "4",
        ],
    )
    for name in modules:
        base = native / Path(*name.split("."))
        if not any(Path(str(base) + suffix).is_file() for suffix in EXTENSION_SUFFIXES):
            raise RuntimeError(f"缺少编译模块 {name}")
    return native
