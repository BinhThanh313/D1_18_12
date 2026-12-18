# Phát triển năng lực Software Developer – Tài liệu tổng hợp

Tài liệu gồm 5 mục, mỗi mục là một năng lực cần rèn luyện:

1. [Top-down Approach – Tư duy bằng Mindmap (XMind)](#1-top-down-approach--tư-duy-bằng-mindmap-xmind)
2. [Nghiên cứu một sản phẩm – Product Research](#2-nghiên-cứu-một-sản-phẩm--product-research) — báo cáo chi tiết: [Green SM](docs/green-sm-product-research.md)
3. [Clean Code và Code Quality](#3-clean-code-và-code-quality)
4. [10 Design Patterns và nguyên tắc SOLID](#4-10-design-patterns-và-nguyên-tắc-solid)
5. [Autonomy at Work – Tính tự chủ trong công việc](#5-autonomy-at-work--tính-tự-chủ-trong-công-việc)

Mục tiêu chung: không chỉ viết code tốt hơn, mà còn biết phân tích bài toán trước khi code, hiểu sản phẩm và làm việc độc lập.

---

## 1. Top-down Approach – Tư duy bằng Mindmap (XMind)

Top-down là cách đi từ tổng thể đến chi tiết: xác định mục tiêu hoặc bức tranh lớn trước, rồi lần lượt chia nhỏ thành nhóm chức năng, thành phần và đầu việc cụ thể. Mục đích là hình thành thói quen **phân tích bài toán trước khi code**, thay vì vừa code vừa nghĩ.

Nền tảng tư duy: phân rã từng bước trong khoa học máy tính (Niklaus Wirth, *stepwise refinement*) và Tư duy Kim tự tháp (Barbara Minto, *The Pyramid Principle*).

### 1.1 Nguyên tắc MECE

Các nhánh cùng cấp phải đạt hai tiêu chí:

| Tiêu chí | Ý nghĩa | Câu tự hỏi |
| --- | --- | --- |
| **Mutually Exclusive** – Độc lập | Các nhánh không chồng chéo, không lặp nội dung | Một ý có thể nằm ở hai nhánh không? Nếu có, tiêu chí chia chưa rõ |
| **Collectively Exhaustive** – Đầy đủ | Gộp các nhánh lại phủ hết phạm vi nhánh cha | Còn phần nào của nhánh cha chưa có chỗ không? |

Cách dễ đạt MECE là chọn **một tiêu chí chia duy nhất** cho mỗi cấp: theo tầng kiến trúc, theo luồng dữ liệu, theo đối tượng người dùng, theo thời gian.

### 1.2 Quy trình 4 bước

| Bước | Việc cần làm | Kết quả |
| --- | --- | --- |
| 1. Chốt chủ đề trung tâm | Tóm mục tiêu hệ thống hoặc vấn đề trong một câu ngắn, rõ nghĩa | Node trung tâm |
| 2. Xác định 3–5 trụ cột | Chia chủ đề thành các nhóm lớn ở tầng 1, theo luồng dữ liệu, tầng kiến trúc hoặc nhóm chức năng | Các nhánh cấp 1 |
| 3. Phân rã thành phần | Tách tiếp tầng 2, tầng 3 đến khi mỗi phần đủ cụ thể để chọn công nghệ, xác định đầu việc hoặc giao người phụ trách | Cây hoàn chỉnh |
| 4. Kiểm tra logic hai chiều | Kiểm tra từ trên xuống và từ dưới lên | Cấu trúc hợp lý, đầy đủ |

### 1.3 Kiểm tra logic hai chiều

| Hướng kiểm tra | Câu hỏi cần trả lời |
| --- | --- |
| Trên xuống – Why → How | Các nhánh con có giải thích được *làm thế nào* để đạt mục tiêu của nhánh cha không? |
| Dưới lên – What → So what | Tập hợp các nhánh con có đủ và đúng để tạo thành nhánh cha không? Rút ra được kết luận gì? |

### 1.4 Quy tắc trình bày trên XMind

| Thành phần | Quy tắc |
| --- | --- |
| Cấu trúc sơ đồ | **Logic Chart** (trái → phải) hoặc **Org Chart** (trên → dưới), tùy quan hệ muốn thể hiện |
| Tên nhánh (Node) | Từ khóa ngắn, khoảng 2–5 từ; không đưa cả đoạn giải thích vào tên nhánh |
| Note (F4) | Nội dung dài, ví dụ, mô tả chi tiết |
| Label | Gắn tên công nghệ hoặc trạng thái: `Kafka`, `PostgreSQL`, `MVP`, `Done` |
| Relationship | Biểu diễn liên hệ giữa các nhánh không cùng một nhánh cây (luồng dữ liệu chéo) |
| Boundary | Khoanh vùng các thành phần cùng hệ thống, cùng giai đoạn hoặc phạm vi MVP |

### 1.5 Phím tắt cốt lõi

| Phím tắt | Chức năng |
| --- | --- |
| `Tab` | Tạo nhánh con (đi sâu xuống cấp dưới) |
| `Enter` | Tạo nhánh ngang hàng với nhánh đang chọn |
| `Space` | Nhập hoặc sửa nội dung ô |
| `F4` | Mở Note của nhánh đang chọn |
| `Ctrl + /` | Tìm nhanh tính năng của XMind |
| `Ctrl + V` | Dán văn bản thụt lề để tự tạo cấu trúc cây |

### 1.6 Ví dụ áp dụng vào phát triển phần mềm

Bài toán: *xây dựng chức năng đặt hàng online cho một website bán hàng*. Tầng 1 chia theo **tầng kiến trúc** (một tiêu chí duy nhất nên đạt MECE).

```text
Chức năng đặt hàng online
	Giao diện
		Trang giỏ hàng
		Trang thanh toán
		Lịch sử đơn hàng
	Nghiệp vụ
		Quản lý giỏ hàng
		Tạo đơn hàng
		Xử lý thanh toán
		Gửi thông báo
	Dữ liệu
		Bảng orders
		Bảng order_items
		Bảng payments
	Vận hành
		Hàng đợi gửi mail
		Logging, giám sát
		Kiểm thử tự động
```

Bổ sung trên XMind:

- **Label:** `Django` cho nhánh Nghiệp vụ, `MySQL` cho nhánh Dữ liệu, `Redis Queue` cho Hàng đợi gửi mail.
- **Relationship:** Xử lý thanh toán → Bảng payments ("ghi giao dịch"); Tạo đơn hàng → Hàng đợi gửi mail ("đẩy job").
- **Boundary "MVP":** Trang giỏ hàng, Trang thanh toán, Tạo đơn hàng, Xử lý thanh toán.
- **Kiểm tra hai chiều:** trên xuống – bốn tầng trả lời "làm thế nào để có chức năng đặt hàng"; dưới lên – đủ giao diện, logic, dữ liệu và vận hành thì chức năng chạy được.

![Mindmap chức năng đặt hàng online](images/mindmap-dat-hang-online.jpg)

Từ cây này có thể chuyển thẳng thành danh sách task: mỗi node tầng 3 là một đầu việc giao được cho một người.

### 1.7 Checklist trước khi hoàn thiện sơ đồ

- [ ] Chủ đề trung tâm mô tả đúng mục tiêu cần giải quyết.
- [ ] Các nhánh cấp 1 bao quát những trụ cột quan trọng, không trùng lặp.
- [ ] Mỗi nhánh con đóng góp rõ ràng cho nhánh cha.
- [ ] Mức phân rã đủ cụ thể để chọn công nghệ hoặc giao việc.
- [ ] Liên kết chéo được thể hiện bằng Relationship khi cần.
- [ ] Thông tin dài đã chuyển vào Note để sơ đồ gọn, dễ quét.

---

## 2. Nghiên cứu một sản phẩm – Product Research

### 2.1 Yêu cầu

Chọn một sản phẩm phần mềm và nghiên cứu theo 9 khía cạnh:

| STT | Nội dung | Câu hỏi cần trả lời |
| --- | --- | --- |
| 1 | Product Overview | Sản phẩm là gì? |
| 2 | Business Problem | Sản phẩm giải quyết vấn đề gì? |
| 3 | Target Users | Đối tượng sử dụng là ai? |
| 4 | Features | Sản phẩm có những chức năng nào? |
| 5 | User Flow | Người dùng thao tác như thế nào? |
| 6 | Business Model | Sản phẩm tạo ra doanh thu như thế nào? |
| 7 | Technology | Sản phẩm sử dụng những công nghệ gì? |
| 8 | Competitors | Đối thủ cạnh tranh là ai? |
| 9 | Improvement | Sản phẩm có thể cải tiến điều gì? |

**Kết quả đầu ra:**

- **Mindmap:** sơ đồ tư duy tổng hợp 9 khía cạnh, kèm Note, Label, Relationship, Boundary.
- **Tài liệu phân tích sản phẩm:** trả lời chi tiết từng câu hỏi trong bảng trên.

### 2.2 Sản phẩm được chọn: Green SM

Green SM (tên cũ Xanh SM, đổi tên ngày 13/04/2026) là nền tảng gọi xe và giao hàng thuần điện của GSM, thuộc hệ sinh thái Vingroup. Sau 3 năm, sản phẩm dẫn đầu thị trường gọi xe ô tô Việt Nam với 54,51% thị phần quý I/2026, nhờ đội xe điện đồng nhất, giá cố định và hệ sinh thái Vingroup đứng sau. Số liệu cập nhật đến 18/12/2026.

![Mindmap Green SM](images/mindmap-green-sm.jpg)

> **Báo cáo đầy đủ:** [Nghiên cứu sản phẩm Green SM (`docs/green-sm-product-research.md`)](docs/green-sm-product-research.md) — gồm chi tiết cấu trúc Mindmap (Note, Label, Relationship, Boundary, kiểm tra MECE & logic hai chiều), phân tích 9 khía cạnh, SWOT, đề xuất cải tiến và nguồn tham khảo.

---

## 3. Clean Code và Code Quality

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

---

## 4. 10 Design Patterns và nguyên tắc SOLID

### 4.1 Năm nguyên tắc SOLID

| Chữ | Nguyên tắc | Ý chính |
| --- | --- | --- |
| **S** | Single Responsibility Principle | Một class chỉ có một lý do để thay đổi |
| **O** | Open/Closed Principle | Mở cho mở rộng, đóng với sửa đổi |
| **L** | Liskov Substitution Principle | Class con thay được class cha mà không làm sai chương trình |
| **I** | Interface Segregation Principle | Không ép class phụ thuộc vào interface nó không dùng |
| **D** | Dependency Inversion Principle | Phụ thuộc vào abstraction, không phụ thuộc implementation cụ thể |

Python không có từ khoá `interface`. Hai cách khai báo "interface": `abc.ABC` với `@abstractmethod` (class con phải kế thừa và cài đủ method) hoặc `typing.Protocol` (chỉ cần có đúng method là khớp, không cần kế thừa).

#### S – Single Responsibility

```python
# Vi phạm: một class vừa lưu dữ liệu, vừa xuất PDF, vừa gửi mail
class InvoiceService:
    def save(self, invoice: Invoice) -> None: ...
    def export_pdf(self, invoice: Invoice) -> bytes: ...
    def email_to_customer(self, invoice: Invoice) -> None: ...


# Tuân thủ: mỗi class một lý do để thay đổi
class InvoiceRepository:
    def save(self, invoice: Invoice) -> None: ...


class InvoicePdfExporter:
    def export(self, invoice: Invoice) -> bytes: ...


class InvoiceMailer:
    def send(self, invoice: Invoice) -> None: ...
```

#### O – Open/Closed

```python
# Vi phạm: thêm loại giảm giá mới phải sửa hàm cũ
def discount(kind: str, amount: float) -> float:
    if kind == "percent":
        return amount * 0.1
    if kind == "fixed":
        return 50_000
    return 0


# Tuân thủ: thêm loại mới bằng class mới, không sửa code cũ
class DiscountRule(Protocol):
    def apply(self, amount: float) -> float: ...


@dataclass
class PercentDiscount:
    rate: float

    def apply(self, amount: float) -> float:
        return amount * self.rate


@dataclass
class FixedDiscount:
    value: float

    def apply(self, amount: float) -> float:
        return min(self.value, amount)
```

#### L – Liskov Substitution

```python
# Vi phạm: Penguin là Bird nhưng không bay được, gọi fly() sẽ lỗi
class Bird:
    def fly(self) -> str:
        return "flying"


class Penguin(Bird):
    def fly(self) -> str:
        raise NotImplementedError("Penguins cannot fly")


# Tuân thủ: chỉ loài bay được mới có khả năng bay
class Bird: ...


class FlyingBird(Bird):
    def fly(self) -> str:
        return "flying"


class Sparrow(FlyingBird): ...


class Penguin(Bird): ...
```

Dấu hiệu vi phạm: class con ném `NotImplementedError` cho method của cha, hoặc code phải kiểm tra `isinstance` trước khi gọi.

#### I – Interface Segregation

```python
# Vi phạm: máy in thường bị ép cài scan và fax
class Machine(ABC):
    @abstractmethod
    def print_document(self, doc: Document) -> None: ...

    @abstractmethod
    def scan_document(self, doc: Document) -> None: ...

    @abstractmethod
    def fax_document(self, doc: Document) -> None: ...


# Tuân thủ: tách interface nhỏ, class chỉ cài cái cần
class Printer(Protocol):
    def print_document(self, doc: Document) -> None: ...


class Scanner(Protocol):
    def scan_document(self, doc: Document) -> None: ...


class SimplePrinter:
    def print_document(self, doc: Document) -> None: ...


class OfficeMachine:
    def print_document(self, doc: Document) -> None: ...
    def scan_document(self, doc: Document) -> None: ...
```

#### D – Dependency Inversion

```python
# Vi phạm: tự tạo phụ thuộc cụ thể bên trong
class OrderService:
    def __init__(self) -> None:
        self._orders = MySqlOrderRepository()


# Tuân thủ: phụ thuộc abstraction, nhận implementation từ bên ngoài
class OrderRepository(Protocol):
    def find_by_id(self, order_id: int) -> Order | None: ...


class OrderService:
    def __init__(self, orders: OrderRepository) -> None:
        self._orders = orders


# Nơi lắp ráp ứng dụng (composition root) chọn implementation
service = OrderService(orders=SqlAlchemyOrderRepository(session))
# Khi test, thay bằng bản giả trong bộ nhớ
test_service = OrderService(orders=InMemoryOrderRepository())
```

### 4.2 Mười Design Patterns nên học

| STT | Pattern | Nhóm | Mục đích |
| --- | --- | --- | --- |
| 1 | Singleton | Creational | Kiểm soát một instance duy nhất |
| 2 | Factory Method | Creational | Tách logic khởi tạo đối tượng |
| 3 | Abstract Factory | Creational | Tạo nhóm đối tượng liên quan |
| 4 | Builder | Creational | Xây dựng đối tượng phức tạp từng bước |
| 5 | Adapter | Structural | Kết nối các interface không tương thích |
| 6 | Decorator | Structural | Mở rộng hành vi mà không sửa class gốc |
| 7 | Facade | Structural | Đơn giản hoá hệ thống phức tạp |
| 8 | Strategy | Behavioral | Thay đổi thuật toán linh hoạt |
| 9 | Observer | Behavioral | Thông báo khi trạng thái thay đổi |
| 10 | Repository | Kiến trúc | Tách logic truy xuất dữ liệu |

Repository không thuộc 23 GoF Design Patterns mà là pattern kiến trúc truy xuất dữ liệu, nhưng rất hữu ích khi làm việc với ORM như SQLAlchemy hoặc Django ORM.

**Khi học mỗi pattern, trả lời 6 câu:** vấn đề nó giải quyết là gì · cấu trúc gồm những thành phần nào · ví dụ thực tế · ưu điểm · nhược điểm · khi nào nên và không nên dùng.

#### 1. Singleton

- **Vấn đề:** cần đúng một đối tượng dùng chung (cấu hình, kết nối, logger).
- **Cấu trúc:** class kiểm soát việc tạo instance và luôn trả về cùng một đối tượng.

```python
class AppConfig:
    _instance: "AppConfig | None" = None
    _items: dict[str, object]

    def __new__(cls) -> "AppConfig":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._items = {"app_name": "Shop"}
        return cls._instance

    def get(self, key: str, default: object = None) -> object:
        return self._items.get(key, default)


assert AppConfig() is AppConfig()  # luôn là một đối tượng
```

- **Cách Pythonic hơn:** module chỉ được nạp một lần, nên một biến cấp module đã là singleton: trong `config.py` viết `settings = Settings()`, nơi khác `from config import settings`. Module `logging` dùng cách này: `logging.getLogger("app")` luôn trả cùng một logger.
- **Ưu:** tiết kiệm tài nguyên, một điểm truy cập. **Nhược:** là trạng thái toàn cục, khó test, dễ bị lạm dụng.
- **Nên dùng:** tài nguyên thật sự chỉ cần một. **Không nên:** chỉ để "gọi cho tiện" từ mọi nơi.

#### 2. Factory Method

- **Vấn đề:** code cần tạo đối tượng nhưng không nên biết class cụ thể nào được tạo.
- **Cấu trúc:** class cha khai báo method tạo đối tượng; class con quyết định tạo loại nào.

```python
class Notifier(ABC):
    @abstractmethod
    def send(self, to: str, message: str) -> None: ...


class EmailNotifier(Notifier):
    def send(self, to: str, message: str) -> None:
        print(f"Email tới {to}: {message}")


class SmsNotifier(Notifier):
    def send(self, to: str, message: str) -> None:
        print(f"SMS tới {to}: {message}")


class NotificationService(ABC):
    @abstractmethod
    def create_notifier(self) -> Notifier:  # factory method
        ...

    def notify(self, to: str, message: str) -> None:
        self.create_notifier().send(to, message)


class EmailNotificationService(NotificationService):
    def create_notifier(self) -> Notifier:
        return EmailNotifier()


EmailNotificationService().notify("an@example.com", "Đơn hàng đã giao")
```

- **Ưu:** thêm loại mới không sửa code dùng nó (Open/Closed). **Nhược:** thêm nhiều class con.
- **Nên dùng:** có nhiều biến thể cùng interface. **Không nên:** chỉ có một loại đối tượng và không có kế hoạch thêm.

#### 3. Abstract Factory

- **Vấn đề:** cần tạo **một nhóm** đối tượng đi cùng nhau và phải đồng bộ (ví dụ cùng một nhà cung cấp thanh toán).
- **Cấu trúc:** interface factory có nhiều method tạo; mỗi factory cụ thể tạo trọn một "họ" sản phẩm.

```python
class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: int) -> str: ...


class RefundService(ABC):
    @abstractmethod
    def refund(self, transaction_id: str) -> bool: ...


class PaymentProviderFactory(ABC):
    @abstractmethod
    def create_gateway(self) -> PaymentGateway: ...

    @abstractmethod
    def create_refund_service(self) -> RefundService: ...


class VnpayFactory(PaymentProviderFactory):
    def create_gateway(self) -> PaymentGateway:
        return VnpayGateway()

    def create_refund_service(self) -> RefundService:
        return VnpayRefundService()


class MomoFactory(PaymentProviderFactory):
    def create_gateway(self) -> PaymentGateway:
        return MomoGateway()

    def create_refund_service(self) -> RefundService:
        return MomoRefundService()


def checkout(factory: PaymentProviderFactory, amount: int) -> str:
    return factory.create_gateway().charge(amount)  # không biết là VNPay hay MoMo
```

- **Ưu:** bảo đảm các đối tượng cùng họ, đổi cả họ bằng một dòng. **Nhược:** thêm một loại sản phẩm mới phải sửa mọi factory.
- **Nên dùng:** nhiều họ sản phẩm song song. **Không nên:** chỉ có một sản phẩm (dùng Factory Method là đủ).

#### 4. Builder

- **Vấn đề:** đối tượng có nhiều tham số tùy chọn, hoặc phải lắp ráp và kiểm tra qua nhiều bước.
- **Cấu trúc:** các method gán từng phần (trả `self` để nối chuỗi), method `build()` kiểm tra và tạo đối tượng cuối.

```python
@dataclass(frozen=True)
class Report:
    title: str
    columns: tuple[str, ...]
    date_from: str | None


class ReportBuilder:
    def __init__(self) -> None:
        self._title = "Report"
        self._columns: tuple[str, ...] = ()
        self._date_from: str | None = None

    def title(self, title: str) -> "ReportBuilder":
        self._title = title
        return self

    def columns(self, *columns: str) -> "ReportBuilder":
        self._columns = columns
        return self

    def date_from(self, date: str) -> "ReportBuilder":
        self._date_from = date
        return self

    def build(self) -> Report:
        if not self._columns:
            raise ValueError("Report cần ít nhất một cột")
        return Report(self._title, self._columns, self._date_from)


report = ReportBuilder().title("Doanh thu").columns("date", "total").date_from("2026-01-01").build()
```

- **Ví dụ thực tế:** SQLAlchemy xây câu truy vấn từng bước: `select(Order).where(Order.status == "paid").order_by(Order.total.desc()).limit(10)`.
- **Lưu ý Python:** trường hợp đơn giản chỉ cần `dataclass` với giá trị mặc định và tham số keyword; Builder đáng dùng khi cần lắp ráp nhiều bước hoặc kiểm tra trước khi tạo.
- **Ưu:** code tạo đối tượng dễ đọc, kiểm soát từng bước. **Nhược:** thêm class, dài hơn khi đối tượng đơn giản.

#### 5. Adapter

- **Vấn đề:** muốn dùng một class có sẵn (thư viện cũ, API bên thứ ba) nhưng interface của nó không khớp với code của mình.
- **Cấu trúc:** class Adapter cài interface mình cần, bên trong gọi sang class cũ.

```python
# Thư viện cũ, không sửa được
class LegacySmsClient:
    def send_text(self, phone: str, body: str, priority: int) -> int:
        print(f"[legacy] {phone} ({priority}): {body}")
        return 0


# Adapter: làm thư viện cũ khớp với interface Notifier
class LegacySmsAdapter(Notifier):
    def __init__(self, client: LegacySmsClient) -> None:
        self._client = client

    def send(self, to: str, message: str) -> None:
        self._client.send_text(to, message, priority=1)


notifier: Notifier = LegacySmsAdapter(LegacySmsClient())
notifier.send("0900000000", "Mã OTP: 123456")
```

- **Ưu:** tái sử dụng code cũ, cô lập phụ thuộc bên ngoài. **Nhược:** thêm một lớp trung gian.

#### 6. Decorator

- **Vấn đề:** cần thêm hành vi (cache, log, đo thời gian) mà không sửa class gốc và không tạo cây kế thừa phức tạp.
- **Cấu trúc:** Decorator có cùng interface với đối tượng gốc, bọc đối tượng gốc và thêm hành vi trước/sau khi gọi.

```python
class ProductRepository(Protocol):
    def find(self, product_id: int) -> Product | None: ...


class CachedProductRepository:
    def __init__(self, inner: ProductRepository) -> None:
        self._inner = inner
        self._cache: dict[int, Product | None] = {}

    def find(self, product_id: int) -> Product | None:
        if product_id not in self._cache:
            self._cache[product_id] = self._inner.find(product_id)
        return self._cache[product_id]


products: ProductRepository = CachedProductRepository(SqlProductRepository(session))
```

- **Lưu ý Python:** cú pháp `@decorator` cho hàm (ví dụ `@functools.lru_cache`) cùng ý tưởng "bọc để thêm hành vi", nhưng áp dụng cho hàm; Decorator pattern bọc đối tượng.
- **Ưu:** thêm hoặc bỏ hành vi linh hoạt, tuân thủ Open/Closed. **Nhược:** nhiều lớp bọc khó debug.

#### 7. Facade

- **Vấn đề:** một nghiệp vụ cần gọi nhiều hệ thống con; code gọi bị rối.
- **Cấu trúc:** một class cung cấp method đơn giản, bên trong điều phối các hệ thống con.

```python
class CheckoutFacade:
    def __init__(
        self,
        inventory: InventoryService,
        payment: PaymentService,
        shipping: ShippingService,
        mailer: OrderMailer,
    ) -> None:
        self._inventory = inventory
        self._payment = payment
        self._shipping = shipping
        self._mailer = mailer

    def place_order(self, cart: Cart, user: User) -> Order:
        self._inventory.reserve(cart)
        order = self._payment.charge(cart, user)
        self._shipping.schedule(order)
        self._mailer.send_confirmation(order)
        return order
```

- **Ví dụ thực tế:** thư viện `requests` là một facade: `requests.get(url)` che đi việc quản lý kết nối, mã hoá, xử lý header của các thư viện tầng dưới.
- **Ưu:** code gọi đơn giản, giảm phụ thuộc. **Nhược:** Facade dễ phình thành "God class" nếu nhồi quá nhiều việc.

#### 8. Strategy

- **Vấn đề:** cùng một việc có nhiều cách làm (thuật toán), chọn lúc chạy; tránh chuỗi `if/elif` dài.
- **Cấu trúc:** interface chung cho các thuật toán; class dùng nhận một strategy qua constructor hoặc tham số.

```python
class ShippingFeeStrategy(Protocol):
    def calculate(self, weight_kg: float, distance_km: float) -> int: ...


class StandardShipping:
    def calculate(self, weight_kg: float, distance_km: float) -> int:
        return int(15_000 + 2_000 * distance_km)


class ExpressShipping:
    def calculate(self, weight_kg: float, distance_km: float) -> int:
        return int(30_000 + 4_000 * distance_km + 5_000 * weight_kg)


class ShippingCalculator:
    def __init__(self, strategy: ShippingFeeStrategy) -> None:
        self._strategy = strategy

    def fee(self, weight_kg: float, distance_km: float) -> int:
        return self._strategy.calculate(weight_kg, distance_km)


print(ShippingCalculator(StandardShipping()).fee(2, 5))  # 25000
print(ShippingCalculator(ExpressShipping()).fee(2, 5))   # 60000
```

- **Lưu ý Python:** hàm là đối tượng, nên strategy đơn giản có thể chỉ là một hàm truyền vào, ví dụ `sorted(orders, key=lambda o: o.total)`.
- **Ưu:** thêm thuật toán không sửa code cũ, dễ test từng thuật toán. **Nhược:** nhiều class nhỏ; người gọi phải biết chọn strategy nào.

#### 9. Observer

- **Vấn đề:** khi một sự kiện xảy ra, nhiều phần khác cần phản ứng, nhưng không muốn nơi phát sự kiện biết hết các phần đó.
- **Cấu trúc:** Subject (ở đây là `EventBus`) giữ danh sách observer; khi có sự kiện thì gọi lần lượt từng observer.

```python
from collections import defaultdict
from collections.abc import Callable


class EventBus:
    def __init__(self) -> None:
        self._listeners: dict[type, list[Callable[[object], None]]] = defaultdict(list)

    def subscribe(self, event_type: type, listener: Callable[[object], None]) -> None:
        self._listeners[event_type].append(listener)

    def publish(self, event: object) -> None:
        for listener in self._listeners[type(event)]:
            listener(event)


@dataclass(frozen=True)
class OrderPlaced:
    order_id: int


def send_order_confirmation(event: OrderPlaced) -> None:
    print(f"Gửi email xác nhận đơn {event.order_id}")


def decrease_stock(event: OrderPlaced) -> None:
    print(f"Trừ tồn kho cho đơn {event.order_id}")


bus = EventBus()
bus.subscribe(OrderPlaced, send_order_confirmation)
bus.subscribe(OrderPlaced, decrease_stock)
bus.publish(OrderPlaced(order_id=42))  # nơi phát không biết ai đang lắng nghe
```

- **Ví dụ thực tế:** Django signals (`post_save` gọi các hàm đã đăng ký mỗi khi một model được lưu).
- **Ưu:** giảm phụ thuộc, thêm phản ứng mới không sửa nơi phát. **Nhược:** luồng chạy khó theo dõi, thứ tự observer cần chú ý.

#### 10. Repository

- **Vấn đề:** logic nghiệp vụ trộn lẫn với câu truy vấn database; khó test, khó đổi nguồn dữ liệu.
- **Cấu trúc:** interface khai báo thao tác dữ liệu theo ngôn ngữ nghiệp vụ; mỗi implementation làm việc với một nguồn dữ liệu.

```python
class OrderRepository(Protocol):
    def find_by_id(self, order_id: int) -> Order | None: ...
    def paid_orders_of(self, user_id: int) -> list[Order]: ...


class SqlAlchemyOrderRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def find_by_id(self, order_id: int) -> Order | None:
        return self._session.get(Order, order_id)

    def paid_orders_of(self, user_id: int) -> list[Order]:
        stmt = (
            select(Order)
            .where(Order.user_id == user_id, Order.status == "paid")
            .order_by(Order.created_at.desc())
        )
        return list(self._session.scalars(stmt))


class InMemoryOrderRepository:
    """Bản giả dùng khi test, không cần database."""

    def __init__(self, orders: list[Order] | None = None) -> None:
        self._orders = {order.id: order for order in orders or []}

    def find_by_id(self, order_id: int) -> Order | None:
        return self._orders.get(order_id)

    def paid_orders_of(self, user_id: int) -> list[Order]:
        return [o for o in self._orders.values() if o.user_id == user_id and o.status == "paid"]
```

- **Ưu:** tách nghiệp vụ khỏi dữ liệu, dễ thay bằng bản giả khi test, kết hợp tốt với Dependency Inversion. **Nhược:** với ORM mạnh, dễ thành lớp bọc thừa nếu chỉ chuyển tiếp `get()`, `all()`.
- **Nên dùng:** truy vấn phức tạp, dùng lại nhiều nơi, cần test không chạm database.

### 4.3 Liên hệ giữa Design Patterns và SOLID

| Pattern | Nguyên tắc SOLID thể hiện rõ nhất |
| --- | --- |
| Factory Method, Abstract Factory | Open/Closed, Dependency Inversion |
| Builder | Single Responsibility (tách việc lắp ráp khỏi đối tượng) |
| Adapter | Dependency Inversion, Interface Segregation |
| Decorator | Open/Closed, Single Responsibility |
| Facade | Single Responsibility ở phía code gọi |
| Strategy | Open/Closed, Liskov Substitution |
| Observer | Open/Closed, Single Responsibility |
| Repository | Dependency Inversion, Single Responsibility |
| Singleton | Dễ vi phạm Dependency Inversion nếu gọi trực tiếp `AppConfig()` khắp nơi thay vì truyền vào |

---

## 5. Autonomy at Work – Tính tự chủ trong công việc

Autonomy là khả năng chủ động thực hiện công việc mà không cần người quản lý hướng dẫn từng bước. Autonomy **không** có nghĩa là phải tự giải quyết mọi thứ: khi gặp khó khăn, cần chủ động tìm hiểu, thử nghiệm và đặt câu hỏi có đầy đủ ngữ cảnh.

### 5.1 Quy trình 7 bước

| Bước | Việc cần làm | Đầu ra |
| --- | --- | --- |
| 1. Tiếp nhận công việc | Đọc kỹ task, ghi lại mục tiêu, hạn chót, người liên quan | Hiểu "xong là thế nào" |
| 2. Phân tích và làm rõ yêu cầu | Liệt kê điểm chưa rõ, hỏi một lần đủ các câu; dựng mindmap Top-down nếu task lớn | Yêu cầu đã chốt, tiêu chí nghiệm thu |
| 3. Chủ động nghiên cứu giải pháp | Đọc code hiện có, tài liệu, thử nghiệm nhỏ; so sánh 2–3 phương án | Phương án đề xuất kèm lý do |
| 4. Lập kế hoạch thực hiện | Chia task nhỏ, ước lượng thời gian, xác định rủi ro | Danh sách đầu việc và mốc |
| 5. Thực hiện và tự kiểm tra | Code theo kế hoạch, viết test, tự review, chạy công cụ chất lượng (mục 3) | Code đạt checklist |
| 6. Báo cáo kết quả | Báo cáo kết quả, phần chưa xong, rủi ro; không đợi bị hỏi | Báo cáo ngắn, rõ |
| 7. Tiếp nhận feedback và cải tiến | Ghi lại góp ý, sửa, rút kinh nghiệm cho lần sau | Bài học áp dụng cho task sau |

### 5.2 Cách đặt câu hỏi có ngữ cảnh

Một câu hỏi tốt giúp người được hỏi trả lời trong một lần, không phải hỏi ngược lại.

```text
Bối cảnh:   Đang làm task [mã/link task], mục tiêu là [...].
Vấn đề:     Khi [thao tác], hệ thống [kết quả thực tế], mong đợi là [kết quả đúng].
            Log/ảnh chụp: [...]
Đã thử:     1. [...] → [kết quả]
            2. [...] → [kết quả]
Giả thuyết: Mình nghĩ nguyên nhân là [...] vì [...].
Câu hỏi:    [Câu hỏi cụ thể] / Cần anh/chị chọn giữa phương án A và B.
```

| Câu hỏi chưa tốt | Câu hỏi tốt |
| --- | --- |
| "Anh ơi code em lỗi, anh xem giúp." | "API tạo đơn trả 500 khi giỏ hàng có sản phẩm hết hàng. Log báo `Undefined index: stock`. Em đã kiểm tra seed data và thử với sản phẩm còn hàng thì chạy đúng. Em nghĩ cần kiểm tra tồn kho trước khi tạo đơn. Anh xem hướng này có đúng không?" |

### 5.3 Khi nào tự xử lý, khi nào hỏi

| Tình huống | Hành động |
| --- | --- |
| Lỗi kỹ thuật có thể tra cứu, thử nghiệm | Tự tìm hiểu trong một khoảng thời gian giới hạn (timebox), ví dụ 30–60 phút, ghi lại những gì đã thử |
| Hết timebox mà không tiến triển | Hỏi theo mẫu ở mục 5.2 |
| Yêu cầu nghiệp vụ mơ hồ | Hỏi sớm, không tự đoán |
| Quyết định ảnh hưởng người khác (đổi API, xoá dữ liệu, đổi kiến trúc) | Đề xuất phương án và xin xác nhận trước khi làm |
| Có rủi ro trễ hạn | Báo ngay khi phát hiện, kèm phương án |

Khoảng 30–60 phút chỉ là gợi ý; nên thống nhất với trưởng nhóm cho phù hợp mức độ task.

### 5.4 Dấu hiệu tự chủ tốt và chưa tốt

| Tự chủ tốt | Chưa tốt |
| --- | --- |
| Hiểu rõ "xong là thế nào" trước khi bắt đầu | Bắt đầu code ngay khi chưa hiểu yêu cầu |
| Đến hỏi kèm những gì đã thử và giả thuyết | Hỏi ngay khi gặp lỗi, không kèm thông tin |
| Chủ động báo tiến độ và rủi ro | Chỉ báo khi được hỏi |
| Đề xuất phương án để người khác chọn | Chờ được chỉ từng bước |
| Ghi lại bài học và áp dụng lại | Lặp lại cùng một lỗi |

### 5.5 Checklist rèn luyện

- [ ] Mỗi task đều viết lại mục tiêu và tiêu chí hoàn thành bằng lời của mình.
- [ ] Gom các câu hỏi chưa rõ và hỏi một lần.
- [ ] Đặt timebox khi tự tìm hiểu, ghi lại những gì đã thử.
- [ ] Đưa ít nhất một phương án đề xuất khi xin ý kiến.
- [ ] Báo cáo kết quả và rủi ro mà không đợi bị hỏi.
- [ ] Ghi lại feedback và bài học sau mỗi task.
