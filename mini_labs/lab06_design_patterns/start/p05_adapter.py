"""5. Adapter – dùng thư viện cũ qua interface của mình."""

from __future__ import annotations

from typing import Protocol


class LegacySmsClient:
    """Thư viện cũ, KHÔNG sửa được. Interface khác hẳn code mới."""

    def __init__(self) -> None:
        self.sent: list[tuple[str, str, int]] = []

    def send_text(self, phone: str, body: str, priority: int) -> int:
        """phone phải dạng 84xxxxxxxxx (chỉ có số). Trả về 0 nếu gửi được, 1 nếu sai định dạng."""
        if not (phone.startswith("84") and phone.isdigit()):
            return 1
        self.sent.append((phone, body, priority))
        return 0


class Notifier(Protocol):
    """Interface mà code mới mong đợi."""

    def send(self, to: str, message: str) -> bool: ...


def to_international(phone: str) -> str:
    """'0912 345 678' hoặc '+84912345678' -> '84912345678'."""
    # TODO 1: bỏ khoảng trắng, dấu chấm, dấu gạch; bỏ '+' ở đầu;
    #         nếu bắt đầu bằng '0' thì thay '0' bằng '84'
    raise NotImplementedError("TODO: to_international")


class LegacySmsAdapter:
    def __init__(self, client: LegacySmsClient) -> None:
        self._client = client

    def send(self, to: str, message: str) -> bool:
        # TODO 2: đổi số sang dạng quốc tế, gọi send_text với priority=1,
        #         trả về True nếu mã trả về là 0
        raise NotImplementedError("TODO: LegacySmsAdapter.send")
