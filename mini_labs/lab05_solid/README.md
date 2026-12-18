# Lab 05 – SOLID: tận mắt thấy cái giá của việc vi phạm

Liên quan: mục 4.1 (năm nguyên tắc SOLID).

**Mục tiêu:** mỗi nguyên tắc có một bản code **vi phạm** (đã viết sẵn) và một bản **tuân thủ** (bạn viết). Test kiểm tra bản tuân thủ, đồng thời chỉ ra vì sao bản vi phạm gây khó.

**Thời gian gợi ý:** 2–3 giờ, có thể chia làm nhiều buổi (mỗi file một bài).

| Bài | File | Bản vi phạm | Bạn cần làm |
| --- | --- | --- | --- |
| S | `start/srp.py` | `InvoiceService` vừa tính tiền, vừa tạo nội dung, vừa gửi | Tách thành `InvoiceCalculator`, `InvoiceRenderer`, `InvoiceSender`, ghép lại bằng `InvoiceWorkflow` |
| O | `start/ocp.py` | `discount_bad` dùng chuỗi `if/elif` | Viết `FixedDiscount`, `VipDiscount` mà **không sửa** `checkout_total` |
| L | `start/lsp.py` | `OldGiftCardPayment.refund` ném lỗi dù class cha hứa có `refund` | Thiết kế lại cây kế thừa để thẻ quà tặng không phải "giả vờ" hoàn tiền được |
| I | `start/isp.py` | `OldSimplePrinter` bị ép cài `scan` và `fax` | Viết `SimplePrinter`, `OfficeMachine` theo các interface nhỏ |
| D | `start/dip.py` | `OldOrderService` tự tạo kết nối MySQL bên trong, không test được | Viết `InMemoryOrderRepository` và `OrderService` nhận repository từ ngoài vào |

## Chạy test

Chạy từng bài khi làm:

```powershell
pytest lab05_solid -k srp
pytest lab05_solid -k ocp
pytest lab05_solid -k lsp
pytest lab05_solid -k isp
pytest lab05_solid -k dip
```

Chạy cả lab và đối chiếu lời giải:

```powershell
pytest lab05_solid
pytest lab05_solid --target=solution
```

## Bài thêm cho chữ O: đếm chỗ phải sửa

Yêu cầu mới: thêm loại giảm giá "sinh nhật" giảm 50.000đ.

1. Thêm vào `discount_bad`. Ghi lại: bạn đã phải mở và sửa hàm có sẵn bao nhiêu chỗ? Có nguy cơ làm hỏng loại giảm giá cũ không?
2. Thêm `BirthdayDiscount` vào bản tuân thủ. Ghi lại: có phải sửa dòng code cũ nào không?

## Câu hỏi sau lab

- **S:** muốn đổi hoá đơn sang HTML thì ở bản tách lớp, phải sửa class nào? Ở bản gộp thì sao? (test `test_srp_renderer_can_be_swapped` minh hoạ điều này)
- **L:** dấu hiệu nào trong code cho thấy vi phạm Liskov? (gợi ý: `NotImplementedError`, `isinstance` trước khi gọi)
- **D:** vì sao `OldOrderService` không viết được unit test, còn `OrderService` thì được?
