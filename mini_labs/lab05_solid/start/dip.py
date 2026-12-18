"""D – Dependency Inversion: phụ thuộc vào abstraction, không vào implementation cụ thể."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass
class Order:
    order_id: int
    total: int
    status: str = "pending"


class OrderNotFoundError(Exception):
    pass


class InvalidOrderStateError(Exception):
    pass


# ---------- VI PHẠM ----------


class MySqlOrderRepository:
    def __init__(self) -> None:
        raise ConnectionError("Không kết nối được MySQL (lab này không có database)")


class OldOrderService:
    def __init__(self) -> None:
        # Tự tạo phụ thuộc cụ thể: muốn test cũng phải có MySQL thật.
        self._orders = MySqlOrderRepository()


# ---------- TUÂN THỦ ----------


class OrderRepository(Protocol):
    def get(self, order_id: int) -> Order | None: ...

    def save(self, order: Order) -> None: ...


class InMemoryOrderRepository:
    """Lưu đơn trong dict; dùng cho test và chạy thử."""

    def __init__(self, orders: list[Order] | None = None) -> None:
        # TODO 1: lưu các đơn vào một dict theo order_id
        raise NotImplementedError("TODO: InMemoryOrderRepository.__init__")

    def get(self, order_id: int) -> Order | None:
        # TODO 2
        raise NotImplementedError("TODO: get")

    def save(self, order: Order) -> None:
        # TODO 3
        raise NotImplementedError("TODO: save")


class OrderService:
    def __init__(self, orders: OrderRepository) -> None:
        self._orders = orders

    def mark_paid(self, order_id: int) -> Order:
        # TODO 4: không có đơn -> OrderNotFoundError
        #         status khác "pending" -> InvalidOrderStateError
        #         hợp lệ -> status = "paid", save, trả về đơn
        raise NotImplementedError("TODO: mark_paid")
