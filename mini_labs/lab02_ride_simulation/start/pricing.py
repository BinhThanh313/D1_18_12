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
    if distance_km < 0:
        raise ValueError("Quãng đường không được âm")
    extra_km = max(0.0, distance_km - OPENING_KM)
    return OPENING_FEE + extra_km * PRICE_PER_KM


def fixed_fare(distance_km: float) -> int:
    return round_up(raw_fare(distance_km))


def surge_multiplier(demand: int, supply: int) -> float:
    if supply <= 0:
        return MAX_SURGE
    return min(MAX_SURGE, max(MIN_SURGE, demand / supply))


def surge_fare(distance_km: float, demand: int, supply: int) -> int:
    return round_up(raw_fare(distance_km) * surge_multiplier(demand, supply))
