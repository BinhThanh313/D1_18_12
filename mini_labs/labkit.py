"""Nạp code của lab từ thư mục start/ hoặc solution/.

Mỗi lab có cùng cấu trúc:

    labXX_ten/
        start/      <- code của bạn (có TODO)
        solution/   <- lời giải để đối chiếu
        tests/      <- test dùng chung cho cả hai

Test gọi ``load(__file__, "ten_module")`` thay cho ``import`` thường,
nhờ vậy cùng một file test chạy được với cả hai thư mục, chọn bằng
``pytest --target=start`` (mặc định) hoặc ``pytest --target=solution``.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

TARGET = "start"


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
