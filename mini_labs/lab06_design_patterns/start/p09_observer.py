"""9. Observer – phát sự kiện, ai quan tâm thì tự đăng ký nghe."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

Listener = Callable[[Any], None]


class EventBus:
    def __init__(self) -> None:
        self._listeners: dict[type, list[Listener]] = defaultdict(list)

    def subscribe(self, event_type: type, listener: Listener) -> None:
        # TODO 1: thêm listener vào danh sách của event_type
        raise NotImplementedError("TODO: subscribe")

    def unsubscribe(self, event_type: type, listener: Listener) -> None:
        # TODO 2: bỏ listener khỏi danh sách (không lỗi nếu chưa đăng ký)
        raise NotImplementedError("TODO: unsubscribe")

    def publish(self, event: object) -> int:
        """Gọi lần lượt các listener của đúng loại sự kiện; trả về số listener đã gọi."""
        # TODO 3: lấy danh sách theo type(event), gọi từng listener theo thứ tự đăng ký
        raise NotImplementedError("TODO: publish")


@dataclass(frozen=True)
class OrderPlaced:
    order_id: int
    email: str


@dataclass(frozen=True)
class OrderCancelled:
    order_id: int
