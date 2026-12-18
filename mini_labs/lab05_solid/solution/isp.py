"""I – Interface Segregation: không ép class phụ thuộc vào method nó không dùng."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable
from typing import Protocol, runtime_checkable

# ---------- VI PHẠM ----------


class Machine(ABC):
    @abstractmethod
    def print_document(self, doc: str) -> str: ...

    @abstractmethod
    def scan_document(self, doc: str) -> str: ...

    @abstractmethod
    def fax_document(self, doc: str) -> str: ...


class OldSimplePrinter(Machine):
    def print_document(self, doc: str) -> str:
        return f"printed {doc}"

    def scan_document(self, doc: str) -> str:
        raise NotImplementedError("Máy in thường không scan được")

    def fax_document(self, doc: str) -> str:
        raise NotImplementedError("Máy in thường không fax được")


# ---------- TUÂN THỦ ----------


@runtime_checkable
class Printer(Protocol):
    def print_document(self, doc: str) -> str: ...


@runtime_checkable
class Scanner(Protocol):
    def scan_document(self, doc: str) -> str: ...


class SimplePrinter:
    def print_document(self, doc: str) -> str:
        return f"printed {doc}"


class OfficeMachine:
    def print_document(self, doc: str) -> str:
        return f"printed {doc}"

    def scan_document(self, doc: str) -> str:
        return f"scanned {doc}"


def print_all(printers: Iterable[Printer], doc: str) -> list[str]:
    return [printer.print_document(doc) for printer in printers]
