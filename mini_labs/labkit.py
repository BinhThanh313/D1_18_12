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
