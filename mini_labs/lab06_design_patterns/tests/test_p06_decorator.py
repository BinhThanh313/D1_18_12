import pytest

from labkit import load

m = load(__file__, "p06_decorator")


@pytest.fixture
def database():
    return m.DatabaseProductRepository([m.Product(1, "Áo thun"), m.Product(2, "Quần jean")])


def test_cache_avoids_repeated_database_calls(database):
    repo = m.CachedProductRepository(database)
    assert repo.find(1).name == "Áo thun"
    assert repo.find(1).name == "Áo thun"
    assert database.calls == 1


def test_cache_also_remembers_missing_products(database):
    repo = m.CachedProductRepository(database)
    assert repo.find(99) is None
    assert repo.find(99) is None
    assert database.calls == 1


def test_logging_records_each_call(database):
    log = []
    repo = m.LoggingProductRepository(database, log)
    repo.find(2)
    repo.find(99)
    assert log == ["find(2) -> Quần jean", "find(99) -> None"]


def test_decorators_stack(database):
    log = []
    repo = m.LoggingProductRepository(m.CachedProductRepository(database), log)
    for _ in range(3):
        repo.find(1)
    assert len(log) == 3  # lớp ngoài thấy mọi lời gọi
    assert database.calls == 1  # lớp cache chặn bớt trước khi tới database
