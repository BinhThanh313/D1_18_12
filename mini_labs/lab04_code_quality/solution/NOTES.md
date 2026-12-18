# Lời giải Lab 04 – Ai bắt được lỗi nào

| # | Hàm | Lỗi | mypy | Ruff | Test |
| --- | --- | --- | --- | --- | --- |
| 1 | (đầu file) | `import os` không dùng | | F401 | |
| 2 | `restock` | Không xử lý trường hợp `find_product` trả `None` → `AttributeError` | `union-attr` | | `test_restock_unknown_sku` |
| 3 | `format_price` | Cộng `int` với `str` → `TypeError` | `operator` | | `test_format_price` |
| 4 | `low_stock_names` | `list` không có `.join` (phải là `", ".join(list)`) | `attr-defined` | | `test_low_stock_names...` |
| 5 | `low_stock_names` | Dùng `<` thay vì `<=` như mô tả | | | **Chỉ test bắt được** |
| 6 | `inventory_value` | Quên `return` → hàm trả `None` | `return` (Missing return statement) | | `test_inventory_value` |
| 7 | `add_to_cart` | Tham số mặc định là list, dùng chung giữa các lần gọi | | B006 | `test_add_to_cart_creates_new_cart_each_time` |

## Rút ra

- **mypy** bắt lỗi về kiểu: gọi thuộc tính trên giá trị có thể là `None`, cộng sai kiểu, quên `return`. Lỗi 2 đặc biệt nguy hiểm vì chỉ xảy ra khi SKU sai, test tay rất dễ bỏ qua.
- **Ruff** bắt lỗi về thói quen và cạm bẫy của ngôn ngữ: import thừa, tham số mặc định có thể thay đổi (mutable default).
- **Chỉ test** bắt được lỗi **nghiệp vụ** (lỗi 5): code đúng kiểu, đúng cú pháp, nhưng làm sai yêu cầu. Không công cụ nào biết yêu cầu là `<=`.
- Lỗi 5 nằm cùng hàm với lỗi 4 và chỉ lộ ra **sau khi** sửa lỗi 4: một lỗi có thể che lỗi khác.
- Ba công cụ bổ sung cho nhau, không thay thế nhau. Chạy cả ba trong CI.

## Ví dụ test dùng parametrize

```python
@pytest.mark.parametrize(
    ("price", "expected"),
    [
        (0, "0 VND"),
        (999, "999 VND"),
        (1_000, "1.000 VND"),
        (150_000, "150.000 VND"),
        (1_000_000, "1.000.000 VND"),
        (1_234_567, "1.234.567 VND"),
    ],
)
def test_format_price(price, expected):
    assert inv.format_price(price) == expected
```
