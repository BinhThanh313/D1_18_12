from datetime import datetime

import pytest

from labkit import load

bk = load(__file__, "booking")


def at(day, hour, minute=0):
    return datetime(2026, 3, day, hour, minute)


def booking(room, start, end, owner="an"):
    return bk.Booking(room, start, end, owner)


# ---------- Hành vi đang đúng (phải giữ xanh) ----------


def test_rejects_end_before_start():
    with pytest.raises(ValueError):
        bk.BookingCalendar().book(booking("Phòng A", at(2, 10), at(2, 9)))


def test_rejects_real_overlap():
    calendar = bk.BookingCalendar()
    calendar.book(booking("Phòng A", at(2, 9), at(2, 10)))
    with pytest.raises(bk.BookingConflictError):
        calendar.book(booking("Phòng A", at(2, 9, 30), at(2, 10, 30), owner="binh"))


def test_different_rooms_do_not_conflict():
    calendar = bk.BookingCalendar()
    calendar.book(booking("Phòng A", at(2, 9), at(2, 10)))
    calendar.book(booking("Phòng B", at(2, 9), at(2, 10)))


def test_duration_within_one_day():
    assert bk.duration_minutes(booking("Phòng A", at(2, 9), at(2, 10, 30))) == 90


# ---------- Ticket ----------


def test_bk1_back_to_back_bookings_are_allowed():
    calendar = bk.BookingCalendar()
    calendar.book(booking("Phòng A", at(2, 9), at(2, 10)))
    calendar.book(booking("Phòng A", at(2, 10), at(2, 11), owner="binh"))


def test_bk2_duration_over_several_days():
    seminar = booking("Hội trường", at(2, 8), at(4, 8))
    assert bk.duration_minutes(seminar) == 2 * 24 * 60


def test_bk3_schedule_is_sorted_by_start_time():
    calendar = bk.BookingCalendar()
    calendar.book(booking("Phòng A", at(2, 14), at(2, 15), owner="binh"))
    calendar.book(booking("Phòng A", at(2, 9), at(2, 10)))
    calendar.book(booking("Phòng B", at(2, 8), at(2, 9)))
    assert [b.owner for b in calendar.schedule_of("Phòng A")] == ["an", "binh"]


def test_bk3_empty_schedule_is_an_empty_list():
    assert bk.BookingCalendar().schedule_of("Phòng A") == []


def test_bk4_room_name_ignores_case_and_spaces():
    calendar = bk.BookingCalendar()
    calendar.book(booking("Phòng A", at(2, 9), at(2, 10)))
    with pytest.raises(bk.BookingConflictError):
        calendar.book(booking("phòng a ", at(2, 9), at(2, 10), owner="tuan"))


def test_bk4_schedule_ignores_case_and_spaces():
    calendar = bk.BookingCalendar()
    calendar.book(booking("Phòng A", at(2, 9), at(2, 10)))
    assert len(calendar.schedule_of("  PHÒNG A")) == 1
