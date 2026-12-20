"""Facade Pattern (DIP + SoC): CheckoutService điều phối toàn bộ luồng đặt hàng."""

from __future__ import annotations

from dataclasses import dataclass

from .domain import Email, Order, OrderId, OrderItem
from .events import EventBus
from .ports import DiscountPolicy, PaymentGateway, ShippingStrategy, UnitOfWork


@dataclass(frozen=True)
class CheckoutRequest:
    order_id: OrderId
    customer_email: Email
    items: tuple[OrderItem, ...]
    weight_kg: float
    distance_km: float


class CheckoutService:
    """Facade điều phối: giữ kho -> tính tiền -> thanh toán -> lưu nguyên tử -> phát sự kiện."""

    def __init__(
        self,
        uow: UnitOfWork,
        payment_gateway: PaymentGateway,
        discount_policy: DiscountPolicy,
        shipping_strategy: ShippingStrategy,
        event_bus: EventBus,
    ) -> None:
        self._uow = uow
        self._payment_gateway = payment_gateway
        self._discount_policy = discount_policy
        self._shipping_strategy = shipping_strategy
        self._event_bus = event_bus

    def place_order(self, request: CheckoutRequest) -> Order:
        raise NotImplementedError(
            "TODO: kiểm tra items không rỗng; tính tiền bằng Strategy; trong 'with self._uow': "
            "reserve tồn kho, thêm Order, gọi payment_gateway.charge() (nếu PaymentError thì "
            "rollback, phát OrderFailed và raise lại); mark_paid, update, commit; phát OrderPlaced"
        )
