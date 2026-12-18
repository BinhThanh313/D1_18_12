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
    """Giả lập database chậm; đếm số lần bị gọi."""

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
        if product_id not in self._cache:
            self._cache[product_id] = self._inner.find(product_id)
        return self._cache[product_id]


class LoggingProductRepository:
    def __init__(self, inner: ProductRepository, log: list[str]) -> None:
        self._inner = inner
        self._log = log

    def find(self, product_id: int) -> Product | None:
        product = self._inner.find(product_id)
        self._log.append(f"find({product_id}) -> {product.name if product else None}")
        return product
