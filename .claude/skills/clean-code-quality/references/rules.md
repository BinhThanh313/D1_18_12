# Quy tắc Clean Code và Code Quality (trích nguyên văn mục 3 của README.md dự án)

| Khái niệm | Định nghĩa | Ai hưởng lợi |
| --- | --- | --- |
| **Clean Code** | Code dễ đọc, dễ hiểu, dễ sửa và bảo trì | Người đọc code sau này, kể cả chính mình |
| **Code Quality** | Chất lượng tổng thể của mã nguồn: đúng, an toàn, hiệu năng tốt, kiểm thử được, bảo trì được | Người dùng, đội phát triển, doanh nghiệp |

Clean Code là một phần của Code Quality: code có thể chạy đúng nhưng khó đọc (chất lượng thấp), hoặc dễ đọc nhưng có lỗ hổng bảo mật (vẫn chưa đạt).

Các ví dụ trong mục 3 và 4 viết bằng **Python 3.10+** có type hint; `...` là phần được lược bỏ cho gọn.

### 3.1 Ví dụ: Bad Code và Clean Code

```python
# Bad Code: tên hàm và tham số không nói lên ý nghĩa, không có kiểu dữ liệu
def cal(a, b):
    return a * b


# Clean Code: tên rõ nghĩa, khai báo kiểu, đọc là hiểu
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

### 3.2 Mười nguyên tắc cần nắm

| Nguyên tắc | Ý nghĩa | Dấu hiệu vi phạm |
| --- | --- | --- |
| Naming Convention | Đặt tên có ý nghĩa | Tên `a`, `data2`, `do_stuff()` |
| DRY – Don't Repeat Yourself | Không lặp lại code | Sửa một logic phải sửa nhiều nơi |
| KISS – Keep It Simple, Stupid | Giữ code đơn giản | `if` lồng nhiều tầng, giải pháp phức tạp cho bài toán đơn giản |
| YAGNI – You Aren't Gonna Need It | Không xây thứ chưa cần | Code "để sau dùng" nhưng chưa ai dùng |
| Separation of Concerns | Mỗi phần một trách nhiệm | Một hàm view vừa validate, vừa lưu dữ liệu, vừa gửi mail |
| Error Handling | Xử lý lỗi đúng cách | `except: pass`, trả `None` không rõ lý do |
| Refactoring | Cải thiện cấu trúc mà không đổi hành vi | Hàm dài hàng trăm dòng, không ai dám sửa |
| Unit Testing | Kiểm thử từng đơn vị | Sửa xong phải test tay toàn bộ |
| Code Review | Người khác đánh giá code trước khi merge | Merge thẳng, lỗi phát hiện ở production |
| Static Analysis | Công cụ tự phân tích code không cần chạy | Sai kiểu dữ liệu, gọi thuộc tính không tồn tại lọt tới runtime |

#### Naming Convention

Tên phải trả lời được: nó là gì, làm gì, đơn vị gì. Biến là danh từ, hàm là động từ, boolean bắt đầu bằng `is_/has_/can_`.

```python
# Chưa tốt
d = 7
def get(u): ...

# Tốt
trial_period_in_days = 7
def find_active_user_by_email(email: str) -> User | None: ...
is_email_verified = user.email_verified_at is not None
```

Quy ước Python (PEP 8): class `CapWords`, hàm, method và biến `snake_case`, hằng `UPPER_SNAKE_CASE`, module và package viết thường; thuộc tính nội bộ bắt đầu bằng `_`.

#### DRY

```python
# Lặp: công thức thuế viết ở nhiều nơi
invoice_total = subtotal + subtotal * 0.1
cart_total = cart_subtotal + cart_subtotal * 0.1

# DRY: một nơi duy nhất chứa quy tắc
VAT_RATE = 0.1


def with_vat(amount: float) -> float:
    return amount * (1 + VAT_RATE)
```

Lưu ý: DRY áp dụng cho **cùng một quy tắc nghiệp vụ**. Hai đoạn code giống nhau nhưng phục vụ hai quy tắc khác nhau thì không nên gộp vội.

#### KISS

```python
# Phức tạp: if lồng nhau
def can_checkout(user: User | None, cart: Cart) -> bool:
    if user is not None:
        if user.is_active:
            if not cart.is_empty():
                return True
    return False


# Đơn giản: một biểu thức rõ ràng
def can_checkout(user: User | None, cart: Cart) -> bool:
    return user is not None and user.is_active and not cart.is_empty()
```

#### YAGNI

Chỉ viết khi có yêu cầu thật. Ví dụ: sản phẩm chỉ bán bằng VND thì chưa cần xây hệ thống đa tiền tệ, bảng tỷ giá, job cập nhật tỷ giá. Khi yêu cầu xuất hiện, code sạch sẽ dễ mở rộng.

#### Separation of Concerns

```python
# Hàm view làm quá nhiều việc: đọc request, validate, lưu DB, gửi mail
def register_view(request):
    data = json.loads(request.body)
    if "@" not in data.get("email", ""):
        return JsonResponse({"error": "Email không hợp lệ"}, status=422)
    user = User.objects.create(email=data["email"], name=data["name"])
    send_mail("Chào mừng", "Cảm ơn bạn đã đăng ký", None, [user.email])
    return JsonResponse({"id": user.id}, status=201)


# Tách trách nhiệm: dữ liệu vào tự validate, use case xử lý nghiệp vụ, view chỉ điều phối
@dataclass(frozen=True)
class RegisterUserInput:
    email: str
    name: str

    def __post_init__(self) -> None:
        if "@" not in self.email:
            raise ValueError("Email không hợp lệ")


class RegisterUser:
    def __init__(self, users: UserRepository, mailer: Mailer) -> None:
        self._users = users
        self._mailer = mailer

    def handle(self, data: RegisterUserInput) -> User:
        user = self._users.add(email=data.email, name=data.name)
        self._mailer.send_welcome(user)
        return user


def register_view(request):
    try:
        data = RegisterUserInput(**json.loads(request.body))
    except (ValueError, TypeError) as error:
        return JsonResponse({"error": str(error)}, status=422)
    user = register_user.handle(data)
    return JsonResponse({"id": user.id}, status=201)
```

#### Error Handling

```python
# Chưa tốt: nuốt lỗi
try:
    payment.charge(order)
except Exception:
    pass

# Tốt: bắt lỗi cụ thể, ghi log có ngữ cảnh, báo lỗi rõ ràng, giữ lỗi gốc
logger = logging.getLogger(__name__)

try:
    payment.charge(order)
except PaymentDeclinedError as error:
    logger.warning("Payment declined", extra={"order_id": order.id, "reason": str(error)})
    raise CheckoutFailedError("Thanh toán bị từ chối, vui lòng thử thẻ khác.") from error
```

Nguyên tắc: không bắt lỗi nếu không xử lý được; không dùng `except:` trống; không trả `None` thay cho lỗi; thông báo cho người dùng khác với log cho lập trình viên; dùng `raise ... from error` để giữ nguyên nguyên nhân gốc.

#### Refactoring

Thay đổi cấu trúc mà **không đổi hành vi**, luôn có test bảo vệ trước khi làm. Kỹ thuật hay dùng:

| Kỹ thuật | Khi nào |
| --- | --- |
| Extract Function | Hàm dài, một đoạn có thể đặt tên riêng |
| Rename | Tên không còn đúng ý nghĩa |
| Guard Clause | `if` lồng nhau: xử lý trường hợp lỗi trước rồi `return` sớm |
| Replace Magic Number | Số `0.1`, `86400` xuất hiện không giải thích |
| Replace Conditional with Polymorphism | Chuỗi `if/elif` theo loại đối tượng lặp ở nhiều nơi (xem Strategy, mục 4.2) |

#### Unit Testing

```python
# tests/test_tax.py
import pytest

from shop.tax import with_vat


def test_adds_ten_percent_vat():
    # Arrange
    amount = 100.0
    # Act
    result = with_vat(amount)
    # Assert
    assert result == pytest.approx(110.0)
```

Một test tốt theo mẫu **Arrange – Act – Assert**, kiểm tra một hành vi, tên test mô tả hành vi đó, chạy nhanh và không phụ thuộc thứ tự. So sánh số thực dùng `pytest.approx` vì `100 * 1.1` không cho đúng `110.0`.

#### Code Review

Checklist khi review (hoặc tự review trước khi tạo Pull Request):

- [ ] Code làm đúng yêu cầu, có xử lý trường hợp biên.
- [ ] Tên biến, hàm, class rõ nghĩa, theo PEP 8.
- [ ] Không lặp code, không có code thừa hoặc comment cũ.
- [ ] Có test cho logic mới, test đều pass.
- [ ] Không lộ dữ liệu nhạy cảm, có validate input, không ghép chuỗi SQL thủ công.
- [ ] Không có truy vấn N+1 hoặc vòng lặp tốn tài nguyên.
- [ ] Pull Request nhỏ, mô tả rõ thay đổi gì và vì sao.

#### Static Analysis

Công cụ đọc code mà không cần chạy, phát hiện sai kiểu dữ liệu, gọi thuộc tính không tồn tại, biến chưa định nghĩa, import thừa. Với Python: **mypy** (kiểm tra kiểu dựa trên type hint) và **Ruff** (linter).

### 3.3 Các tiêu chí Code Quality

| Tiêu chí | Câu hỏi | Cách đo / kiểm tra |
| --- | --- | --- |
| Tính đúng đắn | Code có làm đúng yêu cầu không? | Unit test, integration test, độ phủ test |
| Dễ đọc, dễ bảo trì | Người khác có hiểu và sửa được không? | Code review, độ phức tạp của hàm, độ dài hàm |
| Bảo mật | Có lỗ hổng không? | Validate input, review theo OWASP Top 10, `pip-audit`, Bandit |
| Hiệu năng | Có chạy đủ nhanh, tiết kiệm tài nguyên không? | Đo thời gian phản hồi, số truy vấn, `cProfile` |
| Khả năng kiểm thử | Có viết test dễ dàng không? | Truyền phụ thuộc qua constructor, ít phụ thuộc cứng |
| Nhất quán | Có theo chuẩn chung của dự án không? | Ruff, PEP 8 |

### 3.4 Công cụ cho Python

| Công cụ | Vai trò | Lệnh cơ bản |
| --- | --- | --- |
| Ruff | Linter và formatter | `ruff check .` (kiểm tra) · `ruff check --fix .` (tự sửa) · `ruff format .` (định dạng) |
| mypy | Kiểm tra kiểu tĩnh | `mypy src/` |
| pytest | Kiểm thử | `pytest` · `pytest --cov=src` (cần `pytest-cov`) |
| pip-audit | Quét lỗ hổng thư viện | `pip-audit` |

Nếu dự án dùng PHP/Laravel, công cụ tương đương là Laravel Pint (định dạng), PHPStan/Larastan (phân tích tĩnh) và PHPUnit (kiểm thử).

Cài đặt và cấu hình tối thiểu:

```bash
pip install ruff mypy pytest pytest-cov pip-audit
```

```toml
# pyproject.toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]

[tool.mypy]
python_version = "3.12"
disallow_untyped_defs = true
```

Bắt đầu với vài nhóm luật, sửa hết lỗi rồi bật thêm dần (ví dụ tiến tới `strict = true` của mypy). Nên chạy Ruff, mypy và pytest tự động trong CI trước khi merge.

### 3.5 Checklist tự kiểm tra trước khi gửi code

- [ ] `ruff check` và `ruff format --check` không báo lỗi.
- [ ] `mypy` không báo lỗi.
- [ ] Test mới và test cũ đều pass.
- [ ] Không còn `print()` để debug, `breakpoint()`, code bị comment.
- [ ] Hàm ngắn, mỗi hàm làm một việc.
- [ ] Đã tự đọc lại diff như một người review.
