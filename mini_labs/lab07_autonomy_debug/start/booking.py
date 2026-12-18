"""Đặt phòng họp (đã sửa BK-1 tới BK-4, xem GIAI_THICH.md)."""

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


def normalize_room(room: str) -> str:
    return room.strip().casefold()


def duration_minutes(booking: Booking) -> int:
    return int((booking.end - booking.start).total_seconds() // 60)


def overlaps(a: Booking, b: Booking) -> bool:
    return a.start < b.end and b.start < a.end


class BookingCalendar:
    def __init__(self) -> None:
        self._bookings: list[Booking] = []

    def book(self, booking: Booking) -> None:
        if booking.end <= booking.start:
            raise ValueError("Giờ kết thúc phải sau giờ bắt đầu")
        room = normalize_room(booking.room)
        for existing in self._bookings:
            if normalize_room(existing.room) == room and overlaps(existing, booking):
                raise BookingConflictError(
                    f"{booking.room} đã được {existing.owner} đặt "
                    f"{existing.start:%H:%M}-{existing.end:%H:%M}"
                )
        self._bookings.append(booking)

    def schedule_of(self, room: str) -> list[Booking]:
        wanted = normalize_room(room)
        return sorted(
            (booking for booking in self._bookings if normalize_room(booking.room) == wanted),
            key=lambda booking: booking.start,
        )
