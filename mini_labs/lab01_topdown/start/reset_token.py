"""Dịch vụ token đặt lại mật khẩu (TASK-1 trong mindmap)."""

from __future__ import annotations

import secrets
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


class TokenError(Exception):
    """Lỗi chung của token."""


class InvalidTokenError(TokenError):
    """Token không tồn tại, đã bị thay thế hoặc đã dùng."""


class ExpiredTokenError(TokenError):
    """Token đã quá hạn."""


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def new_token() -> str:
    return secrets.token_urlsafe(32)


@dataclass
class _Record:
    email: str
    expires_at: datetime
    used: bool = False


class ResetTokenService:
    def __init__(
        self,
        clock: Callable[[], datetime] = utc_now,
        ttl: timedelta = timedelta(minutes=15),
        token_factory: Callable[[], str] = new_token,
    ) -> None:
        self._clock = clock
        self._ttl = ttl
        self._token_factory = token_factory
        self._records: dict[str, _Record] = {}  # khoá: token

    def issue(self, email: str) -> str:
        # TODO 1: chuẩn hoá email (bỏ khoảng trắng hai đầu, viết thường)
        # TODO 2: huỷ token cũ của cùng email (xoá khỏi self._records)
        # TODO 3: tạo token bằng self._token_factory(), lưu _Record với hạn = clock() + ttl
        raise NotImplementedError("TODO: issue")

    def verify(self, token: str) -> str:
        # TODO 4: không có token hoặc đã dùng -> InvalidTokenError
        # TODO 5: clock() >= expires_at -> ExpiredTokenError
        # TODO 6: hợp lệ -> trả về email
        raise NotImplementedError("TODO: verify")

    def consume(self, token: str) -> str:
        # TODO 7: gọi verify, đánh dấu used = True, trả về email
        raise NotImplementedError("TODO: consume")
