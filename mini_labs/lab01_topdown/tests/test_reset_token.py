from datetime import datetime, timedelta, timezone

import pytest

from labkit import load

rt = load(__file__, "reset_token")


class FakeClock:
    """Đồng hồ giả: test tự 'tua' thời gian thay vì phải chờ thật."""

    def __init__(self) -> None:
        self.now = datetime(2026, 1, 1, 9, 0, tzinfo=timezone.utc)

    def __call__(self) -> datetime:
        return self.now

    def advance(self, minutes: int) -> None:
        self.now += timedelta(minutes=minutes)


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def service(clock):
    return rt.ResetTokenService(clock=clock)


def test_issue_returns_new_token_each_time(service):
    first = service.issue("an@example.com")
    second = service.issue("binh@example.com")
    assert first and second
    assert first != second


def test_verify_returns_normalized_email(service):
    token = service.issue("  An@Example.COM ")
    assert service.verify(token) == "an@example.com"


def test_unknown_token_is_invalid(service):
    with pytest.raises(rt.InvalidTokenError):
        service.verify("khong-ton-tai")


def test_token_still_valid_just_before_expiry(service, clock):
    token = service.issue("an@example.com")
    clock.advance(14)
    assert service.verify(token) == "an@example.com"


def test_token_expires_after_ttl(service, clock):
    token = service.issue("an@example.com")
    clock.advance(15)
    with pytest.raises(rt.ExpiredTokenError):
        service.verify(token)


def test_new_token_replaces_old_one(service):
    old = service.issue("an@example.com")
    new = service.issue("AN@example.com")
    with pytest.raises(rt.InvalidTokenError):
        service.verify(old)
    assert service.verify(new) == "an@example.com"


def test_new_token_does_not_affect_other_users(service):
    an_token = service.issue("an@example.com")
    service.issue("binh@example.com")
    assert service.verify(an_token) == "an@example.com"


def test_consume_works_only_once(service):
    token = service.issue("an@example.com")
    assert service.consume(token) == "an@example.com"
    with pytest.raises(rt.InvalidTokenError):
        service.consume(token)


def test_errors_share_a_common_base_class(service):
    with pytest.raises(rt.TokenError):
        service.verify("sai")
