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


# TODO 1: EconomyShipping: 10.000đ + 1.000đ/km; hàng nặng hơn 10 kg cộng thêm 20.000đ


STRATEGIES: dict[str, ShippingFeeStrategy] = {
    "standard": StandardShipping(),
    "express": ExpressShipping(),
    # TODO 2: đăng ký "economy"
}


class ShippingCalculator:
    def __init__(self, strategy: ShippingFeeStrategy) -> None:
        self._strategy = strategy

    def fee(self, weight_kg: float, distance_km: float) -> int:
        return self._strategy.calculate(weight_kg, distance_km)


def choose_strategy(name: str) -> ShippingFeeStrategy:
    # TODO 3: lấy từ STRATEGIES; tên không có thì ném ValueError (không phải KeyError)
    raise NotImplementedError("TODO: choose_strategy")


def cheapest(weight_kg: float, distance_km: float) -> tuple[str, int]:
    # TODO 4: tính phí với mọi chiến lược trong STRATEGIES, trả về (tên, phí) rẻ nhất.
    #         Không viết if/elif theo tên chiến lược.
    raise NotImplementedError("TODO: cheapest")
