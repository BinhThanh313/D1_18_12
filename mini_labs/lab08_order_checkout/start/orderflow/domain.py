"""Tầng Domain: Value Objects, Entities, Domain Events và Exceptions."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import NewType

OrderId = NewType("OrderId", str)


class DomainError(Exception):
    """Lỗi gốc của tầng nghiệp vụ."""


class OutOfStockError(DomainError):
    """Không đủ tồn kho cho sản phẩm."""


class DuplicateOrderError(DomainError):
    """Mã đơn hàng đã tồn tại."""


class InvalidOrderStateError(DomainError):
    """Chuyển trạng thái đơn hàng không hợp lệ."""


class PaymentError(DomainError):
    """Lỗi chung khi thanh toán."""


class PaymentTransientError(PaymentError):
    """Lỗi thanh toán tạm thời (timeout, mất kết nối) — có thể thử lại."""


class PaymentDeclinedError(PaymentError):
    """Thanh toán bị từ chối (không đủ tiền, thẻ lỗi) — không nên thử lại."""


@dataclass(frozen=True, order=True)
class Money:
    """Value Object biểu diễn số tiền VND không âm."""

    amount_vnd: int

    def __post_init__(self) -> None:
        raise NotImplementedError("TODO: kiểm tra amount_vnd >= 0, ném ValueError nếu âm")

    @classmethod
    def zero(cls) -> Money:
        return cls(0)

    def __add__(self, other: Money) -> Money:
        raise NotImplementedError("TODO: cộng hai giá trị Money")

    def __sub__(self, other: Money) -> Money:
        raise NotImplementedError("TODO: trừ Money, ném ValueError nếu kết quả âm")

    def min_with(self, other: Money) -> Money:
        raise NotImplementedError("TODO: trả về giá trị nhỏ hơn giữa self và other")

    def multiply_rate(self, rate: float) -> Money:
        raise NotImplementedError("TODO: kiểm tra rate >= 0, trả về Money(round(amount_vnd * rate))")


@dataclass(frozen=True)
class Email:
    """Value Object biểu diễn địa chỉ email đã chuẩn hoá và kiểm tra hợp lệ."""

    address: str

    def __post_init__(self) -> None:
        raise NotImplementedError(
            "TODO: strip + lower, kiểm tra có '@' với phần local khác rỗng và domain có '.' hợp lệ"
        )


class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class OrderItem:
    sku: str
    quantity: int
    unit_price: Money

    def __post_init__(self) -> None:
        if not self.sku.strip():
            raise ValueError("SKU không được để trống")
        if self.quantity <= 0:
            raise ValueError(f"Số lượng phải lớn hơn 0, nhận: {self.quantity}")

    @property
    def line_total(self) -> Money:
        return Money(self.unit_price.amount_vnd * self.quantity)


@dataclass
class Order:
    order_id: OrderId
    customer_email: Email
    items: tuple[OrderItem, ...]
    subtotal: Money
    discount: Money
    shipping_fee: Money
    total: Money
    status: OrderStatus = OrderStatus.PENDING
    transaction_id: str | None = None

    def mark_paid(self, transaction_id: str) -> None:
        raise NotImplementedError(
            "TODO: chỉ cho phép từ PENDING (ngược lại ném InvalidOrderStateError), "
            "kiểm tra transaction_id không rỗng"
        )

    def mark_failed(self) -> None:
        raise NotImplementedError("TODO: chỉ cho phép từ PENDING, ngược lại ném InvalidOrderStateError")

    def cancel(self) -> None:
        raise NotImplementedError(
            "TODO: chỉ cho phép từ PENDING hoặc PAID, ngược lại ném InvalidOrderStateError"
        )


@dataclass(frozen=True)
class OrderPlaced:
    order_id: OrderId
    customer_email: Email
    total: Money
    transaction_id: str


@dataclass(frozen=True)
class OrderFailed:
    order_id: OrderId
    customer_email: Email
    reason: str
