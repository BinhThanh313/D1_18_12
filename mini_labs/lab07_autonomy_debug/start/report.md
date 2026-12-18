# Nhật ký debug – Lab 07

- Bắt đầu lúc: 18:12
- Timebox: 60 phút cho cả lab, tối đa 15 phút mỗi ticket khi bế tắc
- Kết thúc lúc: 18:25

## 1. Hiểu ticket (viết bằng lời của mình)

| Ticket | Mong đợi | Thực tế | Test tái hiện | Điểm chưa rõ |
| --- | --- | --- | --- | --- |
| BK-1 | Hai lịch nối tiếp (9:00–10:00 và 10:00–11:00) đặt được | Bị báo trùng lịch | `test_bk1_back_to_back_bookings_are_allowed` | Khoảng thời gian là nửa mở `[start, end)` hay đóng? |
| BK-2 | Hội thảo 2 ngày tính đúng số phút | Ghi 0 phút | `test_bk2_duration_over_several_days` | `timedelta.seconds` có phải tổng số giây không? |
| BK-3 | Xem lịch phòng trả về danh sách đã sắp theo giờ bắt đầu | Không hiện gì (kết quả `None`) | `test_bk3_schedule_is_sorted_by_start_time`, `test_bk3_empty_schedule_is_an_empty_list` | Phòng chưa có lịch phải trả về danh sách rỗng |
| BK-4 | "Phòng A" và "phòng a " là cùng một phòng | Bị coi là hai phòng khác nhau, đặt trùng được | `test_bk4_room_name_ignores_case_and_spaces`, `test_bk4_schedule_ignores_case_and_spaces` | Có bao nhiêu chỗ so sánh tên phòng? |

## 2. Kế hoạch

| Thứ tự | Ticket | Lý do chọn thứ tự này | Ước lượng | Thực tế |
| --- | --- | --- | --- | --- |
| 1 | BK-1 | Lỗi điều kiện biên, sửa một dòng, tác động lớn (chặn đặt lịch hợp lệ) | 5 phút | 3 phút |
| 2 | BK-3 | Triệu chứng rõ (`None`), mypy cũng báo được | 5 phút | 3 phút |
| 3 | BK-2 | Cần đọc tài liệu `timedelta` nhưng sửa đơn giản | 10 phút | 4 phút |
| 4 | BK-4 | Phải rà nhiều chỗ so sánh tên phòng, làm sau cùng để không sót | 15 phút | 5 phút |

## 3. Những gì đã thử (ghi cả hướng sai)

| Giờ | Ticket | Đã thử | Kết quả | Rút ra |
| --- | --- | --- | --- | --- |
| 18:12 | BK-1 | Thay số 10:00 vào điều kiện `overlaps` | `a.end <= b.start` đúng ở vế `<=` nên báo trùng | Khoảng `[start, end)` phải dùng `<` |
| 18:15 | BK-3 | In `type(schedule_of(...))` | `NoneType` | `list.sort()` trả về `None`, dùng `sorted()` |
| 18:18 | BK-2 | Thử `timedelta(days=2).seconds` | `0` | `.seconds` chỉ là phần giây lẻ, dùng `total_seconds()` |
| 18:21 | BK-4 | Chỉ sửa trong `book` | Test `schedule_ignores_case_and_spaces` vẫn đỏ (hướng chưa đủ) | Phải chuẩn hoá ở mọi nơi so sánh tên phòng: thêm `normalize_room` |

## 4. Câu hỏi (chỉ điền khi quá timebox)

```text
Không có: cả 4 ticket đều xong trong timebox.
```

## 5. Báo cáo

```text
Đã xong:
  - BK-1: overlaps dùng <= nên hai lịch nối tiếp bị coi là trùng. Đổi sang <. Kiểm tra bằng test chạm biên.
  - BK-2: dùng timedelta.seconds (bỏ qua số ngày). Đổi sang total_seconds().
  - BK-3: schedule_of trả về kết quả của list.sort() (luôn None). Đổi sang sorted().
  - BK-4: so sánh tên phòng phân biệt hoa thường và khoảng trắng. Thêm normalize_room, dùng ở book và schedule_of.
  Toàn bộ 10 test xanh.
Chưa xong / còn rủi ro:
  - Dữ liệu cũ có thể đã có hai lịch trùng do BK-4; cần truy vấn rà soát.
Đề xuất thêm:
  - Chạy mypy trong CI: nó bắt được BK-3 trước khi người dùng gặp.
```

## 6. Bài học sau khi đối chiếu lời giải

- Lỗi điều kiện biên là phổ biến nhất: luôn có ít nhất một test "chạm biên".
- Đọc tài liệu khi hàm thư viện cho kết quả lạ (`timedelta.seconds`, `list.sort()`).
- Khi sửa một lỗi, tìm cùng kiểu lỗi ở chỗ khác (DRY: một quy tắc nằm ở một hàm).
