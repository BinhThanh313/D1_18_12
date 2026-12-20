# Lab 08 – Hệ thống Đặt hàng & Thanh toán Tích hợp (Capstone)

Liên quan: mục 1.6 (Đặt hàng online), mục 3 (Clean Code & Code Quality), mục 4 (SOLID & 10 Design Patterns).

**Mục tiêu:** kết hợp đồng thời **5 nguyên tắc SOLID**, **7 Design Patterns** và **Code Quality mức nghiêm ngặt** trong cùng một ứng dụng nhiều module chạy thật với cả `InMemory` (Fake) và `SQLite` (database thật).

**Thời gian gợi ý:** 4–6 giờ, chia thành 5 chặng nhỏ từ lõi Domain ra ngoài.

---

## Bản đồ kiến trúc & Pattern

| File | Vai trò | Pattern / SOLID / Clean Code |
| --- | --- | --- |
| `domain.py` | Value Objects (`Money`, `Email`), Entity (`Order`), Domain Events & Exceptions | Chống *Primitive Obsession*, bất biến (invariant) |
| `ports.py` | Các `Protocol` nhỏ gọn | **ISP** + **DIP** (consumer-defined interfaces) |
| `strategies.py` | Chính sách giảm giá & phí vận chuyển | **Strategy** + **OCP** |
| `adapters.py` | Kết nối `LegacyVnpayClient` + bọc Retry & Logging | **Adapter** + **Decorator** (xếp chồng nhiều lớp) |
| `repositories.py` | Lưu đơn & tồn kho (`InMemory` & `SQLite`) | **Repository** + **Unit of Work** + **LSP** |
| `events.py` | Phát sự kiện sau thanh toán | **Observer** (có `unsubscribe` và cô lập lỗi listener) |
| `checkout.py` | Điều phối toàn bộ luồng đặt hàng | **Facade** + Separation of Concerns |
| `bootstrap.py` | Lắp ráp toàn bộ phụ thuộc theo cấu hình | **Composition Root** (Pure DI thay thế anti-pattern Singleton) |

---

## Lộ trình thực hành 5 chặng

Đứng trong thư mục `mini_labs`, làm từng chặng trong `start/orderflow/` và chạy file test tương ứng (thêm `--target=start` khi tự làm):

1. **Chặng 1 – Domain (`domain.py`):**
   Cài `Money`, `Email`, các phương thức chuyển trạng thái `Order.mark_paid / mark_failed / cancel`.
   ```powershell
   pytest lab08_order_checkout/tests/test_domain.py --target=start
   ```
2. **Chặng 2 – Policies & Payment Pipeline (`strategies.py`, `adapters.py`):**
   Cài các chiến lược giảm giá/ship; cài `LegacyVnpayAdapter`, `RetryPaymentGateway` (chỉ thử lại với `PaymentTransientError`) và `LoggingPaymentGateway`.
   ```powershell
   pytest lab08_order_checkout/tests/test_strategies.py lab08_order_checkout/tests/test_adapters_decorators.py --target=start
   ```
3. **Chặng 3 – Repository & Unit of Work (`repositories.py`):**
   Đọc `SqliteUnitOfWork` có sẵn để nắm hợp đồng, sau đó cài `InMemoryOrderRepository`, `InMemoryInventoryRepository` và `InMemoryUnitOfWork` có snapshot/rollback.
   ```powershell
   pytest lab08_order_checkout/tests/test_repository_contract.py --target=start
   ```
4. **Chặng 4 – Event Bus (`events.py`):**
   Cài `subscribe`, `unsubscribe`, `publish` có cô lập lỗi từng listener.
   ```powershell
   pytest lab08_order_checkout/tests/test_events.py --target=start
   ```
5. **Chặng 5 – Checkout Facade & Composition Root (`checkout.py`, `bootstrap.py`):**
   Cài `CheckoutService.place_order` và `build_checkout_app`.
   ```powershell
   pytest lab08_order_checkout/tests/test_checkout_integration.py --target=start
   ```

---

## Kiểm tra chất lượng nâng cao (Quality Gate)

Sau khi test xanh, chạy đủ 3 lệnh kiểm tra nghiêm ngặt (không báo bất kỳ lỗi nào):

```powershell
pytest lab08_order_checkout
mypy --strict lab08_order_checkout/solution/orderflow
ruff check --select E,F,I,B,UP,SIM,N,C90 lab08_order_checkout/solution/orderflow
ruff format --check lab08_order_checkout/solution/orderflow
```

---

## Câu hỏi suy nghĩ sau khi hoàn thành

1. **Thứ tự bọc Decorator:** Trong `bootstrap.py`, `LoggingPaymentGateway` bọc ngoài `RetryPaymentGateway`. Điều gì thay đổi nếu đảo ngược thứ tự (`Retry` bọc ngoài `Logging`)? Khi nào bạn muốn log từng lần retry, khi nào chỉ muốn log kết quả cuối?
2. **LSP & Contract Test:** Nếu `InMemoryUnitOfWork` không có cơ chế snapshot/rollback, `test_repository_contract.py` sẽ phát hiện điều gì? Vì sao unit test chỉ dùng Fake đơn giản có thể che giấu lỗi này?
3. **Khi nào KHÔNG nên dùng kiến trúc này:** Nếu ứng dụng chỉ là một script nhỏ hoặc CRUD 2 bảng đơn giản, việc tách 8 module với `Protocol` + `UnitOfWork` + `EventBus` có phải là over-engineering không? Dấu hiệu nào cho thấy hệ thống đã đủ lớn để áp dụng?
