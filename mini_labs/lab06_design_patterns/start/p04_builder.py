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
        # TODO 1: lưu hai ngày, trả về self để gọi nối chuỗi được
        raise NotImplementedError("TODO: between")

    def limit(self, rows: int) -> ReportBuilder:
        # TODO 2: lưu số dòng, trả về self
        raise NotImplementedError("TODO: limit")

    def build(self) -> Report:
        # TODO 3: ném ValueError nếu:
        #   - chưa có cột nào
        #   - date_from > date_to
        #   - limit đã đặt nhưng <= 0
        # rồi tạo Report
        raise NotImplementedError("TODO: build")
