"""Contract test: CÙNG một bộ test chạy cho mọi bản OrderRepository.

Bản SQLite đã viết sẵn nên các test [sqlite] xanh ngay; bạn làm cho các test [memory] xanh theo.
"""

import sqlite3

import pytest

from labkit import load

m = load(__file__, "p10_repository")

ORDERS = [
    m.Order(3, user_id=1, total=300_000, status="paid"),
    m.Order(1, user_id=1, total=100_000, status="paid"),
    m.Order(2, user_id=1, total=200_000, status="cancelled"),
    m.Order(4, user_id=2, total=999_000, status="paid"),
]


@pytest.fixture(params=["sqlite", "memory"])
def repo(request):
    repository = (
        m.SqliteOrderRepository() if request.param == "sqlite" else m.InMemoryOrderRepository()
    )
    for order in ORDERS:
        repository.add(order)
    return repository


def test_find_by_id(repo):
    assert repo.find_by_id(2) == ORDERS[2]
    assert repo.find_by_id(99) is None


def test_paid_orders_are_filtered_and_sorted(repo):
    assert [o.order_id for o in repo.paid_orders_of(1)] == [1, 3]


def test_user_without_orders(repo):
    assert repo.paid_orders_of(42) == []


def test_duplicate_id_is_rejected(repo):
    with pytest.raises((ValueError, sqlite3.IntegrityError)):
        repo.add(m.Order(1, user_id=9, total=1, status="paid"))


def test_business_logic_works_with_any_repository(repo):
    assert m.OrderStats(repo).total_paid_by(1) == 400_000
