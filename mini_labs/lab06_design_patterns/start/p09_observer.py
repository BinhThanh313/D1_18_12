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
        self._listeners[event_type].append(listener)

    def unsubscribe(self, event_type: type, listener: Listener) -> None:
        if listener in self._listeners[event_type]:
            self._listeners[event_type].remove(listener)

    def publish(self, event: object) -> int:
        """Gọi lần lượt các listener của đúng loại sự kiện; trả về số listener đã gọi."""
        listeners = list(self._listeners[type(event)])
        for listener in listeners:
            listener(event)
        return len(listeners)


@dataclass(frozen=True)
class OrderPlaced:
    order_id: int
    email: str


@dataclass(frozen=True)
class OrderCancelled:
    order_id: int
