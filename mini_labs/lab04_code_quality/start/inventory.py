"""Quản lý kho đơn giản (đã sửa 7 lỗi, xem NOTES.md)."""

from __future__ import annotations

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
    if product is None:
        raise ProductNotFoundError(f"Không có sản phẩm {sku}")
    product.stock += quantity
    return product.stock


def format_price(price: int) -> str:
    """150000 -> '150.000 VND'."""
    return f"{price:,}".replace(",", ".") + " VND"


def low_stock_names(products: list[Product], threshold: int = 5) -> str:
    """Tên các sản phẩm có tồn kho <= threshold, xếp theo bảng chữ cái, nối bằng ', '."""
    names = sorted(product.name for product in products if product.stock <= threshold)
    return ", ".join(names)


def inventory_value(products: list[Product]) -> int:
    """Tổng giá trị hàng trong kho = tổng (giá x tồn kho)."""
    return sum(product.price * product.stock for product in products)


def add_to_cart(sku: str, cart: list[str] | None = None) -> list[str]:
    """Thêm SKU vào giỏ; không truyền giỏ thì tạo giỏ mới."""
    if cart is None:
        cart = []
    cart.append(sku)
    return cart
