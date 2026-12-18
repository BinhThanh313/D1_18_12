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


# ---------- Họ VNPay ----------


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


class MomoGateway(PaymentGateway):
    def __init__(self) -> None:
        self._ids = itertools.count(1)

    def charge(self, amount: int) -> str:
        return f"MOMO-{next(self._ids)}"


class MomoRefundService(RefundService):
    def refund(self, transaction_id: str) -> bool:
        return transaction_id.startswith("MOMO-")


class MomoFactory(PaymentProviderFactory):
    def create_gateway(self) -> PaymentGateway:
        return MomoGateway()

    def create_refund_service(self) -> RefundService:
        return MomoRefundService()


# ---------- Code dùng: không biết đang làm việc với nhà cung cấp nào ----------


def checkout(factory: PaymentProviderFactory, amount: int) -> str:
    return factory.create_gateway().charge(amount)


def refund(factory: PaymentProviderFactory, transaction_id: str) -> bool:
    return factory.create_refund_service().refund(transaction_id)
