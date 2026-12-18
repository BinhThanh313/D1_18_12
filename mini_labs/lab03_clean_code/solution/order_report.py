"""Báo cáo các đơn hàng đã thanh toán của một khách hàng."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any

VAT_RATE = 0.1
VIP_DISCOUNT_RATE = 0.1
BULK_DISCOUNT_RATE = 0.05
BULK_DISCOUNT_THRESHOLD = 500_000
BILLABLE_STATUSES = frozenset({"paid", "shipped"})

Order = Mapping[str, Any]


def order_subtotal(order: Order) -> float:
    return sum(item["price"] * item["qty"] for item in order["items"])


def apply_discount(amount: float, customer_type: str) -> float:
    if customer_type == "vip":
        return amount - amount * VIP_DISCOUNT_RATE
    if amount > BULK_DISCOUNT_THRESHOLD:
        return amount - amount * BULK_DISCOUNT_RATE
    return amount


def with_vat(amount: float) -> float:
    return amount + amount * VAT_RATE


def order_total(order: Order, customer_type: str) -> float:
    return with_vat(apply_discount(order_subtotal(order), customer_type))


def build_order_report(orders: Iterable[Order], customer_type: str) -> list[str]:
    billable = [order for order in orders if order["status"] in BILLABLE_STATUSES]
    totals = [(order["id"], order_total(order, customer_type)) for order in billable]

    grand_total = sum(amount for _, amount in totals)
    average = grand_total / len(totals) if totals else 0

    lines = [f"{order_id}: {round(amount)}" for order_id, amount in totals]
    lines.append(f"TOTAL: {round(grand_total)}")
    lines.append(f"AVG: {round(average)}")
    return lines
