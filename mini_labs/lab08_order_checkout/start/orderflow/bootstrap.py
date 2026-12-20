"""Composition Root (Pure DI): Nơi duy nhất lắp ráp toàn bộ phụ thuộc, không dùng Singleton."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .adapters import LegacyVnpayClient
from .checkout import CheckoutService
from .events import EventBus
from .ports import DiscountPolicy, ShippingStrategy, UnitOfWork


@dataclass(frozen=True)
class AppConfig:
    storage: Literal["memory", "sqlite"] = "memory"
    sqlite_path: str = ":memory:"
    max_payment_retries: int = 3


@dataclass(frozen=True)
class CheckoutApp:
    service: CheckoutService
    uow: UnitOfWork
    event_bus: EventBus
    audit_log: list[str]


def build_checkout_app(
    config: AppConfig,
    *,
    initial_stock: dict[str, int] | None = None,
    legacy_client: LegacyVnpayClient | None = None,
    discount_policy: DiscountPolicy | None = None,
    shipping_strategy: ShippingStrategy | None = None,
) -> CheckoutApp:
    raise NotImplementedError(
        "TODO: chọn InMemoryUnitOfWork hoặc SqliteUnitOfWork theo config.storage; "
        "lắp LegacyVnpayAdapter -> RetryPaymentGateway -> LoggingPaymentGateway; "
        "tạo EventBus và CheckoutService rồi trả về CheckoutApp"
    )
