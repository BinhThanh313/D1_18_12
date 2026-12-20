"""Adapter & Decorator Pattern: Cô lập SDK thanh toán cũ và bọc hành vi retry/logging."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from .domain import Money, OrderId
from .ports import PaymentGateway

VNPAY_SUCCESS_CODE = "00"
VNPAY_TIMEOUT_CODE = "08"


class LegacyVnpayClient:
    """Mô phỏng SDK bên thứ ba có interface cũ (giữ nguyên, không sửa)."""

    def __init__(self, responses: Sequence[dict[str, str]] | None = None) -> None:
        self._responses = list(responses) if responses is not None else []
        self.calls: list[tuple[int, str]] = []

    def pay(self, amount_vnd: int, ref_code: str) -> dict[str, str]:
        self.calls.append((amount_vnd, ref_code))
        if self._responses:
            return self._responses.pop(0)
        return {"code": VNPAY_SUCCESS_CODE, "txn_id": f"VNP-{ref_code}-{len(self.calls)}"}


class LegacyVnpayAdapter:
    """Adapter: Chuyển đổi LegacyVnpayClient sang PaymentGateway của tầng domain."""

    def __init__(self, client: LegacyVnpayClient) -> None:
        self._client = client

    def charge(self, order_id: OrderId, amount: Money) -> str:
        raise NotImplementedError(
            "TODO: gọi client.pay(), code '00' trả txn_id, '08' ném PaymentTransientError, "
            "mã lỗi khác ném PaymentDeclinedError"
        )


class RetryPaymentGateway:
    """Decorator: Thử lại khi gặp PaymentTransientError; không thử lại nếu bị từ chối."""

    def __init__(self, inner: PaymentGateway, max_attempts: int = 3) -> None:
        if max_attempts < 1:
            raise ValueError(f"max_attempts phải >= 1, nhận: {max_attempts}")
        self._inner = inner
        self._max_attempts = max_attempts

    def charge(self, order_id: OrderId, amount: Money) -> str:
        raise NotImplementedError("TODO: thử tối đa max_attempts lần khi gặp PaymentTransientError")


class LoggingPaymentGateway:
    """Decorator: Ghi nhận audit log START / SUCCESS / ERROR qua sink."""

    def __init__(
        self,
        inner: PaymentGateway,
        sink: Callable[[str], None] | None = None,
    ) -> None:
        self._inner = inner
        self._sink = sink

    def charge(self, order_id: OrderId, amount: Money) -> str:
        raise NotImplementedError(
            "TODO: ghi 'START ...', gọi inner.charge(), ghi 'SUCCESS ...' hoặc 'ERROR ...' rồi raise lại"
        )
