"""10. Repository – tách logic truy xuất dữ liệu khỏi nghiệp vụ."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Order:
    order_id: int
    user_id: int
    total: int
    status: str


class OrderRepository(Protocol):
    def add(self, order: Order) -> None: ...

    def find_by_id(self, order_id: int) -> Order | None: ...

    def paid_orders_of(self, user_id: int) -> list[Order]:
        """Các đơn đã thanh toán của user, sắp theo order_id tăng dần."""
        ...


class SqliteOrderRepository:
    """Bản dùng database thật (SQLite trong bộ nhớ, có sẵn trong Python)."""

    def __init__(self, connection: sqlite3.Connection | None = None) -> None:
        self._db = connection or sqlite3.connect(":memory:")
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS orders ("
            "order_id INTEGER PRIMARY KEY, user_id INTEGER, total INTEGER, status TEXT)"
        )

    def add(self, order: Order) -> None:
        self._db.execute(
            "INSERT INTO orders (order_id, user_id, total, status) VALUES (?, ?, ?, ?)",
            (order.order_id, order.user_id, order.total, order.status),
        )

    def find_by_id(self, order_id: int) -> Order | None:
        row = self._db.execute(
            "SELECT order_id, user_id, total, status FROM orders WHERE order_id = ?", (order_id,)
        ).fetchone()
        return Order(*row) if row else None

    def paid_orders_of(self, user_id: int) -> list[Order]:
        rows = self._db.execute(
            "SELECT order_id, user_id, total, status FROM orders "
            "WHERE user_id = ? AND status = 'paid' ORDER BY order_id",
            (user_id,),
        ).fetchall()
        return [Order(*row) for row in rows]


class InMemoryOrderRepository:
    """Bản giả trong bộ nhớ: nhanh, không cần database, dùng cho test."""

    def __init__(self) -> None:
        self._orders: dict[int, Order] = {}

    def add(self, order: Order) -> None:
        if order.order_id in self._orders:
            raise ValueError(f"Đơn {order.order_id} đã tồn tại")
        self._orders[order.order_id] = order

    def find_by_id(self, order_id: int) -> Order | None:
        return self._orders.get(order_id)

    def paid_orders_of(self, user_id: int) -> list[Order]:
        return sorted(
            (o for o in self._orders.values() if o.user_id == user_id and o.status == "paid"),
            key=lambda o: o.order_id,
        )


class OrderStats:
    """Nghiệp vụ: chỉ biết OrderRepository, không biết SQL."""

    def __init__(self, orders: OrderRepository) -> None:
        self._orders = orders

    def total_paid_by(self, user_id: int) -> int:
        return sum(order.total for order in self._orders.paid_orders_of(user_id))
