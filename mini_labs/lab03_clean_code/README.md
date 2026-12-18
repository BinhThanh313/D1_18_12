# Lab 03 – Clean Code: refactor an toàn nhờ test

Liên quan: mục 3.1, 3.2 (Naming, DRY, KISS, Error Handling, Refactoring) và checklist 3.5.

**Mục tiêu:** sửa một file code "bẩn" thành code sạch **mà không đổi hành vi**, dùng test làm lưới an toàn.

**Thời gian gợi ý:** 60–90 phút.

Lab này khác các lab còn lại: test **đã xanh ngay từ đầu**. Đó là *characterization test*: test ghi lại hành vi hiện tại của code cũ. Nhiệm vụ của bạn là giữ chúng xanh suốt quá trình sửa.

## Code ban đầu

`start/order_report.py` có hàm `proc(d, t)`: nhận danh sách đơn hàng và loại khách, trả về các dòng báo cáo. Đọc thử và ghi lại: mất bao lâu để hiểu nó làm gì?

## Các bước

1. Chạy test, xác nhận tất cả đều xanh:

   ```powershell
   pytest lab03_clean_code
   ```

2. Cho công cụ chỉ ra vấn đề trước:

   ```powershell
   ruff check lab03_clean_code/start
   ```

3. Refactor **từng bước nhỏ**, sau mỗi bước chạy lại test. Gợi ý thứ tự:

   | # | Kỹ thuật | Việc cụ thể |
   | --- | --- | --- |
   | 1 | Xoá code thừa | Import không dùng, điều kiện thừa (gợi ý: kiểm tra `cancelled` có cần không?) |
   | 2 | Rename | `proc` → `build_order_report`, `d` → `orders`, `t` → `customer_type`, `s`, `r`, `tot`... |
   | 3 | Replace Magic Number | `0.1`, `0.05`, `500000` thành hằng số có tên |
   | 4 | Extract Function | Tách `order_subtotal`, `apply_discount`, `with_vat` |
   | 5 | Guard Clause / KISS | Bỏ `if` lồng nhau |
   | 6 | Error Handling | Bỏ `except:` trống; chia cho 0 nên được *tránh* thay vì *bắt* |
   | 7 | Type hint | Thêm kiểu cho tham số và giá trị trả về |

   Test gọi `build_order_report` nếu có, không thì gọi `proc`, nên bạn đổi tên lúc nào cũng được.

4. Khi xong, cả ba lệnh sau phải sạch:

   ```powershell
   pytest lab03_clean_code
   ruff check lab03_clean_code/start
   mypy lab03_clean_code/start
   ```

5. Tự review theo checklist mục 3.5 của tài liệu, rồi so với `solution/order_report.py`.

## Câu hỏi sau lab

- Nếu không có test, bạn có dám đổi `s - s * 0.1` thành `s * 0.9` không? Kết quả có chắc giống hệt không?
- Hàm `round()` của Python làm tròn `2.5` thành `2` (làm tròn về số chẵn). Code cũ có "bug" này không? Characterization test giữ nguyên cả bug: muốn sửa bug thì làm ở một bước **riêng**, có test mới, không trộn với refactor.

## Mở rộng (không bắt buộc)

Yêu cầu mới: khách `vip` có đơn trên 2.000.000đ được giảm thêm 3%. Thêm test trước, rồi mới sửa code. So sánh độ khó khi sửa trên code cũ và code đã refactor.
