"""Adapter & Decorator Pattern: Cô lập SDK thanh toán cũ và bọc hành vi retry/logging."""

from __future__ import annotations

import logging
from collections.abc import Callable, Sequence

from .domain import Money, OrderId, PaymentDeclinedError, PaymentTransientError
from .ports import PaymentGateway

logger = logging.getLogger(__name__)

VNPAY_SUCCESS_CODE = "00"
VNPAY_TIMEOUT_CODE = "08"


class LegacyVnpayClient:
    """Mô phỏng SDK bên thứ ba có interface cũ (không sửa được trực tiếp)."""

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
        response = self._client.pay(amount_vnd=amount.amount_vnd, ref_code=str(order_id))
        code = response.get("code", "")
        if code == VNPAY_SUCCESS_CODE:
            txn_id = response.get("txn_id", "")
            if not txn_id:
                raise PaymentTransientError("Cổng thanh toán không trả về mã giao dịch")
            return txn_id

        message = response.get("message", f"Mã lỗi {code}")
        if code == VNPAY_TIMEOUT_CODE:
            raise PaymentTransientError(f"Cổng thanh toán tạm thời gián đoạn: {message}")
        raise PaymentDeclinedError(f"Thanh toán bị từ chối ({code}): {message}")


class RetryPaymentGateway:
    """Decorator: Thử lại khi gặp PaymentTransientError; không retry nếu declined."""

    def __init__(self, inner: PaymentGateway, max_attempts: int = 3) -> None:
        if max_attempts < 1:
            raise ValueError(f"max_attempts phải >= 1, nhận: {max_attempts}")
        self._inner = inner
        self._max_attempts = max_attempts

    def charge(self, order_id: OrderId, amount: Money) -> str:
        last_error: PaymentTransientError | None = None
        for _ in range(self._max_attempts):
            try:
                return self._inner.charge(order_id, amount)
            except PaymentTransientError as error:
                last_error = error
        assert last_error is not None
        raise last_error


class LoggingPaymentGateway:
    """Decorator: Ghi nhận audit log cho mọi lần thu tiền mà không sửa gateway gốc."""

    def __init__(
        self,
        inner: PaymentGateway,
        sink: Callable[[str], None] | None = None,
    ) -> None:
        self._inner = inner
        self._sink = sink

    def _record(self, entry: str) -> None:
        logger.info(entry)
        if self._sink is not None:
            self._sink(entry)

    def charge(self, order_id: OrderId, amount: Money) -> str:
        self._record(f"START order={order_id} amount={amount.amount_vnd}")
        try:
            txn_id = self._inner.charge(order_id, amount)
        except Exception as error:
            self._record(f"ERROR order={order_id} type={type(error).__name__}")
            raise
        self._record(f"SUCCESS order={order_id} txn={txn_id}")
        return txn_id
