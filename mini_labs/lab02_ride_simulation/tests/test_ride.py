import pytest

from labkit import load

trip_mod = load(__file__, "trip")
matching = load(__file__, "matching")
pricing = load(__file__, "pricing")

Status = trip_mod.TripStatus


# ---------- Bài 1: máy trạng thái ----------


def new_trip():
    return trip_mod.Trip(trip_id=1, rider_id="rider-1")


def test_happy_path_records_full_history():
    trip = new_trip()
    trip.assign_driver("driver-7")
    trip.start()
    trip.complete()
    assert trip.status is Status.COMPLETED
    assert trip.driver_id == "driver-7"
    assert trip.history == [Status.REQUESTED, Status.MATCHED, Status.IN_PROGRESS, Status.COMPLETED]


def test_cannot_start_before_driver_is_matched():
    trip = new_trip()
    with pytest.raises(trip_mod.InvalidTransitionError):
        trip.start()
    assert trip.status is Status.REQUESTED


@pytest.mark.parametrize("steps", [[], ["assign_driver"]])
def test_can_cancel_before_trip_starts(steps):
    trip = new_trip()
    for step in steps:
        getattr(trip, step)("driver-7")
    trip.cancel("Đổi ý")
    assert trip.status is Status.CANCELLED
    assert trip.cancel_reason == "Đổi ý"


def test_cannot_cancel_trip_in_progress():
    trip = new_trip()
    trip.assign_driver("driver-7")
    trip.start()
    with pytest.raises(trip_mod.InvalidTransitionError):
        trip.cancel("Muốn xuống giữa đường")


def test_finished_trip_cannot_change_any_more():
    trip = new_trip()
    trip.assign_driver("driver-7")
    trip.start()
    trip.complete()
    for action in (trip.complete, trip.start):
        with pytest.raises(trip_mod.InvalidTransitionError):
            action()


# ---------- Bài 2: ghép tài xế ----------

PICKUP = (21.0285, 105.8542)  # Hồ Hoàn Kiếm


def driver(driver_id, d_lat, available=True, battery=80):
    return matching.Driver(driver_id, PICKUP[0] + d_lat, PICKUP[1], available, battery)


def test_picks_nearest_available_driver():
    drivers = [driver("far", 0.02), driver("near", 0.005), driver("mid", 0.01)]
    assert matching.find_nearest_driver(drivers, *PICKUP).driver_id == "near"


def test_skips_busy_driver():
    drivers = [driver("busy", 0.001, available=False), driver("free", 0.01)]
    assert matching.find_nearest_driver(drivers, *PICKUP).driver_id == "free"


def test_skips_low_battery_driver():
    drivers = [driver("low", 0.001, battery=10), driver("ok", 0.01, battery=20)]
    assert matching.find_nearest_driver(drivers, *PICKUP).driver_id == "ok"


def test_returns_none_when_everyone_is_out_of_range():
    drivers = [driver("far", 0.1)]  # khoảng 11 km
    assert matching.find_nearest_driver(drivers, *PICKUP, max_km=5) is None


def test_returns_none_for_empty_list():
    assert matching.find_nearest_driver([], *PICKUP) is None


# ---------- Bài 3: tính giá ----------


@pytest.mark.parametrize(
    ("distance", "expected"),
    [(0, 20_000), (1.5, 20_000), (2, 20_000), (5, 59_000), (5.3, 63_000)],
)
def test_fixed_fare(distance, expected):
    assert pricing.fixed_fare(distance) == expected


@pytest.mark.parametrize(
    ("demand", "supply", "multiplier"),
    [(5, 10, 1.0), (15, 10, 1.5), (30, 10, 2.5), (10, 0, 2.5)],
)
def test_surge_multiplier_is_clamped(demand, supply, multiplier):
    assert pricing.surge_multiplier(demand, supply) == pytest.approx(multiplier)


def test_surge_fare_rounds_after_multiplying():
    # 59.000 x 2,5 = 147.500 -> làm tròn lên 148.000
    assert pricing.surge_fare(5, demand=30, supply=10) == 148_000


def test_surge_fare_equals_fixed_fare_when_supply_is_enough():
    assert pricing.surge_fare(5, demand=5, supply=10) == pricing.fixed_fare(5)
