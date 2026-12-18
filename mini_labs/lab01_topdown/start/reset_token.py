"""Dịch vụ token đặt lại mật khẩu (TASK-1 trong mindmap)."""

from __future__ import annotations

import hashlib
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


def _hash(token: str) -> str:
    # Chỉ lưu mã băm: lộ dữ liệu lưu trữ cũng không suy ra được token gốc.
    return hashlib.sha256(token.encode()).hexdigest()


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
        self._records: dict[str, _Record] = {}  # khoá: mã băm của token

    def issue(self, email: str) -> str:
        normalized = email.strip().lower()
        self._records = {
            key: record for key, record in self._records.items() if record.email != normalized
        }
        token = self._token_factory()
        self._records[_hash(token)] = _Record(normalized, self._clock() + self._ttl)
        return token

    def verify(self, token: str) -> str:
        record = self._find_usable(token)
        return record.email

    def consume(self, token: str) -> str:
        record = self._find_usable(token)
        record.used = True
        return record.email

    def _find_usable(self, token: str) -> _Record:
        record = self._records.get(_hash(token))
        if record is None or record.used:
            raise InvalidTokenError("Token không hợp lệ")
        if self._clock() >= record.expires_at:
            raise ExpiredTokenError("Token đã hết hạn")
        return record
