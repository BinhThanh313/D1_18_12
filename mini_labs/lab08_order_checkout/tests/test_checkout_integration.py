"""Integration Tests: Toàn bộ luồng Checkout qua Composition Root (memory & sqlite)."""

import pytest

from labkit import load_package

domain = load_package(__file__, "orderflow", "domain")
strategies = load_package(__file__, "orderflow", "strategies")
adapters = load_package(__file__, "orderflow", "adapters")
checkout = load_package(__file__, "orderflow", "checkout")
bootstrap = load_package(__file__, "orderflow", "bootstrap")

Money = domain.Money
Email = domain.Email
OrderId = domain.OrderId
OrderItem = domain.OrderItem
OrderStatus = domain.OrderStatus
OrderPlaced = domain.OrderPlaced
OrderFailed = domain.OrderFailed


@pytest.mark.parametrize("storage", ["memory", "sqlite"])
def test_end_to_end_checkout_with_retry_discount_shipping_and_events(storage):
    # Arrange: 1 lần timeout rồi thành công; giảm 10% tối đa 50k; freeship từ 500k
    legacy_client = adapters.LegacyVnpayClient(
        responses=[
            {"code": "08", "message": "Network timeout"},
            {"code": "00", "txn_id": "VNP-SUCCESS-1"},
        ]
    )
    app = bootstrap.build_checkout_app(
        bootstrap.AppConfig(storage=storage, max_payment_retries=3),
        initial_stock={"KEYBOARD": 4, "MOUSE": 10},
        legacy_client=legacy_client,
        discount_policy=strategies.PercentDiscount(rate=0.10, max_discount=Money(50_000)),
        shipping_strategy=strategies.FreeShippingAbove(
            threshold=Money(500_000),
            fallback=strategies.StandardShipping(),
        ),
    )

    placed_events: list[OrderPlaced] = []
    app.event_bus.subscribe(OrderPlaced, placed_events.append)

    request = checkout.CheckoutRequest(
        order_id=OrderId("ORD-2026-01"),
        customer_email=Email("Khach@Shop.VN"),
        items=(
            OrderItem(sku="KEYBOARD", quantity=1, unit_price=Money(400_000)),
            OrderItem(sku="MOUSE", quantity=1, unit_price=Money(200_000)),
        ),
        weight_kg=1.5,
        distance_km=6.0,
    )

    # Act
    order = app.service.place_order(request)

    # Assert: subtotal=600k, discount=50k (capped), shipping=0 (freeship >= 500k), total=550k
    assert order.status is OrderStatus.PAID
    assert order.subtotal == Money(600_000)
    assert order.discount == Money(50_000)
    assert order.shipping_fee == Money.zero()
    assert order.total == Money(550_000)
    assert order.transaction_id == "VNP-SUCCESS-1"

    assert app.uow.inventory.get_stock("KEYBOARD") == 3
    assert app.uow.inventory.get_stock("MOUSE") == 9
    assert app.uow.orders.find_by_id(OrderId("ORD-2026-01")) is not None

    assert len(placed_events) == 1
    assert placed_events[0].transaction_id == "VNP-SUCCESS-1"
    assert any(entry.startswith("SUCCESS order=ORD-2026-01") for entry in app.audit_log)


@pytest.mark.parametrize("storage", ["memory", "sqlite"])
def test_payment_declined_rolls_back_inventory_and_emits_order_failed(storage):
    legacy_client = adapters.LegacyVnpayClient(
        responses=[{"code": "51", "message": "Card declined"}]
    )
    app = bootstrap.build_checkout_app(
        bootstrap.AppConfig(storage=storage, max_payment_retries=3),
        initial_stock={"HEADSET": 2},
        legacy_client=legacy_client,
    )

    placed_events: list[OrderPlaced] = []
    failed_events: list[OrderFailed] = []
    app.event_bus.subscribe(OrderPlaced, placed_events.append)
    app.event_bus.subscribe(OrderFailed, failed_events.append)

    request = checkout.CheckoutRequest(
        order_id=OrderId("ORD-FAIL-1"),
        customer_email=Email("khach@shop.vn"),
        items=(OrderItem(sku="HEADSET", quantity=2, unit_price=Money(300_000)),),
        weight_kg=0.5,
        distance_km=3.0,
    )

    with pytest.raises(domain.PaymentDeclinedError):
        app.service.place_order(request)

    # Không retry với lỗi declined, tồn kho được rollback hoàn toàn, không lưu đơn, phát OrderFailed
    assert len(legacy_client.calls) == 1
    assert app.uow.inventory.get_stock("HEADSET") == 2
    assert app.uow.orders.find_by_id(OrderId("ORD-FAIL-1")) is None
    assert placed_events == []
    assert len(failed_events) == 1
    assert failed_events[0].order_id == OrderId("ORD-FAIL-1")


def test_out_of_stock_prevents_payment_and_rolls_back_partial_reservations():
    legacy_client = adapters.LegacyVnpayClient()
    app = bootstrap.build_checkout_app(
        bootstrap.AppConfig(storage="sqlite"),
        initial_stock={"ITEM-A": 5, "ITEM-B": 1},
        legacy_client=legacy_client,
    )

    request = checkout.CheckoutRequest(
        order_id=OrderId("ORD-OOS"),
        customer_email=Email("khach@shop.vn"),
        items=(
            OrderItem(sku="ITEM-A", quantity=2, unit_price=Money(100_000)),
            OrderItem(sku="ITEM-B", quantity=3, unit_price=Money(100_000)),
        ),
        weight_kg=1.0,
        distance_km=2.0,
    )

    with pytest.raises(domain.OutOfStockError):
        app.service.place_order(request)

    # ITEM-A đã reserve trước đó phải được rollback về 5, và chưa hề gọi thanh toán
    assert app.uow.inventory.get_stock("ITEM-A") == 5
    assert app.uow.inventory.get_stock("ITEM-B") == 1
    assert legacy_client.calls == []
