"""Quản lý kho đơn giản. Module này có 7 lỗi cài sẵn."""

from __future__ import annotations

import os
from dataclasses import dataclass


class ProductNotFoundError(Exception):
    pass


@dataclass
class Product:
    sku: str
    name: str
    price: int  # VND
    stock: int


def find_product(products: list[Product], sku: str) -> Product | None:
    for product in products:
        if product.sku == sku:
            return product
    return None


def restock(products: list[Product], sku: str, quantity: int) -> int:
    """Nhập thêm hàng, trả về tồn kho mới. SKU không tồn tại -> ProductNotFoundError."""
    product = find_product(products, sku)
    product.stock += quantity
    return product.stock


def format_price(price: int) -> str:
    """150000 -> '150.000 VND'."""
    return price + " VND"


def low_stock_names(products: list[Product], threshold: int = 5) -> str:
    """Tên các sản phẩm có tồn kho <= threshold, xếp theo bảng chữ cái, nối bằng ', '."""
    names = []
    for product in products:
        if product.stock < threshold:
            names.append(product.name)
    names.sort()
    return names.join(", ")


def inventory_value(products: list[Product]) -> int:
    """Tổng giá trị hàng trong kho = tổng (giá x tồn kho)."""
    total = 0
    for product in products:
        total += product.price * product.stock


def add_to_cart(sku: str, cart: list[str] = []) -> list[str]:
    """Thêm SKU vào giỏ; không truyền giỏ thì tạo giỏ mới."""
    cart.append(sku)
    return cart
