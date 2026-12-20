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
    """Thanh toán bị từ chối (không đủ tiền, thẻ lỗi) — không thử lại."""


@dataclass(frozen=True, order=True)
class Money:
    """Value Object tiền VND không âm (chống Primitive Obsession & lỗi float)."""

    amount_vnd: int

    def __post_init__(self) -> None:
        if self.amount_vnd < 0:
            raise ValueError(f"Số tiền không được âm: {self.amount_vnd}")

    @classmethod
    def zero(cls) -> Money:
        return cls(0)

    def __add__(self, other: Money) -> Money:
        return Money(self.amount_vnd + other.amount_vnd)

    def __sub__(self, other: Money) -> Money:
        if other.amount_vnd > self.amount_vnd:
            raise ValueError(
                f"Không thể trừ {other.amount_vnd} từ {self.amount_vnd}"
            )
        return Money(self.amount_vnd - other.amount_vnd)

    def min_with(self, other: Money) -> Money:
        return self if self.amount_vnd <= other.amount_vnd else other

    def multiply_rate(self, rate: float) -> Money:
        if rate < 0:
            raise ValueError(f"Tỷ lệ nhân không được âm: {rate}")
        return Money(round(self.amount_vnd * rate))


@dataclass(frozen=True)
class Email:
    """Value Object biểu diễn địa chỉ email đã chuẩn hoá và kiểm tra hợp lệ."""

    address: str

    def __post_init__(self) -> None:
        cleaned = self.address.strip().lower()
        local, sep, domain = cleaned.partition("@")
        invalid_domain = (
            "." not in domain or domain.startswith(".") or domain.endswith(".")
        )
        if not sep or not local or invalid_domain:
            raise ValueError(f"Email không hợp lệ: {self.address!r}")
        object.__setattr__(self, "address", cleaned)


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
        if self.status is not OrderStatus.PENDING:
            raise InvalidOrderStateError(
                f"Chỉ đơn PENDING mới thanh toán được, hiện tại: {self.status.value}"
            )
        if not transaction_id.strip():
            raise ValueError("Mã giao dịch không được để trống")
        self.status = OrderStatus.PAID
        self.transaction_id = transaction_id

    def mark_failed(self) -> None:
        if self.status is not OrderStatus.PENDING:
            raise InvalidOrderStateError(
                f"Chỉ đơn PENDING mới đánh dấu thất bại, hiện tại: {self.status.value}"
            )
        self.status = OrderStatus.FAILED

    def cancel(self) -> None:
        if self.status not in (OrderStatus.PENDING, OrderStatus.PAID):
            raise InvalidOrderStateError(
                f"Không thể huỷ đơn ở trạng thái: {self.status.value}"
            )
        self.status = OrderStatus.CANCELLED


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
