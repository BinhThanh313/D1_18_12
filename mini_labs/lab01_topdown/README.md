# Lab 01 – Top-down: từ mindmap đến code

Liên quan: mục 1 (Top-down Approach) trong tài liệu.

**Mục tiêu:** đi trọn vòng *bài toán → mindmap → danh sách task → code một task*, để thấy mindmap không chỉ để "vẽ cho đẹp" mà là cách chia việc.

**Thời gian gợi ý:** 60–90 phút.

## Phần A – Dựng mindmap "Quên mật khẩu" (30 phút)

Bài toán: *người dùng quên mật khẩu, cần tự đặt lại qua email.*

1. Mở `start/mindmap_outline.txt`. File đã có chủ đề trung tâm và gợi ý 5 nhánh cấp 1, chia theo **luồng xử lý** (một tiêu chí duy nhất nên đạt MECE).
2. Điền tiếp nhánh cấp 2 và cấp 3 vào chỗ `TODO`. Mỗi node 2–5 từ.
3. Mở XMind, tạo Logic Chart, chọn chủ đề trung tâm rồi nhấn `Ctrl + V` để dán dàn ý (dùng phím Tab để thụt lề).
4. Thêm trên XMind:
   - ít nhất 2 **Label** công nghệ (ví dụ `SMTP`, `Redis`),
   - ít nhất 1 **Relationship** (ví dụ từ "Lưu token" tới "Kiểm tra token"),
   - 1 **Boundary** "MVP" bao các node bắt buộc phải có ở bản đầu tiên,
   - **Note** (F4) cho các node cần giải thích.
5. Tự kiểm tra bằng checklist ở mục 1.7 của tài liệu và bảng dưới đây.

| Kiểm tra | Câu hỏi |
| --- | --- |
| ME – không trùng | Có node nào đặt được ở hai nhánh không? |
| CE – đầy đủ | Nếu làm hết các node lá, tính năng đã chạy được và an toàn chưa? |
| Why → How | Mỗi nhánh con có trả lời "làm thế nào" cho nhánh cha không? |
| What → So what | Gộp các nhánh con lại có đủ tạo thành nhánh cha không? |

Đối chiếu với `solution/mindmap_outline.txt` **sau khi** đã tự làm xong.

## Phần B – Biến mindmap thành task (10 phút)

Mỗi node lá là một đầu việc. Ghi vào cuối file outline, ví dụ:

```text
TASK-1  Tạo token ngẫu nhiên, hết hạn sau 15 phút     ~2h
TASK-2  Gửi email chứa link đặt lại                    ~2h
...
```

## Phần C – Code một task: dịch vụ token đặt lại mật khẩu (30–45 phút)

Code trong `start/reset_token.py`, tìm các chỗ `TODO`. Yêu cầu:

| Hành vi | Chi tiết |
| --- | --- |
| `issue(email)` | Tạo token mới, trả về chuỗi token. Email được chuẩn hoá: bỏ khoảng trắng, viết thường |
| Token mới thay token cũ | Gọi `issue` lần hai cho cùng email thì token lần một không còn dùng được |
| `verify(token)` | Trả về email nếu token hợp lệ |
| Token sai | Ném `InvalidTokenError` |
| Token hết hạn | Ném `ExpiredTokenError` khi đã quá `ttl` (mặc định 15 phút) |
| `consume(token)` | Như `verify` nhưng đánh dấu đã dùng; dùng lần hai ném `InvalidTokenError` |

Chạy test (đứng trong thư mục `mini_labs`):

```powershell
pytest lab01_topdown
```

Điểm cần để ý khi làm:

- Thời gian được truyền vào qua tham số `clock` thay vì gọi thẳng `datetime.now()`. Nhờ vậy test có thể "tua nhanh" 16 phút mà không phải chờ. Đây là ví dụ của Dependency Inversion (mục 4.1).
- Lời giải chỉ lưu **mã băm** (SHA-256) của token, không lưu token gốc: nếu database bị lộ, kẻ tấn công cũng không dùng được token. Hãy nghĩ xem vì sao, rồi xem `solution/reset_token.py`.

Đối chiếu:

```powershell
pytest lab01_topdown --target=solution
```
