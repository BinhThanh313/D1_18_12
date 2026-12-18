from labkit import load

m = load(__file__, "p09_observer")


def test_listeners_are_called_in_subscription_order():
    calls = []
    bus = m.EventBus()
    bus.subscribe(m.OrderPlaced, lambda e: calls.append(f"email {e.email}"))
    bus.subscribe(m.OrderPlaced, lambda e: calls.append(f"stock {e.order_id}"))

    assert bus.publish(m.OrderPlaced(42, "an@x.vn")) == 2
    assert calls == ["email an@x.vn", "stock 42"]


def test_only_listeners_of_that_event_type_run():
    calls = []
    bus = m.EventBus()
    bus.subscribe(m.OrderPlaced, lambda e: calls.append("placed"))
    bus.subscribe(m.OrderCancelled, lambda e: calls.append("cancelled"))

    bus.publish(m.OrderCancelled(42))
    assert calls == ["cancelled"]


def test_unsubscribe():
    calls = []
    bus = m.EventBus()

    def listener(event):
        calls.append(event.order_id)

    bus.subscribe(m.OrderPlaced, listener)
    bus.unsubscribe(m.OrderPlaced, listener)
    bus.unsubscribe(m.OrderPlaced, listener)  # gọi lần hai không lỗi

    assert bus.publish(m.OrderPlaced(1, "an@x.vn")) == 0
    assert calls == []


def test_publisher_does_not_need_any_listener():
    assert m.EventBus().publish(m.OrderPlaced(1, "an@x.vn")) == 0


def test_adding_a_reaction_does_not_touch_the_publisher():
    def place_order(bus, order_id):
        # "Nơi phát": không biết, không import gì về email, kho, điểm thưởng...
        bus.publish(m.OrderPlaced(order_id, "an@x.vn"))

    points = []
    bus = m.EventBus()
    bus.subscribe(m.OrderPlaced, lambda e: points.append(e.order_id))
    place_order(bus, 7)
    assert points == [7]
