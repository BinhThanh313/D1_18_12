"""Observer Pattern (SRP + OCP): EventBus có unsubscribe và cô lập lỗi từng listener."""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeVar

EventT = TypeVar("EventT")


class EventBus:
    """Kênh phát sự kiện nội bộ: 1 listener lỗi không làm gián đoạn các listener khác."""

    def __init__(self) -> None:
        self._listeners: dict[type[object], list[Callable[[object], None]]] = {}

    def subscribe(
        self,
        event_type: type[EventT],
        handler: Callable[[EventT], None],
    ) -> Callable[[], None]:
        raise NotImplementedError("TODO: đăng ký handler và trả về hàm huỷ đăng ký")

    def unsubscribe(
        self,
        event_type: type[EventT],
        handler: Callable[[EventT], None],
    ) -> None:
        raise NotImplementedError("TODO: gỡ handler khỏi danh sách nếu tồn tại")

    def publish(self, event: object) -> list[Exception]:
        raise NotImplementedError(
            "TODO: gọi từng listener cho type(event), bắt Exception để cô lập lỗi và trả về danh sách lỗi"
        )
