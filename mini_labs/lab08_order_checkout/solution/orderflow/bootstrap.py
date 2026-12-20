"""Composition Root (Pure DI): Lắp ráp toàn bộ phụ thuộc, không dùng Singleton."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .adapters import (
    LegacyVnpayAdapter,
    LegacyVnpayClient,
    LoggingPaymentGateway,
    RetryPaymentGateway,
)
from .checkout import CheckoutService
from .events import EventBus
from .ports import DiscountPolicy, PaymentGateway, ShippingStrategy, UnitOfWork
from .repositories import InMemoryUnitOfWork, SqliteUnitOfWork
from .strategies import NoDiscount, StandardShipping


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
    """Lắp ráp ứng dụng theo cấu hình; mọi phụ thuộc được truyền tường minh."""
    uow: UnitOfWork = (
        SqliteUnitOfWork(database=config.sqlite_path, initial_stock=initial_stock)
        if config.storage == "sqlite"
        else InMemoryUnitOfWork(initial_stock=initial_stock)
    )

    audit_log: list[str] = []
    client = legacy_client or LegacyVnpayClient()
    gateway: PaymentGateway = LegacyVnpayAdapter(client)
    gateway = RetryPaymentGateway(gateway, max_attempts=config.max_payment_retries)
    gateway = LoggingPaymentGateway(gateway, sink=audit_log.append)

    event_bus = EventBus()
    service = CheckoutService(
        uow=uow,
        payment_gateway=gateway,
        discount_policy=discount_policy or NoDiscount(),
        shipping_strategy=shipping_strategy or StandardShipping(),
        event_bus=event_bus,
    )
    return CheckoutApp(service=service, uow=uow, event_bus=event_bus, audit_log=audit_log)
