"""4. Builder – lắp ráp đối tượng phức tạp từng bước, kiểm tra trước khi tạo."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Report:
    title: str
    columns: tuple[str, ...]
    date_from: date | None = None
    date_to: date | None = None
    limit: int | None = None


class ReportBuilder:
    def __init__(self) -> None:
        self._title = "Report"
        self._columns: tuple[str, ...] = ()
        self._date_from: date | None = None
        self._date_to: date | None = None
        self._limit: int | None = None

    def title(self, title: str) -> ReportBuilder:
        self._title = title
        return self

    def columns(self, *columns: str) -> ReportBuilder:
        self._columns = columns
        return self

    def between(self, date_from: date, date_to: date) -> ReportBuilder:
        self._date_from = date_from
        self._date_to = date_to
        return self

    def limit(self, rows: int) -> ReportBuilder:
        self._limit = rows
        return self

    def build(self) -> Report:
        if not self._columns:
            raise ValueError("Báo cáo cần ít nhất một cột")
        if self._date_from and self._date_to and self._date_from > self._date_to:
            raise ValueError("Ngày bắt đầu phải trước hoặc bằng ngày kết thúc")
        if self._limit is not None and self._limit <= 0:
            raise ValueError("limit phải lớn hơn 0")
        return Report(self._title, self._columns, self._date_from, self._date_to, self._limit)
