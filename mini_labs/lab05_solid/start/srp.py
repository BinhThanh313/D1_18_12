"""S – Single Responsibility: mỗi class chỉ có một lý do để thay đổi."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    name: str
    price: int
    qty: int


@dataclass(frozen=True)
class Invoice:
    number: str
    customer_email: str
    lines: list[Line]


# ---------- VI PHẠM: một class, ba lý do để thay đổi ----------


class InvoiceService:
    def __init__(self) -> None:
        self.outbox: list[tuple[str, str]] = []

    def process(self, invoice: Invoice) -> str:
        total = 0  # (1) cách tính tiền
        for line in invoice.lines:
            total += line.price * line.qty

        text = f"Hoá đơn {invoice.number}\n"  # (2) cách trình bày
        for line in invoice.lines:
            text += f"- {line.name} x{line.qty}: {line.price * line.qty}\n"
        text += f"Tổng: {total}"

        self.outbox.append((invoice.customer_email, text))  # (3) cách gửi
        return text


# ---------- TUÂN THỦ: bạn viết ----------


class InvoiceCalculator:
    def total(self, invoice: Invoice) -> int:
        # TODO: tổng price * qty của mọi dòng
        raise NotImplementedError("TODO: InvoiceCalculator.total")


class InvoiceRenderer:
    def render(self, invoice: Invoice, total: int) -> str:
        # TODO: tạo nội dung giống hệt InvoiceService.process
        raise NotImplementedError("TODO: InvoiceRenderer.render")


class InvoiceSender:
    def __init__(self) -> None:
        self.outbox: list[tuple[str, str]] = []

    def send(self, to: str, text: str) -> None:
        # TODO: thêm (to, text) vào outbox
        raise NotImplementedError("TODO: InvoiceSender.send")


class InvoiceWorkflow:
    """Điều phối ba phần trên; nhận chúng từ bên ngoài để dễ thay thế."""

    def __init__(
        self,
        calculator: InvoiceCalculator,
        renderer: InvoiceRenderer,
        sender: InvoiceSender,
    ) -> None:
        self._calculator = calculator
        self._renderer = renderer
        self._sender = sender

    def process(self, invoice: Invoice) -> str:
        # TODO: tính tổng -> render -> gửi tới invoice.customer_email -> trả về nội dung
        raise NotImplementedError("TODO: InvoiceWorkflow.process")
