"""Nạp code của lab từ thư mục solution/ (bài làm hoàn chỉnh) hoặc start/ (đề gốc).

Mỗi lab có cùng cấu trúc:

    labXX_ten/
        start/      <- đề gốc (giữ nguyên)
        solution/   <- bài làm hoàn chỉnh
        tests/      <- test dùng chung cho cả hai

Test gọi ``load(__file__, "ten_module")`` thay cho ``import`` thường,
nhờ vậy cùng một file test chạy được với cả hai thư mục, chọn bằng
``pytest --target=solution`` (mặc định) hoặc ``pytest --target=start``.
"""

from __future__ import annotations

import importlib
import importlib.util
import sys
from pathlib import Path
from types import ModuleType

TARGET = "solution"


def load(test_file: str, module_name: str) -> ModuleType:
    lab_dir = Path(test_file).resolve().parent.parent
    path = lab_dir / TARGET / f"{module_name}.py"
    unique_name = f"{lab_dir.name}.{TARGET}.{module_name}"

    if unique_name in sys.modules:
        return sys.modules[unique_name]

    spec = importlib.util.spec_from_file_location(unique_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Không tìm thấy {path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[unique_name] = module
    spec.loader.exec_module(module)
    return module


def load_package(
    test_file: str,
    package_name: str,
    submodule: str | None = None,
) -> ModuleType:
    """Nạp một package nhiều module từ thư mục solution/ hoặc start/.

    Hỗ trợ relative import (``from .domain import ...``) mà không cần sửa ``sys.path``.
    """
    lab_dir = Path(test_file).resolve().parent.parent
    pkg_dir = lab_dir / TARGET / package_name
    pkg_init = pkg_dir / "__init__.py"
    unique_pkg = f"{lab_dir.name}_{TARGET}_{package_name}"

    if unique_pkg not in sys.modules:
        spec = importlib.util.spec_from_file_location(
            unique_pkg,
            pkg_init,
            submodule_search_locations=[str(pkg_dir)],
        )
        if spec is None or spec.loader is None:
            raise ImportError(f"Không tìm thấy package {pkg_init}")
        package = importlib.util.module_from_spec(spec)
        sys.modules[unique_pkg] = package
        spec.loader.exec_module(package)

    if submodule is None:
        return sys.modules[unique_pkg]
    return importlib.import_module(f"{unique_pkg}.{submodule}")
