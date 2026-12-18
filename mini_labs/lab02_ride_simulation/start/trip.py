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


# TODO 1: mỗi trạng thái được phép chuyển sang những trạng thái nào?
ALLOWED_TRANSITIONS: dict[TripStatus, set[TripStatus]] = {
    TripStatus.REQUESTED: set(),
    TripStatus.MATCHED: set(),
    TripStatus.IN_PROGRESS: set(),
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
        # TODO 2: chuyển không có trong ALLOWED_TRANSITIONS -> InvalidTransitionError
        #         (thông báo nên ghi rõ từ trạng thái nào sang trạng thái nào)
        # TODO 3: cập nhật self.status và thêm new_status vào self.history
        raise NotImplementedError("TODO: _move_to")
