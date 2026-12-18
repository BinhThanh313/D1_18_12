"""8. Strategy – đổi thuật toán lúc chạy, không cần chuỗi if/elif."""

from __future__ import annotations

from typing import Protocol


class ShippingFeeStrategy(Protocol):
    def calculate(self, weight_kg: float, distance_km: float) -> int: ...


class StandardShipping:
    def calculate(self, weight_kg: float, distance_km: float) -> int:
        return int(15_000 + 2_000 * distance_km)


class ExpressShipping:
    def calculate(self, weight_kg: float, distance_km: float) -> int:
        return int(30_000 + 4_000 * distance_km + 5_000 * weight_kg)


class EconomyShipping:
    HEAVY_KG = 10
    HEAVY_SURCHARGE = 20_000

    def calculate(self, weight_kg: float, distance_km: float) -> int:
        fee = 10_000 + 1_000 * distance_km
        if weight_kg > self.HEAVY_KG:
            fee += self.HEAVY_SURCHARGE
        return int(fee)


STRATEGIES: dict[str, ShippingFeeStrategy] = {
    "standard": StandardShipping(),
    "express": ExpressShipping(),
    "economy": EconomyShipping(),
}


class ShippingCalculator:
    def __init__(self, strategy: ShippingFeeStrategy) -> None:
        self._strategy = strategy

    def fee(self, weight_kg: float, distance_km: float) -> int:
        return self._strategy.calculate(weight_kg, distance_km)


def choose_strategy(name: str) -> ShippingFeeStrategy:
    try:
        return STRATEGIES[name]
    except KeyError:
        raise ValueError(f"Không có phương thức giao hàng '{name}'") from None


def cheapest(weight_kg: float, distance_km: float) -> tuple[str, int]:
    fees = {
        name: strategy.calculate(weight_kg, distance_km) for name, strategy in STRATEGIES.items()
    }
    name = min(fees, key=fees.__getitem__)
    return name, fees[name]
