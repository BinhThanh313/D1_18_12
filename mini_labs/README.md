# Mini-labs – Phát triển năng lực Software Developer

Bộ bài thực hành đi kèm tài liệu *Phát triển năng lực Software Developer*. Mỗi lab biến một mục lý thuyết thành code chạy được, có test để tự kiểm tra.

| Lab | Mục trong tài liệu | Bạn sẽ làm | Thời gian |
| --- | --- | --- | --- |
| [lab01_topdown](lab01_topdown/README.md) | 1. Top-down, XMind | Mindmap "Quên mật khẩu" → danh sách task → code dịch vụ token | 60–90 phút |
| [lab02_ride_simulation](lab02_ride_simulation/README.md) | 2. Nghiên cứu sản phẩm (Green SM) | Máy trạng thái chuyến đi, ghép tài xế gần nhất, so sánh giá cố định và giá theo cung cầu | 90–120 phút |
| [lab03_clean_code](lab03_clean_code/README.md) | 3. Clean Code | Refactor một file code "bẩn", giữ test luôn xanh | 60–90 phút |
| [lab04_code_quality](lab04_code_quality/README.md) | 3. Code Quality | Dùng mypy, Ruff, pytest tìm 7 lỗi cài sẵn; viết test parametrize | 60 phút |
| [lab05_solid](lab05_solid/README.md) | 4.1 SOLID | 5 bài: mỗi nguyên tắc một bản vi phạm có sẵn, bạn viết bản tuân thủ | 2–3 giờ |
| [lab06_design_patterns](lab06_design_patterns/README.md) | 4.2 10 Design Patterns | 10 bài nhỏ, mỗi pattern một file | 30–45 phút/pattern |
| [lab07_autonomy_debug](lab07_autonomy_debug/README.md) | 5. Autonomy at Work | Xử lý 4 ticket lỗi theo quy trình 7 bước, có timebox và nhật ký | 60 phút |

Thứ tự gợi ý: 03 → 04 → 05 → 06 → 07 → 01 → 02. Lab 01 và 02 có thể làm xen kẽ bất cứ lúc nào.

## Cài đặt (một lần)

Cần Python 3.10 trở lên. Mở PowerShell trong thư mục `mini_labs`:

```powershell
python -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

```powershell
pip install -r requirements.txt
```

Nếu PowerShell chặn script khi kích hoạt môi trường, chạy lệnh dưới đây một lần rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Cấu trúc mỗi lab

```text
labXX_ten/
    README.md     đề bài, các bước, câu hỏi suy nghĩ
    start/        code của bạn: tìm các chỗ TODO
    solution/     lời giải để đối chiếu SAU KHI làm xong
    tests/        test dùng chung cho start/ và solution/
```

## Lệnh hay dùng

Luôn đứng trong thư mục `mini_labs` khi chạy.

| Việc | Lệnh |
| --- | --- |
| Chạy test với code của bạn | `pytest lab05_solid` |
| Chạy một file test | `pytest lab06_design_patterns/tests/test_p08_strategy.py` |
| Chạy test có tên chứa từ khoá | `pytest lab05_solid -k ocp` |
| Đối chiếu với lời giải | `pytest lab05_solid --target=solution` |
| Kiểm tra kiểu | `mypy lab04_code_quality/start` |
| Kiểm tra code | `ruff check lab04_code_quality/start` |
| Định dạng code | `ruff format lab03_clean_code/start` |

Ghi chú:

- Lúc mới bắt đầu, phần lớn test sẽ **đỏ** (báo `NotImplementedError: TODO ...`). Đó là bình thường: nhiệm vụ của bạn là làm chúng xanh. Riêng Lab 03 xanh từ đầu vì là bài refactor. Một số test báo `ERROR` thay vì `FAILED`: nghĩa là lỗi xảy ra ngay ở phần chuẩn bị dữ liệu (fixture) vì class đó còn `TODO`, cũng là bình thường.
- Chạy `mypy` cho **từng thư mục** (`.../start` hoặc `.../solution`), không chạy cả `mini_labs` một lúc, vì `start/` và `solution/` có module trùng tên.
- Không sửa file trong `tests/`, trừ khi đề bài yêu cầu viết thêm test.
- Thư mục `solution/` để đối chiếu, không phải để chép. Hãy tự làm tới khi test xanh hoặc hết timebox rồi mới mở.
