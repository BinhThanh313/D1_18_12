import pytest

from labkit import load

m = load(__file__, "p07_facade")

PRICES = {"TS-01": 150_000, "QJ-02": 450_000}


def make_shop(payment_fails=False):
    parts = {
        "inventory": m.Inventory({"TS-01": 5, "QJ-02": 1}),
        "payment": m.PaymentService(always_fail=payment_fails),
        "shipping": m.ShippingService(),
        "mailer": m.Mailer(),
    }
    return m.CheckoutFacade(**parts, prices=PRICES), parts


def test_one_call_coordinates_every_subsystem():
    shop, parts = make_shop()
    order = shop.place_order("an@x.vn", {"TS-01": 2, "QJ-02": 1})

    assert order.amount == 750_000
    assert order.transaction_id == "TX-1"
    assert parts["inventory"].stock == {"TS-01": 3, "QJ-02": 0}
    assert parts["payment"].charges == [("an@x.vn", 750_000)]
    assert parts["shipping"].scheduled == [order.order_id]
    assert parts["mailer"].sent == [("an@x.vn", order.order_id)]


def test_order_ids_increase():
    shop, _ = make_shop()
    first = shop.place_order("an@x.vn", {"TS-01": 1})
    second = shop.place_order("binh@x.vn", {"TS-01": 1})
    assert (first.order_id, second.order_id) == (1, 2)


def test_out_of_stock_charges_nothing():
    shop, parts = make_shop()
    with pytest.raises(m.OutOfStockError):
        shop.place_order("an@x.vn", {"QJ-02": 2})
    assert parts["payment"].charges == []
    assert parts["shipping"].scheduled == []


def test_failed_payment_gives_stock_back():
    shop, parts = make_shop(payment_fails=True)
    with pytest.raises(m.PaymentFailedError):
        shop.place_order("an@x.vn", {"TS-01": 2})
    assert parts["inventory"].stock == {"TS-01": 5, "QJ-02": 1}
    assert parts["shipping"].scheduled == []
    assert parts["mailer"].sent == []
