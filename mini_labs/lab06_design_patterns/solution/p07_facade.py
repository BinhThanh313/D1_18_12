"""7. Facade – một lời gọi đơn giản điều phối nhiều hệ thống con."""

from __future__ import annotations

import itertools
from dataclasses import dataclass

# ---------- Các hệ thống con ----------


class OutOfStockError(Exception):
    pass


class PaymentFailedError(Exception):
    pass


class Inventory:
    def __init__(self, stock: dict[str, int]) -> None:
        self.stock = dict(stock)

    def reserve(self, items: dict[str, int]) -> None:
        """Giữ hàng theo kiểu được ăn cả: thiếu một món thì không giữ món nào."""
        missing = [sku for sku, qty in items.items() if self.stock.get(sku, 0) < qty]
        if missing:
            raise OutOfStockError(f"Hết hàng: {', '.join(missing)}")
        for sku, qty in items.items():
            self.stock[sku] -= qty

    def release(self, items: dict[str, int]) -> None:
        for sku, qty in items.items():
            self.stock[sku] = self.stock.get(sku, 0) + qty


class PaymentService:
    def __init__(self, always_fail: bool = False) -> None:
        self.always_fail = always_fail
        self.charges: list[tuple[str, int]] = []

    def charge(self, email: str, amount: int) -> str:
        if self.always_fail:
            raise PaymentFailedError("Thẻ bị từ chối")
        self.charges.append((email, amount))
        return f"TX-{len(self.charges)}"


class ShippingService:
    def __init__(self) -> None:
        self.scheduled: list[int] = []

    def schedule(self, order_id: int) -> None:
        self.scheduled.append(order_id)


class Mailer:
    def __init__(self) -> None:
        self.sent: list[tuple[str, int]] = []

    def send_confirmation(self, email: str, order_id: int) -> None:
        self.sent.append((email, order_id))


@dataclass(frozen=True)
class Order:
    order_id: int
    email: str
    items: dict[str, int]
    amount: int
    transaction_id: str


# ---------- Facade ----------


class CheckoutFacade:
    def __init__(
        self,
        inventory: Inventory,
        payment: PaymentService,
        shipping: ShippingService,
        mailer: Mailer,
        prices: dict[str, int],
    ) -> None:
        self._inventory = inventory
        self._payment = payment
        self._shipping = shipping
        self._mailer = mailer
        self._prices = prices
        self._order_ids = itertools.count(1)

    def place_order(self, email: str, items: dict[str, int]) -> Order:
        self._inventory.reserve(items)
        amount = sum(self._prices[sku] * qty for sku, qty in items.items())
        try:
            transaction_id = self._payment.charge(email, amount)
        except PaymentFailedError:
            self._inventory.release(items)
            raise

        order = Order(next(self._order_ids), email, dict(items), amount, transaction_id)
        self._shipping.schedule(order.order_id)
        self._mailer.send_confirmation(email, order.order_id)
        return order
