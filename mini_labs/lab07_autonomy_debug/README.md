# Lab 07 – Autonomy at Work: xử lý ticket lỗi như đi làm thật

Liên quan: mục 5 (quy trình 7 bước, cách đặt câu hỏi có ngữ cảnh, timebox).

**Mục tiêu:** luyện **quy trình** chứ không chỉ luyện sửa lỗi: hiểu yêu cầu, tái hiện lỗi, tự tìm hiểu trong giới hạn thời gian, ghi lại những gì đã thử, hỏi có ngữ cảnh khi bế tắc, và báo cáo khi xong.

**Thời gian:** tối đa 60 phút cho cả lab (timebox). Hết giờ mà chưa xong thì **dừng lại** và chuyển sang bước "hỏi".

## Bối cảnh

Bạn nhận module đặt phòng họp `start/booking.py`. Bộ phận hỗ trợ chuyển tới 4 ticket:

| Ticket | Người báo | Mô tả của người dùng |
| --- | --- | --- |
| BK-1 | Chị Lan (HR) | "Tôi đặt phòng A 9:00–10:00, rồi đặt tiếp 10:00–11:00 thì hệ thống báo trùng lịch." |
| BK-2 | Anh Minh (Sale) | "Hội thảo của tôi kéo dài từ sáng thứ Hai tới sáng thứ Tư mà màn hình ghi thời lượng 0 phút." |
| BK-3 | Bộ phận lễ tân | "Bấm xem lịch của một phòng thì không hiện gì, kể cả phòng đã có người đặt." |
| BK-4 | Anh Tuấn (IT) | "Hai người đặt 'Phòng A' và 'phòng a ' cùng một giờ mà hệ thống không báo trùng." |

Quy tắc nghiệp vụ (đã thống nhất với Product Owner):

- Hai lịch **nối tiếp nhau** (một lịch kết thúc đúng lúc lịch kia bắt đầu) thì **không** trùng.
- Tên phòng không phân biệt hoa thường và khoảng trắng ở hai đầu.
- Lịch của một phòng được sắp theo giờ bắt đầu.

## Quy trình (làm theo đúng thứ tự)

| Bước trong mục 5.1 | Việc cần làm trong lab |
| --- | --- |
| 1. Tiếp nhận | Đọc 4 ticket. Mở `start/NHAT_KY_DEBUG.md`, ghi giờ bắt đầu |
| 2. Phân tích, làm rõ | Với mỗi ticket, viết lại bằng lời của bạn: *mong đợi gì, thực tế ra sao*. Điểm nào chưa rõ thì ghi vào nhật ký |
| 3. Nghiên cứu | Chạy test để **tái hiện** lỗi. Mỗi ticket có một test tên `test_bk1_...`, `test_bk2_...` |
| 4. Lập kế hoạch | Sắp thứ tự xử lý 4 ticket, ước lượng thời gian từng cái |
| 5. Thực hiện, tự kiểm tra | Sửa từng lỗi; sau mỗi lần sửa chạy **toàn bộ** test để chắc không làm hỏng chỗ khác |
| 6. Báo cáo | Điền phần "Báo cáo" trong nhật ký |
| 7. Feedback | So với `solution/GIAI_THICH.md`, ghi bài học vào nhật ký |

Chạy test:

```powershell
pytest lab07_autonomy_debug -v
pytest lab07_autonomy_debug -k bk1 -v
```

## Khi bế tắc

Nếu một ticket đã quá **15 phút** mà không tiến triển:

1. Dừng sửa ticket đó.
2. Điền mục "Câu hỏi" trong nhật ký theo mẫu ở mục 5.2 của tài liệu: bối cảnh, vấn đề, đã thử gì, giả thuyết, câu hỏi cụ thể.
3. Chuyển sang ticket khác. Mở `solution/GIAI_THICH.md` để đọc phần gợi ý của ticket đó như thể "người hướng dẫn trả lời câu hỏi của bạn".

Viết câu hỏi tốt cũng là một kết quả của lab, không phải thất bại.

## Tự đánh giá

| Tiêu chí | Đạt khi |
| --- | --- |
| Tái hiện lỗi | Chỉ ra được test nào tương ứng ticket nào trước khi sửa |
| Sửa đúng gốc | Sửa nguyên nhân, không "chữa cháy" riêng cho dữ liệu trong test |
| Không phá chỗ khác | Toàn bộ test xanh sau mỗi lần sửa |
| Nhật ký | Có giờ bắt đầu/kết thúc, những gì đã thử kể cả hướng sai |
| Báo cáo | Người đọc hiểu đã sửa gì, vì sao, còn rủi ro gì, không cần hỏi lại |
