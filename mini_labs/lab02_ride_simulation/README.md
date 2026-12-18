# Lab 02 – Mô phỏng luồng đặt xe (Product Research → logic hệ thống)

Liên quan: mục 2 (Nghiên cứu một sản phẩm), phần Green SM: User Flow (2.4.5), Business Problem (2.4.2), Technology (2.4.7).

**Mục tiêu:** thấy những gì đã nghiên cứu ở mức sản phẩm (luồng người dùng, vấn đề giá, đội xe điện) biến thành logic mà lập trình viên phải viết.

**Thời gian gợi ý:** 90–120 phút. Có 3 bài nhỏ, làm theo thứ tự.

> Đây là mô hình đơn giản hoá để học. Biểu giá, bán kính tìm xe, ngưỡng pin trong lab là số **minh hoạ**, không phải thông số thật của Green SM.

## Bài 1 – Máy trạng thái chuyến đi (`start/trip.py`)

Từ User Flow, một chuyến đi đi qua các trạng thái:

```text
REQUESTED ──> MATCHED ──> IN_PROGRESS ──> COMPLETED
    │            │
    └────────────┴──> CANCELLED
```

Việc cần làm:

1. Điền bảng `ALLOWED_TRANSITIONS`: từ mỗi trạng thái được phép đi tới trạng thái nào.
2. Viết `_move_to`: nếu chuyển không hợp lệ thì ném `InvalidTransitionError`, hợp lệ thì cập nhật `status` và ghi vào `history`.

Câu hỏi suy nghĩ: vì sao *không* cho huỷ khi đang `IN_PROGRESS`? Nếu sản phẩm thật cho phép thì cần thêm trạng thái gì?

## Bài 2 – Ghép tài xế gần nhất (`start/matching.py`)

Viết `find_nearest_driver(drivers, lat, lng, max_km, min_battery)`:

- chỉ xét tài xế `available`,
- bỏ qua xe có pin dưới `min_battery` (xe điện pin yếu có thể không chạy hết cuốc – đặc thù của đội xe thuần điện),
- chỉ lấy tài xế trong bán kính `max_km`,
- trả về người gần nhất, hoặc `None` nếu không có ai.

Hàm `distance_km` (công thức Haversine) đã viết sẵn.

## Bài 3 – Giá cố định và giá theo cung cầu (`start/pricing.py`)

Biểu giá minh hoạ: 20.000đ cho 2 km đầu, 13.000đ mỗi km sau đó, làm tròn **lên** tới 1.000đ.

1. `fixed_fare(distance_km)` – giá cố định, không đổi theo giờ.
2. `surge_fare(distance_km, demand, supply)` – nhân hệ số `demand / supply`, tối thiểu 1.0, tối đa 2.5; `supply = 0` thì lấy 2.5.

Câu hỏi suy nghĩ (nối với Business Problem): cùng cuốc 5 km lúc mưa giờ cao điểm (`demand=30, supply=10`), hai cách tính chênh nhau bao nhiêu? Bên nào có lợi cho khách, bên nào giúp kéo thêm tài xế ra đường? Giá cố định đòi hỏi doanh nghiệp phải có gì để vẫn đủ xe lúc cao điểm?

## Chạy test

```powershell
pytest lab02_ride_simulation
pytest lab02_ride_simulation --target=solution
```

## Mở rộng (không bắt buộc)

- Thêm trạng thái `DRIVER_ARRIVED` giữa `MATCHED` và `IN_PROGRESS`, viết thêm test.
- Thêm phí huỷ: huỷ sau khi đã `MATCHED` quá 5 phút thì tính 10.000đ.
- Ưu tiên tài xế pin cao hơn khi hai người cách gần bằng nhau (chênh dưới 0,2 km).
