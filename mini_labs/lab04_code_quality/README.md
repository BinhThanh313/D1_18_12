# Lab 04 – Code Quality: để công cụ bắt lỗi giúp bạn

Liên quan: mục 3.3 (tiêu chí Code Quality), 3.4 (Ruff, mypy, pytest), mục Static Analysis và Unit Testing.

**Mục tiêu:** thấy rõ mỗi công cụ bắt được loại lỗi nào, loại nào chỉ test mới bắt được.

**Thời gian gợi ý:** 60 phút.

`start/inventory.py` là module quản lý kho có **7 lỗi cài sẵn**. Đừng đọc code để tìm lỗi vội: hãy để công cụ làm trước.

## Các bước

1. Chạy test và ghi lại số test hỏng:

   ```powershell
   pytest lab04_code_quality
   ```

2. Chạy kiểm tra kiểu tĩnh. mypy **không chạy code** mà vẫn tìm ra lỗi:

   ```powershell
   mypy lab04_code_quality/start
   ```

3. Chạy linter:

   ```powershell
   ruff check lab04_code_quality/start
   ```

4. Điền bảng sau (chép vào ghi chú của bạn) trước khi sửa:

   | Lỗi | Hàm | mypy bắt? | Ruff bắt? | Chỉ test bắt? |
   | --- | --- | --- | --- | --- |
   | 1 | | | | |
   | ... | | | | |

5. Sửa đến khi cả ba lệnh đều sạch.

6. Viết lại `test_format_price` trong `tests/test_inventory.py` bằng `@pytest.mark.parametrize` để gộp nhiều trường hợp vào một test, thêm ít nhất 2 trường hợp mới (ví dụ `999`, `1_000_000`).

7. So bảng của bạn với `solution/NOTES.md`.

## Đo độ phủ test (không bắt buộc)

```powershell
pip install pytest-cov
pytest lab04_code_quality --cov=lab04_code_quality/start --cov-report=term-missing
```

Cột `Missing` cho biết dòng nào chưa có test nào chạy qua.

## Câu hỏi sau lab

- Lỗi nào mypy bắt được nhưng nếu chỉ test tay thì rất dễ sót? (gợi ý: nhánh hiếm khi chạy)
- Lỗi nào không công cụ nào bắt được? Vì sao test vẫn cần thiết dù đã có mypy và Ruff?
