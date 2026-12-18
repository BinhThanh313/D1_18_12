"""Máy trạng thái của một chuyến đi."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class TripStatus(Enum):
    REQUESTED = "requested"
    MATCHED = "matched"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class InvalidTransitionError(Exception):
    pass


ALLOWED_TRANSITIONS: dict[TripStatus, set[TripStatus]] = {
    TripStatus.REQUESTED: {TripStatus.MATCHED, TripStatus.CANCELLED},
    TripStatus.MATCHED: {TripStatus.IN_PROGRESS, TripStatus.CANCELLED},
    TripStatus.IN_PROGRESS: {TripStatus.COMPLETED},
    TripStatus.COMPLETED: set(),
    TripStatus.CANCELLED: set(),
}


@dataclass
class Trip:
    trip_id: int
    rider_id: str
    status: TripStatus = TripStatus.REQUESTED
    driver_id: str | None = None
    cancel_reason: str | None = None
    history: list[TripStatus] = field(default_factory=lambda: [TripStatus.REQUESTED])

    def assign_driver(self, driver_id: str) -> None:
        self._move_to(TripStatus.MATCHED)
        self.driver_id = driver_id

    def start(self) -> None:
        self._move_to(TripStatus.IN_PROGRESS)

    def complete(self) -> None:
        self._move_to(TripStatus.COMPLETED)

    def cancel(self, reason: str) -> None:
        self._move_to(TripStatus.CANCELLED)
        self.cancel_reason = reason

    def _move_to(self, new_status: TripStatus) -> None:
        if new_status not in ALLOWED_TRANSITIONS[self.status]:
            raise InvalidTransitionError(
                f"Không thể chuyển từ {self.status.value} sang {new_status.value}"
            )
        self.status = new_status
        self.history.append(new_status)
