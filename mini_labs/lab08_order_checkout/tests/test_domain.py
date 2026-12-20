"""Test tầng Domain: Value Objects (Money, Email), OrderItem và máy trạng thái Order."""

import pytest

from labkit import load_package

domain = load_package(__file__, "orderflow", "domain")

Money = domain.Money
Email = domain.Email
Order = domain.Order
OrderId = domain.OrderId
OrderItem = domain.OrderItem
OrderStatus = domain.OrderStatus
InvalidOrderStateError = domain.InvalidOrderStateError


def test_money_rejects_negative_amount():
    with pytest.raises(ValueError):
        Money(-1)


def test_money_arithmetic_and_comparisons():
    a = Money(100_000)
    b = Money(35_000)

    assert a + b == Money(135_000)
    assert a - b == Money(65_000)
    assert a.min_with(b) == b
    assert a.multiply_rate(0.15) == Money(15_000)
    assert b < a


def test_money_subtraction_rejects_underflow():
    with pytest.raises(ValueError):
        _ = Money(10_000) - Money(20_000)


def test_money_multiply_rate_rejects_negative_rate():
    with pytest.raises(ValueError):
        Money(10_000).multiply_rate(-0.1)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("An@Example.COM", "an@example.com"),
        ("  binh.nguyen@shop.vn  ", "binh.nguyen@shop.vn"),
    ],
)
def test_email_normalizes_valid_addresses(raw, expected):
    assert Email(raw).address == expected


@pytest.mark.parametrize("bad_email", ["", "khong-co-at", "@domain.com", "user@", "user@localhost", "user@.vn"])
def test_email_rejects_invalid_addresses(bad_email):
    with pytest.raises(ValueError):
        Email(bad_email)


def test_order_item_calculates_line_total_and_validates():
    item = OrderItem(sku="SKU-1", quantity=3, unit_price=Money(50_000))
    assert item.line_total == Money(150_000)

    with pytest.raises(ValueError):
        OrderItem(sku="   ", quantity=1, unit_price=Money(10_000))
    with pytest.raises(ValueError):
        OrderItem(sku="SKU-1", quantity=0, unit_price=Money(10_000))


def _make_order():
    item = OrderItem(sku="BOOK-1", quantity=1, unit_price=Money(100_000))
    return Order(
        order_id=OrderId("ORD-001"),
        customer_email=Email("khach@example.com"),
        items=(item,),
        subtotal=Money(100_000),
        discount=Money.zero(),
        shipping_fee=Money(15_000),
        total=Money(115_000),
    )


def test_order_state_transitions_happy_path():
    order = _make_order()
    assert order.status is OrderStatus.PENDING

    order.mark_paid("TXN-999")
    assert order.status is OrderStatus.PAID
    assert order.transaction_id == "TXN-999"

    order.cancel()
    assert order.status is OrderStatus.CANCELLED


def test_order_rejects_invalid_state_transitions():
    order = _make_order()
    order.mark_failed()
    assert order.status is OrderStatus.FAILED

    with pytest.raises(InvalidOrderStateError):
        order.mark_paid("TXN-1")
    with pytest.raises(InvalidOrderStateError):
        order.cancel()
