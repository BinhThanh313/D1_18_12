"""6. Decorator – bọc đối tượng để thêm hành vi, không sửa class gốc."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Product:
    product_id: int
    name: str


class ProductRepository(Protocol):
    def find(self, product_id: int) -> Product | None: ...


class DatabaseProductRepository:
    """Giả lập database chậm; đếm số lần bị gọi. KHÔNG sửa class này."""

    def __init__(self, products: list[Product]) -> None:
        self._products = {product.product_id: product for product in products}
        self.calls = 0

    def find(self, product_id: int) -> Product | None:
        self.calls += 1
        return self._products.get(product_id)


class CachedProductRepository:
    def __init__(self, inner: ProductRepository) -> None:
        self._inner = inner
        self._cache: dict[int, Product | None] = {}

    def find(self, product_id: int) -> Product | None:
        # TODO 1: chưa có trong cache thì hỏi self._inner rồi lưu lại (kể cả kết quả None)
        raise NotImplementedError("TODO: CachedProductRepository.find")


class LoggingProductRepository:
    def __init__(self, inner: ProductRepository, log: list[str]) -> None:
        self._inner = inner
        self._log = log

    def find(self, product_id: int) -> Product | None:
        # TODO 2: gọi self._inner.find, ghi vào log dòng "find(<id>) -> <tên hoặc None>",
        #         trả về kết quả
        raise NotImplementedError("TODO: LoggingProductRepository.find")
