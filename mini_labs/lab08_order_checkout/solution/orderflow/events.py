"""Observer Pattern (SRP + OCP): EventBus có unsubscribe và cô lập lỗi từng listener."""

from __future__ import annotations

import logging
from collections import defaultdict
from collections.abc import Callable
from typing import Any, TypeVar

logger = logging.getLogger(__name__)

EventT = TypeVar("EventT")
_AnyHandler = Callable[[Any], None]


class EventBus:
    """Kênh phát sự kiện nội bộ: lỗi ở 1 listener không chặn các listener khác."""

    def __init__(self) -> None:
        self._listeners: dict[type[object], list[_AnyHandler]] = defaultdict(list)

    def subscribe(
        self,
        event_type: type[EventT],
        handler: Callable[[EventT], None],
    ) -> Callable[[], None]:
        """Đăng ký listener và trả về hàm huỷ đăng ký."""
        self._listeners[event_type].append(handler)

        def _unsubscribe() -> None:
            self.unsubscribe(event_type, handler)

        return _unsubscribe

    def unsubscribe(
        self,
        event_type: type[EventT],
        handler: Callable[[EventT], None],
    ) -> None:
        handlers = self._listeners.get(event_type)
        if handlers is not None and handler in handlers:
            handlers.remove(handler)

    def publish(self, event: object) -> list[Exception]:
        """Phát sự kiện tới mọi listener đã đăng ký; trả về danh sách lỗi."""
        errors: list[Exception] = []
        for handler in list(self._listeners.get(type(event), ())):
            try:
                handler(event)
            except Exception as error:
                logger.warning(
                    "Event listener failed",
                    extra={"event_type": type(event).__name__, "error": str(error)},
                )
                errors.append(error)
        return errors
