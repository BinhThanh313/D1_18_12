"""3. Abstract Factory – tạo trọn một "họ" đối tượng đi cùng nhau."""

from __future__ import annotations

import itertools
from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: int) -> str:
        """Trả về mã giao dịch."""


class RefundService(ABC):
    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        """Chỉ hoàn được giao dịch của cùng nhà cung cấp."""


class PaymentProviderFactory(ABC):
    @abstractmethod
    def create_gateway(self) -> PaymentGateway: ...

    @abstractmethod
    def create_refund_service(self) -> RefundService: ...


# ---------- Họ VNPay (ví dụ mẫu) ----------


class VnpayGateway(PaymentGateway):
    def __init__(self) -> None:
        self._ids = itertools.count(1)

    def charge(self, amount: int) -> str:
        return f"VNPAY-{next(self._ids)}"


class VnpayRefundService(RefundService):
    def refund(self, transaction_id: str) -> bool:
        return transaction_id.startswith("VNPAY-")


class VnpayFactory(PaymentProviderFactory):
    def create_gateway(self) -> PaymentGateway:
        return VnpayGateway()

    def create_refund_service(self) -> RefundService:
        return VnpayRefundService()


# ---------- Họ MoMo ----------
# TODO 1: MomoGateway – charge trả về "MOMO-1", "MOMO-2", ...
# TODO 2: MomoRefundService – chỉ hoàn được mã bắt đầu bằng "MOMO-"
# TODO 3: MomoFactory – tạo đúng hai sản phẩm của họ MoMo


# ---------- Code dùng: không biết đang làm việc với nhà cung cấp nào ----------


def checkout(factory: PaymentProviderFactory, amount: int) -> str:
    return factory.create_gateway().charge(amount)


def refund(factory: PaymentProviderFactory, transaction_id: str) -> bool:
    return factory.create_refund_service().refund(transaction_id)
