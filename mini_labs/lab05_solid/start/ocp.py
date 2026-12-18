"""O – Open/Closed: mở để mở rộng, đóng với sửa đổi."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Protocol

# ---------- VI PHẠM: thêm loại mới phải sửa hàm cũ ----------


def discount_bad(kind: str, amount: float) -> float:
    """Trả về số tiền được giảm."""
    if kind == "percent":
        return amount * 0.1
    if kind == "fixed":
        return min(50_000, amount)
    return 0


# ---------- TUÂN THỦ ----------


class DiscountRule(Protocol):
    def apply(self, amount: float) -> float:
        """Trả về số tiền được giảm (không phải số tiền sau giảm)."""
        ...


@dataclass(frozen=True)
class PercentDiscount:
    rate: float

    def apply(self, amount: float) -> float:
        return amount * self.rate


@dataclass(frozen=True)
class FixedDiscount:
    value: float

    def apply(self, amount: float) -> float:
        return min(self.value, amount)


@dataclass(frozen=True)
class VipDiscount:
    rate: float = 0.15
    cap: float = 200_000

    def apply(self, amount: float) -> float:
        return min(amount * self.rate, self.cap)


@dataclass(frozen=True)
class BirthdayDiscount:
    """Bài thêm trong README: thêm loại mới mà không sửa dòng code cũ nào."""

    value: float = 50_000

    def apply(self, amount: float) -> float:
        return min(self.value, amount)


def checkout_total(amount: float, rules: Iterable[DiscountRule]) -> float:
    """KHÔNG sửa hàm này. Thêm loại giảm giá mới chỉ bằng class mới."""
    total_discount = sum(rule.apply(amount) for rule in rules)
    return max(0.0, amount - total_discount)
