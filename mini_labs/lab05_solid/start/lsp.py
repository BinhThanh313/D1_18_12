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


# TODO 1: CardPayment và WalletPayment: thanh toán VÀ hoàn tiền được.
#         pay trả về "card paid {amount}" / "wallet paid {amount}"
#         refund trả về "card refunded {transaction_id}" / "wallet refunded {transaction_id}"
# TODO 2: GiftCardPayment: chỉ thanh toán được, trả về "gift card paid {amount}".
#         Chọn class cha sao cho nó KHÔNG phải cài refund.


def refund_all(methods: list[RefundablePaymentMethod], transaction_id: str) -> list[str]:
    # TODO 3: gọi refund trên từng phương thức, không cần kiểm tra isinstance
    raise NotImplementedError("TODO: refund_all")
