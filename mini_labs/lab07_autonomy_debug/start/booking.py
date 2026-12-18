"""Đặt phòng họp."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


class BookingConflictError(Exception):
    pass


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime
    owner: str


def duration_minutes(booking: Booking) -> int:
    return (booking.end - booking.start).seconds // 60


def overlaps(a: Booking, b: Booking) -> bool:
    return a.start <= b.end and b.start <= a.end


class BookingCalendar:
    def __init__(self) -> None:
        self._bookings: list[Booking] = []

    def book(self, booking: Booking) -> None:
        if booking.end <= booking.start:
            raise ValueError("Giờ kết thúc phải sau giờ bắt đầu")
        for existing in self._bookings:
            if existing.room == booking.room and overlaps(existing, booking):
                raise BookingConflictError(
                    f"{booking.room} đã được {existing.owner} đặt "
                    f"{existing.start:%H:%M}-{existing.end:%H:%M}"
                )
        self._bookings.append(booking)

    def schedule_of(self, room: str) -> list[Booking]:
        result = [booking for booking in self._bookings if booking.room == room]
        return result.sort(key=lambda booking: booking.start)
