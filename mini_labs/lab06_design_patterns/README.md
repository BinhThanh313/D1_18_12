# Lab 06 – 10 Design Patterns

Liên quan: mục 4.2 (10 Design Patterns) và 4.3 (liên hệ với SOLID).

**Mục tiêu:** tự tay viết phần cốt lõi của từng pattern, rồi để test chứng minh pattern đó giải quyết đúng vấn đề nó hứa.

**Thời gian gợi ý:** 30–45 phút mỗi pattern; nên chia làm 3–4 buổi.

| # | Pattern | File | Bạn cần làm | Test chứng minh điều gì |
| --- | --- | --- | --- | --- |
| 1 | Singleton | `start/p01_singleton.py` | `AppConfig.__new__` luôn trả cùng một đối tượng | Hai lần gọi `AppConfig()` là một; test phải tự "reset" trạng thái toàn cục (nhược điểm) |
| 2 | Factory Method | `start/p02_factory_method.py` | `SmsNotificationService`, thêm kênh Zalo | Thêm kênh mới không phải sửa `NotificationService` |
| 3 | Abstract Factory | `start/p03_abstract_factory.py` | `MomoFactory` và hai sản phẩm của nó | Giao dịch MoMo chỉ hoàn được bằng dịch vụ hoàn tiền MoMo (cùng "họ") |
| 4 | Builder | `start/p04_builder.py` | `between`, `limit`, `build` có kiểm tra | Không tạo được báo cáo sai (không có cột, ngày đảo ngược) |
| 5 | Adapter | `start/p05_adapter.py` | Chuyển số điện thoại, gọi thư viện SMS cũ | Code mới dùng thư viện cũ qua interface của mình |
| 6 | Decorator | `start/p06_decorator.py` | Lớp bọc cache và lớp bọc ghi log | Thêm hành vi mà không sửa class gốc; bọc chồng nhiều lớp |
| 7 | Facade | `start/p07_facade.py` | `CheckoutFacade.place_order` | Một lời gọi điều phối 4 hệ thống con, kể cả khi lỗi giữa chừng |
| 8 | Strategy | `start/p08_strategy.py` | Thêm `EconomyShipping`, chọn chiến lược rẻ nhất | Đổi thuật toán lúc chạy, không có chuỗi `if/elif` |
| 9 | Observer | `start/p09_observer.py` | `EventBus`: đăng ký, huỷ đăng ký, phát sự kiện | Nơi phát không biết ai đang nghe |
| 10 | Repository | `start/p10_repository.py` | `InMemoryOrderRepository` | **Cùng một bộ test** chạy được cho cả bản SQLite và bản trong bộ nhớ |

## Chạy test

Từng pattern (đứng trong thư mục `mini_labs`):

```powershell
pytest lab06_design_patterns/tests/test_p01_singleton.py
pytest lab06_design_patterns/tests/test_p08_strategy.py
```

Cả lab và đối chiếu lời giải:

```powershell
pytest lab06_design_patterns
pytest lab06_design_patterns --target=solution
```

## Thứ tự gợi ý

Strategy → Observer → Decorator → Adapter → Repository → Factory Method → Abstract Factory → Builder → Facade → Singleton.

Bắt đầu với Strategy và Observer vì dễ thấy lợi ích nhất; để Singleton cuối cùng vì bài học chính của nó là *khi nào không nên dùng*.

## Phiếu ghi chép sau mỗi pattern

Sau khi test xanh, trả lời 6 câu (theo mục 4.2 của tài liệu) bằng lời của bạn, không chép lại tài liệu:

```text
Pattern:
1. Vấn đề nó giải quyết:
2. Các thành phần trong code của lab:
3. Một chỗ mình từng gặp (hoặc có thể gặp) trong dự án thật:
4. Ưu điểm thấy được qua lab:
5. Nhược điểm thấy được qua lab:
6. Khi nào KHÔNG nên dùng:
```

## Mở rộng (không bắt buộc)

- **Decorator:** thêm `TimingProductRepository` đo thời gian mỗi lần `find`.
- **Observer:** nếu một listener ném lỗi, các listener sau có còn chạy không? Viết test và quyết định hành vi mong muốn.
- **Repository:** thêm method `cancel(order_id)` vào interface; viết test trước, cài cho cả hai bản.
