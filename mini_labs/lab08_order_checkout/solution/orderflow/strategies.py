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
    """Không áp dụng giảm giá."""

    def calculate(self, subtotal: Money) -> Money:
        return Money.zero()


@dataclass(frozen=True)
class PercentDiscount:
    """Giảm theo phần trăm, có thể giới hạn mức giảm tối đa."""

    rate: float
    max_discount: Money | None = None

    def __post_init__(self) -> None:
        if not 0.0 <= self.rate <= 1.0:
            raise ValueError(f"Tỷ lệ giảm giá phải trong [0, 1], nhận: {self.rate}")

    def calculate(self, subtotal: Money) -> Money:
        raw = subtotal.multiply_rate(self.rate)
        if self.max_discount is not None:
            raw = raw.min_with(self.max_discount)
        return raw.min_with(subtotal)


@dataclass(frozen=True)
class FixedAmountDiscount:
    """Giảm số tiền cố định nếu đơn đạt mức tối thiểu."""

    amount: Money
    min_subtotal: Money = field(default_factory=Money.zero)

    def calculate(self, subtotal: Money) -> Money:
        if subtotal < self.min_subtotal:
            return Money.zero()
        return self.amount.min_with(subtotal)


def _validate_shipping_inputs(weight_kg: float, distance_km: float) -> None:
    if weight_kg < 0:
        raise ValueError(f"Khối lượng không được âm: {weight_kg}")
    if distance_km < 0:
        raise ValueError(f"Khoảng cách không được âm: {distance_km}")


class StandardShipping:
    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money:
        _validate_shipping_inputs(weight_kg, distance_km)
        return Money(STANDARD_BASE_FEE + round(STANDARD_PER_KM_FEE * distance_km))


class ExpressShipping:
    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money:
        _validate_shipping_inputs(weight_kg, distance_km)
        fee = (
            EXPRESS_BASE_FEE
            + round(EXPRESS_PER_KM_FEE * distance_km)
            + round(EXPRESS_PER_KG_FEE * weight_kg)
        )
        return Money(fee)


@dataclass(frozen=True)
class FreeShippingAbove:
    """Miễn phí ship khi subtotal đạt ngưỡng, ngược lại dùng chiến lược dự phòng."""

    threshold: Money
    fallback: ShippingStrategy

    def calculate(self, subtotal: Money, weight_kg: float, distance_km: float) -> Money:
        _validate_shipping_inputs(weight_kg, distance_km)
        if subtotal >= self.threshold:
            return Money.zero()
        return self.fallback.calculate(subtotal, weight_kg, distance_km)
