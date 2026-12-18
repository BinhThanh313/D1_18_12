"""Ghép tài xế gần nhất cho một yêu cầu đặt xe."""

from __future__ import annotations

import math
from collections.abc import Iterable
from dataclasses import dataclass

EARTH_RADIUS_KM = 6371.0


@dataclass(frozen=True)
class Driver:
    driver_id: str
    lat: float
    lng: float
    available: bool = True
    battery_percent: int = 100


def distance_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Khoảng cách đường chim bay giữa hai toạ độ (công thức Haversine)."""
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lng2 - lng1)
    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def find_nearest_driver(
    drivers: Iterable[Driver],
    lat: float,
    lng: float,
    max_km: float = 5.0,
    min_battery: int = 20,
) -> Driver | None:
    candidates = [
        (distance_km(lat, lng, driver.lat, driver.lng), driver)
        for driver in drivers
        if driver.available and driver.battery_percent >= min_battery
    ]
    in_range = [(distance, driver) for distance, driver in candidates if distance <= max_km]
    if not in_range:
        return None
    return min(in_range, key=lambda pair: pair[0])[1]
