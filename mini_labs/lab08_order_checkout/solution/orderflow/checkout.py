"""Facade Pattern (DIP + SoC): CheckoutService điều phối toàn bộ luồng đặt hàng."""

from __future__ import annotations

from dataclasses import dataclass

from .domain import (
    Email,
    Money,
    Order,
    OrderFailed,
    OrderId,
    OrderItem,
    OrderPlaced,
    PaymentError,
)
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
    """Facade điều phối: giữ kho -> tính tiền -> thanh toán -> lưu -> phát sự kiện."""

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
        if not request.items:
            raise ValueError("Đơn hàng phải có ít nhất một sản phẩm")

        subtotal = self._calculate_subtotal(request.items)
        discount = self._discount_policy.calculate(subtotal)
        shipping_fee = self._shipping_strategy.calculate(
            subtotal, request.weight_kg, request.distance_km
        )
        total = subtotal - discount + shipping_fee

        order = Order(
            order_id=request.order_id,
            customer_email=request.customer_email,
            items=request.items,
            subtotal=subtotal,
            discount=discount,
            shipping_fee=shipping_fee,
            total=total,
        )

        with self._uow:
            for item in request.items:
                self._uow.inventory.reserve(item.sku, item.quantity)
            self._uow.orders.add(order)

            try:
                txn_id = self._payment_gateway.charge(order.order_id, order.total)
            except PaymentError as error:
                self._uow.rollback()
                self._event_bus.publish(
                    OrderFailed(
                        order_id=order.order_id,
                        customer_email=order.customer_email,
                        reason=str(error),
                    )
                )
                raise

            order.mark_paid(txn_id)
            self._uow.orders.update(order)
            self._uow.commit()

        self._event_bus.publish(
            OrderPlaced(
                order_id=order.order_id,
                customer_email=order.customer_email,
                total=order.total,
                transaction_id=txn_id,
            )
        )
        return order

    @staticmethod
    def _calculate_subtotal(items: tuple[OrderItem, ...]) -> Money:
        total = Money.zero()
        for item in items:
            total = total + item.line_total
        return total
