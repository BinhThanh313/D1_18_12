"""Characterization test: khoá hành vi hiện tại để refactor không làm đổi kết quả."""

import pytest

from labkit import load

report = load(__file__, "order_report")


def build(orders, customer_type):
    # Chạy được cả trước và sau khi đổi tên proc -> build_order_report.
    function = getattr(report, "build_order_report", None) or report.proc
    return function(orders, customer_type)


ORDERS = [
    {
        "id": 1,
        "status": "paid",
        "items": [{"price": 200_000, "qty": 2}, {"price": 50_000, "qty": 1}],
    },
    {"id": 2, "status": "cancelled", "items": [{"price": 900_000, "qty": 1}]},
    {"id": 3, "status": "shipped", "items": [{"price": 300_000, "qty": 2}]},
    {"id": 4, "status": "pending", "items": [{"price": 100_000, "qty": 1}]},
    {"id": 5, "status": "paid", "items": [{"price": 123_457, "qty": 1}]},
]


def test_normal_customer_report():
    assert build(ORDERS, "normal") == [
        "1: 495000",
        "3: 627000",
        "5: 135803",
        "TOTAL: 1257803",
        "AVG: 419268",
    ]


def test_vip_customer_report():
    assert build(ORDERS, "vip") == [
        "1: 445500",
        "3: 594000",
        "5: 122222",
        "TOTAL: 1161722",
        "AVG: 387241",
    ]


def test_bulk_discount_only_above_threshold():
    exactly = [{"id": 1, "status": "paid", "items": [{"price": 500_000, "qty": 1}]}]
    above = [{"id": 1, "status": "paid", "items": [{"price": 500_001, "qty": 1}]}]
    assert build(exactly, "normal")[0] == "1: 550000"
    assert build(above, "normal")[0] == "1: 522501"


@pytest.mark.parametrize("orders", [[], [ORDERS[1], ORDERS[3]]])
def test_no_billable_orders(orders):
    assert build(orders, "normal") == ["TOTAL: 0", "AVG: 0"]
