"""1. Singleton – chỉ có một instance dùng chung."""

from __future__ import annotations

from typing import Any


class AppConfig:
    _instance: AppConfig | None = None
    _items: dict[str, Any]

    def __new__(cls) -> AppConfig:
        if cls._instance is None:
            instance = super().__new__(cls)
            instance._items = {"app_name": "Shop"}
            cls._instance = instance
        return cls._instance

    def get(self, key: str, default: Any = None) -> Any:
        return self._items.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self._items[key] = value

    @classmethod
    def reset_for_tests(cls) -> None:
        """Nhược điểm của Singleton: trạng thái toàn cục rò từ test này sang test khác,
        nên test phải tự xoá nó."""
        cls._instance = None


class Settings:
    def __init__(self) -> None:
        self.debug = False
        self.currency = "VND"


# Cách Pythonic: module chỉ được nạp một lần, nên biến cấp module đã là "singleton".
# Nơi khác dùng: from p01_singleton import settings
settings = Settings()
