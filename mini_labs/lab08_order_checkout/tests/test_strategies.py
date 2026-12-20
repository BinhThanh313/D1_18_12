"""Test Strategy Pattern (OCP): DiscountPolicy và ShippingStrategy."""

import pytest

from labkit import load_package

domain = load_package(__file__, "orderflow", "domain")
strategies = load_package(__file__, "orderflow", "strategies")

Money = domain.Money


def test_no_discount_always_returns_zero():
    policy = strategies.NoDiscount()
    assert policy.calculate(Money(500_000)) == Money.zero()


def test_percent_discount_applies_cap_and_validates_rate():
    policy = strategies.PercentDiscount(rate=0.2, max_discount=Money(50_000))

    assert policy.calculate(Money(100_000)) == Money(20_000)
    assert policy.calculate(Money(500_000)) == Money(50_000)

    with pytest.raises(ValueError):
        strategies.PercentDiscount(rate=1.5)


def test_fixed_amount_discount_respects_min_subtotal_and_never_exceeds_subtotal():
    policy = strategies.FixedAmountDiscount(amount=Money(40_000), min_subtotal=Money(100_000))

    assert policy.calculate(Money(99_000)) == Money.zero()
    assert policy.calculate(Money(100_000)) == Money(40_000)

    huge = strategies.FixedAmountDiscount(amount=Money(200_000))
    assert huge.calculate(Money(80_000)) == Money(80_000)


def test_standard_and_express_shipping_fees():
    standard = strategies.StandardShipping()
    express = strategies.ExpressShipping()

    assert standard.calculate(Money(200_000), weight_kg=2.0, distance_km=5.0) == Money(25_000)
    assert express.calculate(Money(200_000), weight_kg=2.0, distance_km=5.0) == Money(60_000)

    with pytest.raises(ValueError):
        standard.calculate(Money(100_000), weight_kg=-1.0, distance_km=5.0)


def test_free_shipping_above_delegates_to_fallback_below_threshold():
    strategy = strategies.FreeShippingAbove(
        threshold=Money(300_000),
        fallback=strategies.StandardShipping(),
    )

    assert strategy.calculate(Money(300_000), weight_kg=1.0, distance_km=10.0) == Money.zero()
    assert strategy.calculate(Money(250_000), weight_kg=1.0, distance_km=10.0) == Money(35_000)
