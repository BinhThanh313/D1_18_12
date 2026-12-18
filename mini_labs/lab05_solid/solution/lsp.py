"""L – Liskov Substitution: class con phải thay được class cha mà không làm sai chương trình."""

from __future__ import annotations

from abc import ABC, abstractmethod

# ---------- VI PHẠM ----------


class OldPayment:
    def pay(self, amount: int) -> str:
        return f"paid {amount}"

    def refund(self, transaction_id: str) -> str:
        return f"refunded {transaction_id}"


class OldGiftCardPayment(OldPayment):
    def refund(self, transaction_id: str) -> str:
        # Class cha hứa "có refund", class con lại phá lời hứa đó.
        raise NotImplementedError("Thẻ quà tặng không hoàn tiền được")


# ---------- TUÂN THỦ ----------


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int) -> str: ...


class RefundablePaymentMethod(PaymentMethod):
    @abstractmethod
    def refund(self, transaction_id: str) -> str: ...


class CardPayment(RefundablePaymentMethod):
    def pay(self, amount: int) -> str:
        return f"card paid {amount}"

    def refund(self, transaction_id: str) -> str:
        return f"card refunded {transaction_id}"


class WalletPayment(RefundablePaymentMethod):
    def pay(self, amount: int) -> str:
        return f"wallet paid {amount}"

    def refund(self, transaction_id: str) -> str:
        return f"wallet refunded {transaction_id}"


class GiftCardPayment(PaymentMethod):
    def pay(self, amount: int) -> str:
        return f"gift card paid {amount}"


def refund_all(methods: list[RefundablePaymentMethod], transaction_id: str) -> list[str]:
    return [method.refund(transaction_id) for method in methods]
