import pytest

from labkit import load

m = load(__file__, "p08_strategy")


@pytest.mark.parametrize(
    ("name", "weight", "distance", "fee"),
    [
        ("standard", 2, 5, 25_000),
        ("express", 2, 5, 60_000),
        ("economy", 2, 5, 15_000),
        ("economy", 12, 5, 35_000),
    ],
)
def test_each_strategy(name, weight, distance, fee):
    calculator = m.ShippingCalculator(m.choose_strategy(name))
    assert calculator.fee(weight, distance) == fee


def test_unknown_strategy_raises_value_error():
    with pytest.raises(ValueError):
        m.choose_strategy("drone")


def test_cheapest_for_light_parcel():
    assert m.cheapest(2, 5) == ("economy", 15_000)


def test_cheapest_for_heavy_parcel_short_distance():
    # economy: 10.000 + 2.000 + 20.000 = 32.000 ; standard: 15.000 + 4.000 = 19.000
    assert m.cheapest(15, 2) == ("standard", 19_000)


def test_any_object_with_calculate_is_a_strategy():
    class FreeShipping:
        def calculate(self, weight_kg, distance_km):
            return 0

    assert m.ShippingCalculator(FreeShipping()).fee(100, 100) == 0
