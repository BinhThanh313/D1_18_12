"""Contract Tests (LSP): Chạy chung một bộ test cho cả InMemoryUnitOfWork và SqliteUnitOfWork."""

import pytest

from labkit import load_package

domain = load_package(__file__, "orderflow", "domain")
repos = load_package(__file__, "orderflow", "repositories")

Money = domain.Money
Email = domain.Email
Order = domain.Order
OrderId = domain.OrderId
OrderItem = domain.OrderItem
OrderStatus = domain.OrderStatus


def _build_order(order_id: str, email: str = "an@example.com") -> Order:
    item = OrderItem(sku="LAPTOP", quantity=1, unit_price=Money(10_000_000))
    return Order(
        order_id=OrderId(order_id),
        customer_email=Email(email),
        items=(item,),
        subtotal=Money(10_000_000),
        discount=Money.zero(),
        shipping_fee=Money(30_000),
        total=Money(10_030_000),
    )


@pytest.fixture(params=["memory", "sqlite"])
def uow(request):
    initial = {"LAPTOP": 5, "MOUSE": 2}
    if request.param == "memory":
        unit = repos.InMemoryUnitOfWork(initial_stock=initial)
        yield unit
    else:
        unit = repos.SqliteUnitOfWork(database=":memory:", initial_stock=initial)
        yield unit
        unit.close()


def test_commit_persists_order_and_stock_changes(uow):
    order = _build_order("ORD-001")

    with uow:
        uow.inventory.reserve("LAPTOP", 2)
        uow.orders.add(order)
        order.mark_paid("TXN-1")
        uow.orders.update(order)
        uow.commit()

    assert uow.inventory.get_stock("LAPTOP") == 3
    loaded = uow.orders.find_by_id(OrderId("ORD-001"))
    assert loaded is not None
    assert loaded.status is OrderStatus.PAID
    assert loaded.transaction_id == "TXN-1"


def test_rollback_reverts_both_inventory_and_order_on_exception(uow):
    order = _build_order("ORD-ROLLBACK")

    with pytest.raises(RuntimeError, match="boom"), uow:
        uow.inventory.reserve("LAPTOP", 3)
        uow.orders.add(order)
        raise RuntimeError("boom")

    assert uow.inventory.get_stock("LAPTOP") == 5
    assert uow.orders.find_by_id(OrderId("ORD-ROLLBACK")) is None


def test_duplicate_order_id_raises_domain_error(uow):
    with uow:
        uow.orders.add(_build_order("ORD-DUP"))
        with pytest.raises(domain.DuplicateOrderError):
            uow.orders.add(_build_order("ORD-DUP"))
        uow.rollback()


def test_reserve_insufficient_stock_raises_out_of_stock(uow):
    with uow:
        with pytest.raises(domain.OutOfStockError):
            uow.inventory.reserve("MOUSE", 3)
        uow.rollback()

    assert uow.inventory.get_stock("MOUSE") == 2


def test_list_by_email_returns_orders_sorted_by_id(uow):
    with uow:
        uow.orders.add(_build_order("ORD-020", "a@shop.vn"))
        uow.orders.add(_build_order("ORD-005", "a@shop.vn"))
        uow.orders.add(_build_order("ORD-010", "b@shop.vn"))
        uow.commit()

    results = uow.orders.list_by_email(Email("a@shop.vn"))
    assert [o.order_id for o in results] == [OrderId("ORD-005"), OrderId("ORD-020")]
