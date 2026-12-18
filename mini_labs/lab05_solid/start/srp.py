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


# ---------- TUÂN THỦ ----------


class InvoiceCalculator:
    def total(self, invoice: Invoice) -> int:
        return sum(line.price * line.qty for line in invoice.lines)


class InvoiceRenderer:
    def render(self, invoice: Invoice, total: int) -> str:
        rows = [f"- {line.name} x{line.qty}: {line.price * line.qty}" for line in invoice.lines]
        return "\n".join([f"Hoá đơn {invoice.number}", *rows, f"Tổng: {total}"])


class InvoiceSender:
    def __init__(self) -> None:
        self.outbox: list[tuple[str, str]] = []

    def send(self, to: str, text: str) -> None:
        self.outbox.append((to, text))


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
        total = self._calculator.total(invoice)
        text = self._renderer.render(invoice, total)
        self._sender.send(invoice.customer_email, text)
        return text
