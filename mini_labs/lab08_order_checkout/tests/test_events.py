"""Test Observer Pattern (SRP + OCP): EventBus với unsubscribe và cô lập lỗi."""

from labkit import load_package

domain = load_package(__file__, "orderflow", "domain")
events = load_package(__file__, "orderflow", "events")

Money = domain.Money
Email = domain.Email
OrderId = domain.OrderId
OrderPlaced = domain.OrderPlaced


def _sample_event() -> OrderPlaced:
    return OrderPlaced(
        order_id=OrderId("ORD-77"),
        customer_email=Email("minh@shop.vn"),
        total=Money(250_000),
        transaction_id="TXN-77",
    )


def test_event_bus_notifies_all_subscribers_and_supports_unsubscribe():
    bus = events.EventBus()
    received_a: list[str] = []
    received_b: list[str] = []

    unsub_a = bus.subscribe(OrderPlaced, lambda e: received_a.append(str(e.order_id)))
    bus.subscribe(OrderPlaced, lambda e: received_b.append(str(e.order_id)))

    errors = bus.publish(_sample_event())
    assert errors == []
    assert received_a == ["ORD-77"]
    assert received_b == ["ORD-77"]

    unsub_a()
    bus.publish(_sample_event())
    assert received_a == ["ORD-77"]
    assert received_b == ["ORD-77", "ORD-77"]


def test_event_bus_isolates_listener_failures_and_returns_errors():
    bus = events.EventBus()
    called: list[str] = []

    def broken_listener(_event: OrderPlaced) -> None:
        raise RuntimeError("SMTP server down")

    def loyalty_listener(event: OrderPlaced) -> None:
        called.append(f"points:{event.order_id}")

    bus.subscribe(OrderPlaced, broken_listener)
    bus.subscribe(OrderPlaced, loyalty_listener)

    errors = bus.publish(_sample_event())

    assert len(errors) == 1
    assert isinstance(errors[0], RuntimeError)
    assert called == ["points:ORD-77"]
