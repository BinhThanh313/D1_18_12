---
name: clean-code-quality
description: Áp dụng bộ quy tắc Clean Code và Code Quality của dự án (mục 3 README) khi viết, sửa, refactor hoặc review code Python. Dùng skill này mỗi khi người dùng nhờ viết hàm/class/module Python, sửa lỗi, refactor, "làm code sạch hơn", review code hoặc diff, kiểm tra chất lượng, chạy ruff/mypy/pytest, hoặc hỏi code đã đạt chuẩn chưa — kể cả khi họ không nhắc tới "clean code". Use for any Python code writing, refactoring, or code review in this project.
---

# Clean Code và Code Quality

Skill này giúp code Python trong dự án theo cùng một bộ quy tắc mà nhóm đã thống nhất (mục 3 của `README.md`). Bản đầy đủ, có ví dụ, nằm ở `references/rules.md`; đọc phần liên quan khi cần ví dụ cụ thể hoặc khi giải thích cho người dùng vì sao phải sửa.

Mục đích không phải là áp luật máy móc, mà là để code **dễ đọc, dễ sửa, đúng và an toàn** cho người đọc sau này. Khi một quy tắc xung đột với ngữ cảnh (ví dụ code mẫu cố ý viết "bẩn" để học), ưu tiên ý định của người dùng và nói rõ mình đã chọn thế nào.

## Bộ quy tắc tóm tắt

| Nguyên tắc | Áp dụng thế nào |
| --- | --- |
| Naming (PEP 8) | Class `CapWords`; hàm, biến `snake_case`; hằng `UPPER_SNAKE_CASE`; boolean bắt đầu `is_/has_/can_`; tên nói được "là gì, làm gì, đơn vị gì" |
| DRY | Một quy tắc nghiệp vụ chỉ nằm ở một nơi. Đừng gộp hai đoạn chỉ *giống nhau* nhưng phục vụ hai quy tắc khác nhau |
| KISS | Bỏ `if` lồng nhiều tầng; ưu tiên guard clause và biểu thức rõ ràng |
| YAGNI | Không viết thứ "để sau dùng" khi chưa có yêu cầu |
| Separation of Concerns | Tách validate, nghiệp vụ, lưu trữ, gửi thông báo; view/handler chỉ điều phối |
| Error Handling | Bắt lỗi cụ thể; không `except:` trống, không `except Exception: pass`; không trả `None` thay cho lỗi; `raise ... from error`; log có ngữ cảnh |
| Refactoring | Đổi cấu trúc mà không đổi hành vi, có test bảo vệ trước; tách bước nhỏ; không trộn sửa bug với refactor |
| Unit Testing | pytest, mẫu Arrange–Act–Assert, một hành vi mỗi test, tên test mô tả hành vi; số thực so bằng `pytest.approx` |
| Code Review | Theo checklist ở dưới |
| Static Analysis | Type hint đầy đủ để mypy kiểm tra; Ruff để lint và format |

Thêm: không để magic number (đặt tên hằng), hàm ngắn và làm một việc, không để `print()`/`breakpoint()` debug hay code bị comment.

## Khi viết hoặc sửa code

1. Hiểu rõ hành vi mong muốn trước; nếu là refactor, xác nhận đã có test khoá hành vi (chưa có thì đề xuất viết characterization test trước).
2. Viết code theo bộ quy tắc trên, có type hint.
3. Nếu môi trường có công cụ, chạy kiểm tra (xem phần Công cụ) và sửa đến khi sạch. Công cụ chưa cài thì nói rõ là chưa chạy được, đừng khẳng định code đã sạch.
4. Tự rà lại theo checklist trước khi báo xong.
5. Khi báo kết quả, nêu ngắn gọn những quy tắc đã áp dụng ở chỗ không hiển nhiên (ví dụ "tách `apply_discount` để bỏ if lồng nhau — KISS"), để người dùng học được, không chỉ nhận code.

## Khi review code

Trình bày theo mẫu dưới đây, sắp từ nghiêm trọng đến nhỏ. Mỗi phát hiện chỉ rõ vị trí, quy tắc vi phạm, và cách sửa (kèm đoạn code ngắn khi hữu ích). Đừng liệt kê lại những chỗ đã tốt trừ khi đáng khen thật.

```markdown
## Kết quả review

**Tóm tắt:** <1–2 câu: mức độ sẵn sàng merge, vấn đề lớn nhất>

### Cần sửa (ảnh hưởng tính đúng, bảo mật, mất dữ liệu)
- `file.py:12` — <vấn đề> (<quy tắc>). Sửa: <cách sửa>

### Nên sửa (dễ đọc, bảo trì)
- ...

### Gợi ý nhỏ
- ...

### Checklist
- [x]/[ ] từng mục trong checklist bên dưới
```

## Công cụ (Python)

| Việc | Lệnh |
| --- | --- |
| Lint | `ruff check <đường dẫn>` (thêm `--fix` để tự sửa phần an toàn) |
| Định dạng | `ruff format <đường dẫn>` hoặc `ruff format --check` để chỉ kiểm tra |
| Kiểm tra kiểu | `mypy <đường dẫn>` |
| Test | `pytest` (độ phủ: `pytest --cov=<package>` nếu có `pytest-cov`) |
| Lỗ hổng thư viện | `pip-audit` |

Nếu dự án đã có cấu hình (`pyproject.toml`), theo cấu hình đó; không tự nới lỏng luật để cho qua lỗi. Nếu chưa có, cấu hình gợi ý nằm ở mục 3.4 trong `references/rules.md`.

## Checklist trước khi gửi code

- [ ] `ruff check` và `ruff format --check` không báo lỗi.
- [ ] `mypy` không báo lỗi.
- [ ] Test mới và test cũ đều pass.
- [ ] Không còn `print()` để debug, `breakpoint()`, code bị comment.
- [ ] Hàm ngắn, mỗi hàm làm một việc.
- [ ] Không lộ dữ liệu nhạy cảm, có validate input, không ghép chuỗi SQL thủ công.
- [ ] Không có truy vấn N+1 hoặc vòng lặp tốn tài nguyên.
- [ ] Đã tự đọc lại diff như một người review.
