import pytest

from labkit import load

inv = load(__file__, "inventory")


@pytest.fixture
def products():
    return [
        inv.Product("TS-01", "Áo thun", 150_000, 3),
        inv.Product("QJ-02", "Quần jean", 450_000, 12),
        inv.Product("MU-03", "Mũ lưỡi trai", 90_000, 5),
        inv.Product("TT-04", "Tất", 20_000, 0),
    ]


def test_restock_increases_stock(products):
    assert inv.restock(products, "TS-01", 7) == 10


def test_restock_unknown_sku(products):
    with pytest.raises(inv.ProductNotFoundError):
        inv.restock(products, "KHONG-CO", 1)


# Bước 6 của lab: gộp các test dưới đây thành một test dùng @pytest.mark.parametrize
def test_format_price():
    assert inv.format_price(0) == "0 VND"
    assert inv.format_price(150_000) == "150.000 VND"
    assert inv.format_price(1_234_567) == "1.234.567 VND"


def test_low_stock_names_sorted_and_includes_threshold(products):
    assert inv.low_stock_names(products, threshold=5) == "Mũ lưỡi trai, Tất, Áo thun"


def test_low_stock_names_empty_when_all_in_stock(products):
    assert inv.low_stock_names(products, threshold=-1) == ""


def test_inventory_value(products):
    # 150.000x3 + 450.000x12 + 90.000x5 + 20.000x0
    assert inv.inventory_value(products) == 6_300_000


def test_inventory_value_of_empty_list():
    assert inv.inventory_value([]) == 0


def test_add_to_cart_creates_new_cart_each_time():
    first = inv.add_to_cart("TS-01")
    second = inv.add_to_cart("QJ-02")
    assert first == ["TS-01"]
    assert second == ["QJ-02"]


def test_add_to_cart_uses_given_cart():
    cart = ["TS-01"]
    assert inv.add_to_cart("QJ-02", cart) == ["TS-01", "QJ-02"]
