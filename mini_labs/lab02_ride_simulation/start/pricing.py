"""Hai cách tính giá: cố định và theo cung cầu. Số liệu chỉ để minh hoạ."""

from __future__ import annotations

import math

OPENING_FEE = 20_000  # cho OPENING_KM đầu tiên
OPENING_KM = 2.0
PRICE_PER_KM = 13_000
ROUND_TO = 1_000
MIN_SURGE = 1.0
MAX_SURGE = 2.5


def round_up(amount: float) -> int:
    """Làm tròn lên tới bội số của ROUND_TO."""
    return int(math.ceil(amount / ROUND_TO) * ROUND_TO)


def raw_fare(distance_km: float) -> float:
    # TODO 1: OPENING_FEE cho 2 km đầu, phần vượt tính PRICE_PER_KM mỗi km (chưa làm tròn)
    raise NotImplementedError("TODO: raw_fare")


def fixed_fare(distance_km: float) -> int:
    # TODO 2: làm tròn lên raw_fare
    raise NotImplementedError("TODO: fixed_fare")


def surge_multiplier(demand: int, supply: int) -> float:
    # TODO 3: demand / supply, kẹp trong [MIN_SURGE, MAX_SURGE]; supply == 0 -> MAX_SURGE
    raise NotImplementedError("TODO: surge_multiplier")


def surge_fare(distance_km: float, demand: int, supply: int) -> int:
    # TODO 4: raw_fare * hệ số, rồi mới làm tròn lên
    raise NotImplementedError("TODO: surge_fare")
