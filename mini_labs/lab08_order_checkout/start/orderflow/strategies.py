"""Strategy Pattern (OCP): Chính sách giảm giá và tính phí vận chuyển."""

from __future__ import annotations

from dataclasses import dataclass, field

from .domain import Money
from .ports import ShippingStrategy

STANDARD_BASE_FEE = 15_000
STANDARD_PER_KM_FEE = 2_000

EXPRESS_BASE_FEE = 30_000
EXPRESS_PER_KM_FEE = 4_000
EXPRESS_PER_KG_FEE = 5_000


class NoDiscount:
    def calculate(self, subtotal: Money) -> Money:
        return Money.zero()


@dataclass(frozen=True)
class PercentDiscount:
    rate: float
    max_discount: Money | None = None

    def __post_init__(self) -> None:
        raise NotImplementedError("TODO: kiểm tra 0.0 <= rate <= 1.0")

    def calculate(self, subtotal: Money) -> Money:
        raise NotImplementedError("TODO: tính subtotal * rate, áp dụng max_discount nếu có, không vượt subtotal")


@dataclass(frozen=True)
class FixedAmountDiscount:
    amount: Money
    min_subtotal: Money = field(default_factory=Money.zero)

    def calculate(self, subtotal: Money) -> Money:
        raise NotImplementedError("TODO: trả về 0 nếu subtotal < min_subtotal, ngược lại min(amount, subtotal)")


class StandardShipping:
    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money:
        raise NotImplementedError("TODO: validate >= 0, tính 15_000 + round(2_000 * distance_km)")


class ExpressShipping:
    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money:
        raise NotImplementedError(
            "TODO: validate >= 0, tính 30_000 + round(4_000 * distance_km) + round(5_000 * weight_kg)"
        )


@dataclass(frozen=True)
class FreeShippingAbove:
    threshold: Money
    fallback: ShippingStrategy

    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money:
        raise NotImplementedError("TODO: miễn phí khi subtotal >= threshold, ngược lại gọi fallback")
