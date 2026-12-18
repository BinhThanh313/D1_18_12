# Lời giải Lab 07

Mỗi ticket có hai phần: **Gợi ý** (đọc khi đã quá timebox, như câu trả lời của người hướng dẫn) và **Nguyên nhân và cách sửa**.

## BK-1 – Hai lịch nối tiếp bị báo trùng

**Gợi ý:** viết ra giấy hai khoảng 9:00–10:00 và 10:00–11:00. Trong `overlaps`, thay số vào từng vế của điều kiện. Vế nào cho kết quả sai?

**Nguyên nhân:** `overlaps` dùng `<=`, nên khi `a.end == b.start` (10:00 == 10:00) vẫn bị tính là trùng.

**Sửa:** hai khoảng `[start, end)` trùng nhau khi `a.start < b.end and b.start < a.end`.

**Bài học:** lỗi ở **điều kiện biên** là loại lỗi phổ biến nhất. Khi viết test, luôn có ít nhất một trường hợp "chạm biên".

## BK-2 – Hội thảo nhiều ngày ghi 0 phút

**Gợi ý:** mở Python, thử `from datetime import timedelta; timedelta(days=2).seconds`. Kết quả có như bạn nghĩ không? Đọc tài liệu của `timedelta.seconds`.

**Nguyên nhân:** `timedelta.seconds` chỉ là **phần giây còn lại** sau khi đã tách số ngày (0 đến 86399), không phải tổng số giây. Hai ngày tròn cho `.seconds == 0`.

**Sửa:** dùng `total_seconds()`.

**Bài học:** đọc tài liệu khi một hàm thư viện cho kết quả lạ; tên thuộc tính có thể gây hiểu nhầm.

## BK-3 – Xem lịch phòng không hiện gì

**Gợi ý:** in ra `type(calendar.schedule_of("Phòng A"))`. Sau đó thử `print([3, 1, 2].sort())` trong Python.

**Nguyên nhân:** `list.sort()` sắp xếp **tại chỗ** và trả về `None`. Hàm trả về kết quả của `.sort()` nên luôn là `None`.

**Sửa:** dùng `sorted(...)` (trả về danh sách mới), hoặc gọi `.sort()` rồi `return result` ở dòng riêng.

**Bài học:** mypy bắt được lỗi này (hàm khai báo trả `list[Booking]` nhưng trả `None`). Thử chạy `mypy lab07_autonomy_debug/start` để thấy. Công cụ ở Lab 04 có thể rút ngắn thời gian debug rất nhiều.

## BK-4 – "Phòng A" và "phòng a " không bị coi là một

**Gợi ý:** quy tắc nghiệp vụ nói gì về tên phòng? Có bao nhiêu chỗ trong code so sánh tên phòng?

**Nguyên nhân:** so sánh trực tiếp `existing.room == booking.room`, phân biệt hoa thường và khoảng trắng.

**Sửa:** thêm hàm `normalize_room` (`strip()` rồi `casefold()`) và dùng ở **mọi chỗ** so sánh tên phòng, kể cả `schedule_of`. Nếu chỉ sửa trong `book` thì `schedule_of("phòng a")` vẫn sai: test `test_bk4_schedule_ignores_case_and_spaces` bắt trường hợp này.

**Bài học:** khi sửa một lỗi, tìm xem **cùng kiểu lỗi** còn nằm ở đâu khác (DRY: một quy tắc nên nằm ở một hàm).

## Báo cáo mẫu

```text
Đã xong:
  - BK-1: overlaps dùng <= nên hai lịch nối tiếp bị coi là trùng. Đổi sang <. Thêm test chạm biên.
  - BK-2: dùng timedelta.seconds (bỏ qua số ngày). Đổi sang total_seconds().
  - BK-3: schedule_of trả về kết quả của list.sort() (luôn None). Đổi sang sorted().
  - BK-4: so sánh tên phòng phân biệt hoa thường/khoảng trắng. Thêm normalize_room, dùng ở book và schedule_of.
  Toàn bộ 10 test xanh; mypy không còn lỗi.
Chưa xong / còn rủi ro:
  - Dữ liệu cũ có thể đã có hai lịch trùng do BK-4; cần một truy vấn rà soát.
Đề xuất thêm:
  - Chạy mypy trong CI: nó đã bắt được BK-3 trước khi người dùng gặp.
```
