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
| [lab08_order_checkout](lab08_order_checkout/README.md) | 1.6, 3 & 4 (Tích hợp) | Hệ thống đặt hàng & thanh toán kết hợp 5 SOLID + 7 Patterns + SQLite/InMemory + Contract Tests | 4–6 giờ |

Thứ tự gợi ý: 03 → 04 → 05 → 06 → 07 → 01 → 02 → 08. Lab 01 và 02 có thể làm xen kẽ bất cứ lúc nào.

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
    start/        đề gốc (giữ nguyên, không sửa để đối chiếu)
    solution/     bài làm hoàn chỉnh (target mặc định khi chạy pytest)
    tests/        bộ test dùng chung cho cả start/ và solution/
```

## Kết quả kiểm thử (`solution/`)

Chạy `pytest` trong thư mục `mini_labs` (mặc định kiểm tra `solution/`):

| Lab | Số test | Kết quả |
| --- | --- | --- |
| `lab01_topdown` | 9 | 9 passed |
| `lab02_ride_simulation` | 22 | 22 passed |
| `lab03_clean_code` | 5 | 5 passed |
| `lab04_code_quality` | 9 | 9 passed |
| `lab05_solid` | 21 | 21 passed |
| `lab06_design_patterns` | 60 | 60 passed |
| `lab07_autonomy_debug` | 10 | 10 passed |
| `lab08_order_checkout` | 41 | 41 passed |
| **Tổng cộng** | **177** | **177 passed** |

## Lệnh hay dùng

Luôn đứng trong thư mục `mini_labs` khi chạy.

| Việc | Lệnh |
| --- | --- |
| Chạy toàn bộ test (`solution/` – mặc định) | `pytest` |
| Chạy test cho một lab | `pytest lab05_solid` |
| Chạy một file test | `pytest lab06_design_patterns/tests/test_p08_strategy.py` |
| Chạy test có tên chứa từ khoá | `pytest lab05_solid -k ocp` |
| Chạy test trên đề gốc (`start/`) để đối chiếu | `pytest lab05_solid --target=start` |
| Kiểm tra kiểu | `mypy lab04_code_quality/solution` |
| Kiểm tra code | `ruff check lab04_code_quality/solution` |
| Định dạng code | `ruff format lab03_clean_code/solution` |

Ghi chú:

- `pytest` mặc định chạy trên `solution/` (toàn bộ 177 test đều xanh). Khi chạy với `--target=start`, phần lớn test sẽ đỏ (`NotImplementedError: TODO ...`) vì `start/` giữ nguyên đề bài gốc (riêng Lab 03 xanh sẵn vì là bài refactor).
- Chạy `mypy` cho **từng thư mục** (`.../start` hoặc `.../solution`), không chạy cả `mini_labs` một lúc, vì `start/` và `solution/` có module trùng tên.
- Không sửa file trong `tests/`, trừ khi đề bài yêu cầu viết thêm test.
