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
        self._orders = {order.order_id: order for order in orders or []}

    def get(self, order_id: int) -> Order | None:
        return self._orders.get(order_id)

    def save(self, order: Order) -> None:
        self._orders[order.order_id] = order


class OrderService:
    def __init__(self, orders: OrderRepository) -> None:
        self._orders = orders

    def mark_paid(self, order_id: int) -> Order:
        order = self._orders.get(order_id)
        if order is None:
            raise OrderNotFoundError(f"Không có đơn {order_id}")
        if order.status != "pending":
            raise InvalidOrderStateError(f"Đơn {order_id} đang ở trạng thái {order.status}")
        order.status = "paid"
        self._orders.save(order)
        return order
