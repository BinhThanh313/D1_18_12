"""Repository & Unit of Work (LSP + DIP): Bản InMemory (Fake) và bản SQLite (DB thật)."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import replace
from types import TracebackType

from .domain import (
    DuplicateOrderError,
    Email,
    Money,
    Order,
    OrderId,
    OrderItem,
    OrderStatus,
    OutOfStockError,
)


def _validate_stock_quantity(quantity: int, *, allow_zero: bool) -> None:
    if allow_zero and quantity < 0:
        raise ValueError(f"Tồn kho không được âm: {quantity}")
    if not allow_zero and quantity <= 0:
        raise ValueError(f"Số lượng giữ kho phải > 0: {quantity}")


# ---------- InMemory (Fake) ----------


class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._storage: dict[OrderId, Order] = {}

    def add(self, order: Order) -> None:
        if order.order_id in self._storage:
            raise DuplicateOrderError(f"Đơn hàng {order.order_id} đã tồn tại")
        self._storage[order.order_id] = replace(order)

    def update(self, order: Order) -> None:
        if order.order_id not in self._storage:
            raise KeyError(f"Không tìm thấy đơn hàng {order.order_id}")
        self._storage[order.order_id] = replace(order)

    def find_by_id(self, order_id: OrderId) -> Order | None:
        found = self._storage.get(order_id)
        return replace(found) if found is not None else None

    def list_by_email(self, email: Email) -> list[Order]:
        matched = [
            replace(order)
            for order in self._storage.values()
            if order.customer_email == email
        ]
        return sorted(matched, key=lambda o: str(o.order_id))

    def snapshot(self) -> dict[OrderId, Order]:
        return {order_id: replace(order) for order_id, order in self._storage.items()}

    def restore(self, data: dict[OrderId, Order]) -> None:
        self._storage = {order_id: replace(order) for order_id, order in data.items()}


class InMemoryInventoryRepository:
    def __init__(self, initial_stock: dict[str, int] | None = None) -> None:
        self._stock: dict[str, int] = dict(initial_stock or {})

    def get_stock(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def set_stock(self, sku: str, quantity: int) -> None:
        _validate_stock_quantity(quantity, allow_zero=True)
        self._stock[sku] = quantity

    def reserve(self, sku: str, quantity: int) -> None:
        _validate_stock_quantity(quantity, allow_zero=False)
        available = self.get_stock(sku)
        if available < quantity:
            raise OutOfStockError(
                f"SKU {sku!r} chỉ còn {available}, cần {quantity}"
            )
        self._stock[sku] = available - quantity

    def snapshot(self) -> dict[str, int]:
        return dict(self._stock)

    def restore(self, data: dict[str, int]) -> None:
        self._stock = dict(data)


class InMemoryUnitOfWork:
    """Unit of Work trong bộ nhớ có hỗ trợ snapshot/rollback giống giao dịch DB."""

    def __init__(self, initial_stock: dict[str, int] | None = None) -> None:
        self._orders = InMemoryOrderRepository()
        self._inventory = InMemoryInventoryRepository(initial_stock)
        self._orders_snap: dict[OrderId, Order] | None = None
        self._inventory_snap: dict[str, int] | None = None
        self._committed = False

    @property
    def orders(self) -> InMemoryOrderRepository:
        return self._orders

    @property
    def inventory(self) -> InMemoryInventoryRepository:
        return self._inventory

    def __enter__(self) -> InMemoryUnitOfWork:
        self._orders_snap = self._orders.snapshot()
        self._inventory_snap = self._inventory.snapshot()
        self._committed = False
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        if exc_type is not None or not self._committed:
            self.rollback()
        self._orders_snap = None
        self._inventory_snap = None

    def commit(self) -> None:
        self._committed = True

    def rollback(self) -> None:
        if self._orders_snap is not None:
            self._orders.restore(self._orders_snap)
        if self._inventory_snap is not None:
            self._inventory.restore(self._inventory_snap)
        self._committed = False


# ---------- SQLite (Database thật) ----------


def _serialize_items(items: tuple[OrderItem, ...]) -> str:
    payload = [
        {"sku": item.sku, "quantity": item.quantity, "unit_price": item.unit_price.amount_vnd}
        for item in items
    ]
    return json.dumps(payload)


def _deserialize_items(raw: str) -> tuple[OrderItem, ...]:
    parsed: list[dict[str, object]] = json.loads(raw)
    result: list[OrderItem] = []
    for entry in parsed:
        sku = str(entry["sku"])
        quantity = int(str(entry["quantity"]))
        unit_price = Money(int(str(entry["unit_price"])))
        result.append(OrderItem(sku=sku, quantity=quantity, unit_price=unit_price))
    return tuple(result)


def _row_to_order(row: tuple[str, str, str, int, int, int, int, str, str | None]) -> Order:
    return Order(
        order_id=OrderId(row[0]),
        customer_email=Email(row[1]),
        items=_deserialize_items(row[2]),
        subtotal=Money(row[3]),
        discount=Money(row[4]),
        shipping_fee=Money(row[5]),
        total=Money(row[6]),
        status=OrderStatus(row[7]),
        transaction_id=row[8],
    )


class SqliteOrderRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._db = connection

    def add(self, order: Order) -> None:
        try:
            self._db.execute(
                "INSERT INTO orders "
                "(order_id, customer_email, items_json, subtotal, discount, "
                "shipping_fee, total, status, transaction_id) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    str(order.order_id),
                    order.customer_email.address,
                    _serialize_items(order.items),
                    order.subtotal.amount_vnd,
                    order.discount.amount_vnd,
                    order.shipping_fee.amount_vnd,
                    order.total.amount_vnd,
                    order.status.value,
                    order.transaction_id,
                ),
            )
        except sqlite3.IntegrityError as error:
            raise DuplicateOrderError(f"Đơn hàng {order.order_id} đã tồn tại") from error

    def update(self, order: Order) -> None:
        cursor = self._db.execute(
            "UPDATE orders SET status = ?, transaction_id = ? WHERE order_id = ?",
            (order.status.value, order.transaction_id, str(order.order_id)),
        )
        if cursor.rowcount == 0:
            raise KeyError(f"Không tìm thấy đơn hàng {order.order_id}")

    def find_by_id(self, order_id: OrderId) -> Order | None:
        row = self._db.execute(
            "SELECT order_id, customer_email, items_json, subtotal, discount, "
            "shipping_fee, total, status, transaction_id "
            "FROM orders WHERE order_id = ?",
            (str(order_id),),
        ).fetchone()
        return _row_to_order(row) if row is not None else None

    def list_by_email(self, email: Email) -> list[Order]:
        rows = self._db.execute(
            "SELECT order_id, customer_email, items_json, subtotal, discount, "
            "shipping_fee, total, status, transaction_id "
            "FROM orders WHERE customer_email = ? ORDER BY order_id",
            (email.address,),
        ).fetchall()
        return [_row_to_order(row) for row in rows]


class SqliteInventoryRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._db = connection

    def get_stock(self, sku: str) -> int:
        row = self._db.execute(
            "SELECT quantity FROM inventory WHERE sku = ?",
            (sku,),
        ).fetchone()
        return int(row[0]) if row is not None else 0

    def set_stock(self, sku: str, quantity: int) -> None:
        _validate_stock_quantity(quantity, allow_zero=True)
        self._db.execute(
            "INSERT INTO inventory (sku, quantity) VALUES (?, ?) "
            "ON CONFLICT(sku) DO UPDATE SET quantity = excluded.quantity",
            (sku, quantity),
        )

    def reserve(self, sku: str, quantity: int) -> None:
        _validate_stock_quantity(quantity, allow_zero=False)
        available = self.get_stock(sku)
        if available < quantity:
            raise OutOfStockError(
                f"SKU {sku!r} chỉ còn {available}, cần {quantity}"
            )
        self._db.execute(
            "UPDATE inventory SET quantity = ? WHERE sku = ?",
            (available - quantity, sku),
        )


class SqliteUnitOfWork:
    """Unit of Work dùng giao dịch SQLite thật (BEGIN / COMMIT / ROLLBACK)."""

    def __init__(
        self,
        database: str = ":memory:",
        initial_stock: dict[str, int] | None = None,
    ) -> None:
        self._db = sqlite3.connect(database, isolation_level=None)
        self._init_schema()
        self._orders = SqliteOrderRepository(self._db)
        self._inventory = SqliteInventoryRepository(self._db)
        self._in_tx = False
        if initial_stock:
            for sku, qty in initial_stock.items():
                self._inventory.set_stock(sku, qty)

    def _init_schema(self) -> None:
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS orders ("
            "order_id TEXT PRIMARY KEY, "
            "customer_email TEXT NOT NULL, "
            "items_json TEXT NOT NULL, "
            "subtotal INTEGER NOT NULL, "
            "discount INTEGER NOT NULL, "
            "shipping_fee INTEGER NOT NULL, "
            "total INTEGER NOT NULL, "
            "status TEXT NOT NULL, "
            "transaction_id TEXT)"
        )
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS inventory ("
            "sku TEXT PRIMARY KEY, "
            "quantity INTEGER NOT NULL)"
        )

    @property
    def orders(self) -> SqliteOrderRepository:
        return self._orders

    @property
    def inventory(self) -> SqliteInventoryRepository:
        return self._inventory

    def __enter__(self) -> SqliteUnitOfWork:
        self._db.execute("BEGIN")
        self._in_tx = True
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        if self._in_tx:
            self.rollback()

    def commit(self) -> None:
        if self._in_tx:
            self._db.execute("COMMIT")
            self._in_tx = False

    def rollback(self) -> None:
        if self._in_tx:
            self._db.execute("ROLLBACK")
            self._in_tx = False

    def close(self) -> None:
        self._db.close()
