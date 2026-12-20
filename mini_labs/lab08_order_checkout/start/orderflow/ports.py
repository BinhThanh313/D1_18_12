"""Tầng Ports (ISP + DIP): Các Protocol nhỏ gọn do phía sử dụng định nghĩa (đọc để nắm hợp đồng)."""

from __future__ import annotations

from types import TracebackType
from typing import Protocol

from .domain import Email, Money, Order, OrderId


class DiscountPolicy(Protocol):
    def calculate(self, subtotal: Money) -> Money: ...


class ShippingStrategy(Protocol):
    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money: ...


class PaymentGateway(Protocol):
    def charge(self, order_id: OrderId, amount: Money) -> str:
        """Thu tiền cho đơn hàng và trả về mã giao dịch."""
        ...


class OrderRepository(Protocol):
    def add(self, order: Order) -> None: ...

    def update(self, order: Order) -> None: ...

    def find_by_id(self, order_id: OrderId) -> Order | None: ...

    def list_by_email(self, email: Email) -> list[Order]: ...


class InventoryRepository(Protocol):
    def get_stock(self, sku: str) -> int: ...

    def set_stock(self, sku: str, quantity: int) -> None: ...

    def reserve(self, sku: str, quantity: int) -> None:
        """Trừ tồn kho; ném OutOfStockError nếu không đủ."""
        ...


class UnitOfWork(Protocol):
    @property
    def orders(self) -> OrderRepository: ...

    @property
    def inventory(self) -> InventoryRepository: ...

    def __enter__(self) -> UnitOfWork: ...

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None: ...

    def commit(self) -> None: ...

    def rollback(self) -> None: ...
