# Phát triển năng lực Software Developer – Tài liệu tổng hợp

Tài liệu gồm 5 mục, mỗi mục là một năng lực cần rèn luyện:

1. [Top-down Approach – Tư duy bằng Mindmap (XMind)](#1-top-down-approach--tư-duy-bằng-mindmap-xmind)
2. [Nghiên cứu một sản phẩm – Product Research](#2-nghiên-cứu-một-sản-phẩm--product-research) (sản phẩm được chọn: Green SM)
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

- **Mindmap:** sơ đồ tư duy tổng hợp các khía cạnh; mỗi khía cạnh là một nhánh chính, kèm ý chi tiết (mục 2.3).
- **Tài liệu phân tích sản phẩm:** trả lời chi tiết từng câu hỏi trong bảng trên (mục 2.4).

### 2.2 Sản phẩm được chọn: Green SM

Green SM (tên cũ Xanh SM, đổi tên ngày 13/04/2026) là nền tảng gọi xe và giao hàng thuần điện của GSM, thuộc hệ sinh thái Vingroup. Sau 3 năm, sản phẩm dẫn đầu thị trường gọi xe ô tô Việt Nam với 54,51% thị phần quý I/2026, nhờ đội xe điện đồng nhất, giá cố định và hệ sinh thái Vingroup đứng sau. Số liệu cập nhật đến 18/12/2026.

### 2.3 Mindmap Green SM

Mindmap được dựng theo phương pháp ở mục 1, có 144 node.

| Thành phần XMind | Cách dùng trong mindmap này |
| --- | --- |
| Chủ đề trung tâm | "Green SM – gọi xe điện"; Note ghi mục tiêu nghiên cứu |
| Cấu trúc | Logic Chart (trái → phải): đọc theo thứ tự 1 → 9 và các bước B1 → B5 |
| Nhánh cấp 1 | 9 khía cạnh theo đề bài |
| Boundary | 4 trụ cột gom 9 nhánh (mục 2.3.5), đáp ứng quy tắc 3–5 trụ cột |
| Note, Label, Relationship | Mục 2.3.2 – 2.3.4 |

**Cách dùng:** mở file `Mindmap-Green-SM.xmind` (đã có sẵn Note, Label, Relationship, Boundary), hoặc copy dàn ý dưới đây, chọn chủ đề trung tâm trong XMind rồi nhấn `Ctrl + V`, sau đó thêm Note, Label, Relationship, Boundary theo các bảng.

#### 2.3.1 Dàn ý mindmap (copy và dán vào XMind)

```text
Green SM – gọi xe điện
	1. Product Overview
		Định nghĩa
			Gọi xe thuần điện
			Ứng dụng đa dịch vụ
		Doanh nghiệp
			GSM – Vingroup
			Vốn 54.000 tỷ đồng
		Cột mốc
			Ra mắt 04/2023
			Ra nước ngoài 11/2023
			Đổi tên 13/04/2026
		Quy mô
			~288.000 xe điện
			6 quốc gia
			~1 triệu chuyến/ngày
			Thị phần 54,51%
	2. Business Problem
		Phía hành khách
			Giá biến động
			Chất lượng không đều
			Taxi dù, chặt chém
			Ô nhiễm xe xăng
		Phía tài xế
			Chiết khấu cao
			Thiếu vốn mua xe
		Phía hệ sinh thái
			Đầu ra xe điện
			Lưu lượng trạm sạc
	3. Target Users
		Bên đặt dịch vụ
			Hành khách đô thị
			Khách sân bay, du lịch
			Khách cao cấp
			Doanh nghiệp
		Bên cung cấp dịch vụ
			Tài xế cá nhân
			Đối tác vận tải
		Bên bán hàng
			Nhà hàng F&B
	4. Features
		Dịch vụ
			Green SM Car
			Green SM Bike
			Limo, hạng sang
			Xanh SM Ngon
			Xanh Express
			Thuê xe
		App hành khách
			Đặt xe, báo giá
			Theo dõi chuyến
			Thanh toán đa kênh
			An toàn, SOS
			Đánh giá, khiếu nại
		App tài xế
			Nhận cuốc
			Quản lý thu nhập
			Gợi ý sạc
	5. User Flow
		Hành khách đặt xe
			B1 Nhập điểm đón, đến
			B2 Xem giá, chọn xe
			B3 Đặt, chờ ghép
			B4 Theo dõi, lên xe
			B5 Thanh toán, đánh giá
		Tài xế chạy cuốc
			B1 Bật online
			B2 Nhận cuốc
			B3 Đón, chạy chuyến
			B4 Kết thúc, nhận tiền
			B5 Sạc V-Green
		Đăng ký tài xế
			B1 Nộp hồ sơ
			B2 Chọn hình thức
			B3 Đào tạo
			B4 Kích hoạt tài khoản
	6. Business Model
		Mô hình vận hành
			Đội xe GSM
			Platform cá nhân
			Đối tác vận tải
			Thuê xe chạy
		Nguồn thu
			Cước chuyến đi
			Chiết khấu đối tác
			Phí giao hàng
			Cho thuê xe
			Quảng cáo
		Chi phí
			Đội xe, khấu hao
			Lương, thưởng tài xế
			Sạc điện
			Khuyến mãi, marketing
			Mở rộng quốc tế
		Kết quả tài chính
			Doanh thu >16.000 tỷ
			EBITDA dương
			IPO 2027–2028
	7. Technology
		Ứng dụng
			App hành khách
			App tài xế
			Web điều phối
		AI và dữ liệu
			AI điều phối
			Dự báo nhu cầu
			Trợ lý hội thoại
		Định vị
			GPS, bản đồ
			ETA thời gian thực
		Hạ tầng xe điện
			Xe VinFast kết nối
			Trạm sạc V-Green
		Backend
			Microservices, cloud
			Xử lý sự kiện realtime
	8. Competitors
		Trực tiếp
			Grab
			Be
		Gián tiếp
			Mai Linh
			Vinasun
		Thị trường quốc tế
			Grab, Gojek
			Bluebird
		Lợi thế Green SM
			Xe đồng nhất
			Giá cố định
			Tích hợp dọc
	9. Improvement
		Giữ chân khách
			Gói hội viên
			Điểm thưởng Vingroup
		Trải nghiệm
			Đặt xe bằng giọng nói
			An toàn, tiếp cận
			Đi tỉnh kèm sạc
		Vận hành tài xế
			Điều phối sạc
		Mở rộng doanh thu
			Ngon và ví điện tử
		Bền vững
			Báo cáo CO₂
```

#### 2.3.2 Note (F4)

| Vị trí | Node | Nội dung Note |
| --- | --- | --- |
| (trung tâm) | **Green SM – gọi xe điện** | Mục tiêu: nghiên cứu Green SM theo 9 khía cạnh để hiểu vì sao sản phẩm dẫn đầu thị trường gọi xe và đề xuất cải tiến. |
| (trung tâm) | **1. Product Overview** | Câu hỏi: Sản phẩm là gì? |
| 1. Product Overview › Định nghĩa | **Gọi xe thuần điện** | Nền tảng gọi xe và giao hàng chỉ dùng xe điện VinFast. |
| 1. Product Overview › Định nghĩa | **Ứng dụng đa dịch vụ** | Một app gom gọi ô tô, xe máy, giao đồ ăn, giao hàng. |
| 1. Product Overview › Doanh nghiệp | **GSM – Vingroup** | Công ty CP Di chuyển Xanh và Thông minh (Green and Smart Mobility), thành lập 03/2023, nhà sáng lập Phạm Nhật Vượng. |
| 1. Product Overview › Cột mốc | **Ra mắt 04/2023** | Xanh SM Taxi ra mắt tại Hà Nội. |
| 1. Product Overview › Cột mốc | **Ra nước ngoài 11/2023** | Lào 11/2023, Indonesia cuối 2024, Philippines 2025, Ấn Độ và Kazakhstan 06/2026. |
| 1. Product Overview › Cột mốc | **Đổi tên 13/04/2026** | Xanh SM → Green SM để thống nhất thương hiệu quốc tế; kèm app mới và tổng đài 1555. |
| 1. Product Overview › Quy mô | **~288.000 xe điện** | Gồm cả xe của hơn 140 đối tác vận tải. |
| 1. Product Overview › Quy mô | **Thị phần 54,51%** | Thị phần gọi xe ô tô Việt Nam theo GMV, Mordor Intelligence. |
| (trung tâm) | **2. Business Problem** | Câu hỏi: Sản phẩm giải quyết vấn đề gì? |
| 2. Business Problem › Phía hành khách | **Giá biến động** | Ứng dụng gọi xe tăng giá mạnh (surge) giờ cao điểm, trời mưa, dịp lễ. |
| 2. Business Problem › Phía hành khách | **Chất lượng không đều** | Xe của tài xế cá nhân khác nhau về đời xe, độ sạch; tài xế huỷ hoặc từ chối cuốc ngắn. |
| 2. Business Problem › Phía hành khách | **Taxi dù, chặt chém** | Phổ biến ở sân bay, bến xe. |
| 2. Business Problem › Phía tài xế | **Chiết khấu cao** | Thường 20–30%; tài xế tự chịu xăng, bảo dưỡng. |
| 2. Business Problem › Phía hệ sinh thái | **Đầu ra xe điện** | VinFast cần lượng người dùng lớn để chứng minh xe điện và tạo niềm tin. |
| 2. Business Problem › Phía hệ sinh thái | **Lưu lượng trạm sạc** | Trạm sạc V-Green cần lượng sạc ổn định để có lãi. |
| (trung tâm) | **3. Target Users** | Câu hỏi: Đối tượng sử dụng là ai? Chia theo vai trò trên nền tảng. |
| 3. Target Users › Bên đặt dịch vụ | **Hành khách đô thị** | Nhân viên văn phòng, sinh viên, gia đình trẻ 18–45 tuổi ở thành phố lớn. |
| 3. Target Users › Bên đặt dịch vụ | **Khách cao cấp** | Doanh nhân, khách sự kiện: dùng xe hạng sang, Limo. |
| 3. Target Users › Bên đặt dịch vụ | **Doanh nghiệp** | Tài khoản doanh nghiệp, thuê xe theo hợp đồng. |
| 3. Target Users › Bên cung cấp dịch vụ | **Đối tác vận tải** | Hãng taxi, hợp tác xã, chủ đội xe. |
| 3. Target Users › Bên bán hàng | **Nhà hàng F&B** | Đối tác Xanh SM Ngon, hơn 2.000 nhà hàng lúc ra mắt. |
| (trung tâm) | **4. Features** | Câu hỏi: Sản phẩm có những chức năng nào? |
| 4. Features › Dịch vụ | **Green SM Car** | Ô tô điện 4–7 chỗ: VF 3, VF 5, VF e34, VF 6, VF 7, dòng Green. |
| 4. Features › Dịch vụ | **Green SM Bike** | Xe ôm công nghệ bằng xe máy điện VinFast. |
| 4. Features › Dịch vụ | **Limo, hạng sang** | VF 8, VF 9; Green SM Limo tại Ấn Độ. |
| 4. Features › Dịch vụ | **Xanh SM Ngon** | Giao đồ ăn không ghép đơn, mục tiêu dưới 30 phút cho quãng dưới 10 km (ra mắt 06/2025). |
| 4. Features › Dịch vụ | **Xanh Express** | Giao hàng, gói Siêu tốc từ 14.000 đ cho 2 km đầu (12/2023). |
| 4. Features › App hành khách | **Đặt xe, báo giá** | Báo giá trước khi đặt, so sánh hạng xe, đặt ngay hoặc hẹn giờ. |
| 4. Features › App hành khách | **Thanh toán đa kênh** | Tiền mặt, thẻ, ví điện tử, QR; hoá đơn điện tử. |
| 4. Features › App hành khách | **An toàn, SOS** | Chia sẻ hành trình, nút hỗ trợ khẩn cấp. |
| 4. Features › App tài xế | **Gợi ý sạc** | Gợi ý trạm và ưu đãi sạc tại V-Green. |
| (trung tâm) | **5. User Flow** | Câu hỏi: Người dùng thao tác như thế nào? Mỗi nhánh con là một luồng, đánh số theo thứ tự bước. |
| 5. User Flow › Hành khách đặt xe | **B3 Đặt, chờ ghép** | Nếu tài xế từ chối, hệ thống tự tìm tài xế khác. |
| 5. User Flow › Đăng ký tài xế | **B1 Nộp hồ sơ** | CCCD, bằng lái, lý lịch. |
| 5. User Flow › Đăng ký tài xế | **B2 Chọn hình thức** | Tài xế GSM, tự mua xe VinFast (trả góp) hoặc thuê xe điện. |
| 5. User Flow › Đăng ký tài xế | **B3 Đào tạo** | Quy tắc ứng xử, vận hành xe điện, sử dụng app. |
| (trung tâm) | **6. Business Model** | Câu hỏi: Sản phẩm tạo ra doanh thu như thế nào? |
| 6. Business Model › Mô hình vận hành | **Đội xe GSM** | Mô hình gốc 2023: GSM mua/thuê xe, tài xế làm việc cho GSM. |
| 6. Business Model › Mô hình vận hành | **Platform cá nhân** | Tài xế tự mua xe VinFast (trả góp tới 90%); chia sẻ doanh thu tới 90% trong 3 năm đầu với xe Green mua năm 2025. |
| 6. Business Model › Mô hình vận hành | **Thuê xe chạy** | Tài xế hưởng 100% doanh thu cước 2 năm đầu, trả tiền thuê xe riêng. |
| 6. Business Model › Chi phí | **Mở rộng quốc tế** | Kế hoạch đầu tư 1 tỷ USD trong 3 năm. |
| 6. Business Model › Kết quả tài chính | **Doanh thu >16.000 tỷ** | Theo GSM; Saigon Ratings ước 17.400 tỷ, tăng 125% so với 2024. |
| 6. Business Model › Kết quả tài chính | **IPO 2027–2028** | Reuters: 2027 tại Hong Kong; SSI: 2028. |
| (trung tâm) | **7. Technology** | Câu hỏi: Sản phẩm sử dụng những công nghệ gì? |
| 7. Technology › AI và dữ liệu | **AI điều phối** | AI tự học từ dữ liệu vận hành; điều phối viên vẫn quyết các ca nhạy cảm. |
| 7. Technology › Hạ tầng xe điện | **Trạm sạc V-Green** | Miễn phí sạc tới 06/2027 cho đối tác mua xe Green 2025. |
| 7. Technology › Backend | **Microservices, cloud** | GSM không công bố kiến trúc; đây là công nghệ phổ biến ở Grab, Uber, Gojek. |
| (trung tâm) | **8. Competitors** | Câu hỏi: Đối thủ cạnh tranh là ai? |
| 8. Competitors | **Trực tiếp** | Thị phần gọi xe ô tô Q1/2026 (Mordor Intelligence). Gojek rút khỏi Việt Nam 09/2024. |
| 8. Competitors › Trực tiếp | **Grab** | Siêu ứng dụng: xe, đồ ăn, đi chợ, tài chính, ví. |
| 8. Competitors › Gián tiếp | **Mai Linh** | Doanh thu 2025 khoảng 2.514 tỷ (kế hoạch). |
| 8. Competitors › Gián tiếp | **Vinasun** | Doanh thu 2025 khoảng 883 tỷ. |
| 8. Competitors › Lợi thế Green SM | **Tích hợp dọc** | Xe, trạm sạc, nền tảng, vốn trong cùng hệ sinh thái Vingroup. |
| (trung tâm) | **9. Improvement** | Câu hỏi: Sản phẩm có thể cải tiến điều gì? |
| 9. Improvement › Giữ chân khách | **Gói hội viên** | Phí tháng cố định: giảm giá mỗi chuyến, miễn phí giao đồ ăn, ưu tiên giờ cao điểm. |
| 9. Improvement › Giữ chân khách | **Điểm thưởng Vingroup** | Tích điểm chung Vinpearl, Vinmec, VinFast, VinSchool. |
| 9. Improvement › Trải nghiệm | **Đặt xe bằng giọng nói** | Trợ lý AI tiếng Việt, tiếng Anh qua chat, giọng nói, Zalo. |
| 9. Improvement › Trải nghiệm | **An toàn, tiếp cận** | Tài xế nữ, ghế trẻ em, xe hỗ trợ xe lăn. |
| 9. Improvement › Trải nghiệm | **Đi tỉnh kèm sạc** | App tính lộ trình kèm điểm sạc và thời gian dừng. |
| 9. Improvement › Vận hành tài xế | **Điều phối sạc** | AI gợi ý sạc vào giờ thấp điểm, đặt chỗ sạc trước. |
| 9. Improvement › Mở rộng doanh thu | **Ngon và ví điện tử** | Phủ thêm tỉnh thành, đi chợ, giao tạp hoá; ví riêng giữ tiền và dữ liệu khách. |
| 9. Improvement › Bền vững | **Báo cáo CO₂** | Hiển thị CO₂ giảm mỗi chuyến; báo cáo ESG cho khách doanh nghiệp. |

#### 2.3.3 Label

| Vị trí | Node | Label |
| --- | --- | --- |
| 1. Product Overview › Doanh nghiệp | **Vốn 54.000 tỷ đồng** | `06/2026` |
| 1. Product Overview › Quy mô | **~288.000 xe điện** | `SSI 10/2026` |
| 1. Product Overview › Quy mô | **Thị phần 54,51%** | `Q1/2026` |
| 3. Target Users › Bên cung cấp dịch vụ | **Đối tác vận tải** | `140+` |
| 6. Business Model › Nguồn thu | **Cước chuyến đi** | `Nguồn chính` |
| 6. Business Model › Kết quả tài chính | **Doanh thu >16.000 tỷ** | `2025` |
| 6. Business Model › Kết quả tài chính | **EBITDA dương** | `2025` |
| 6. Business Model › Kết quả tài chính | **IPO 2027–2028** | `Kế hoạch` |
| 7. Technology › Ứng dụng | **App hành khách** | `iOS`, `Android` |
| 7. Technology › Ứng dụng | **App tài xế** | `iOS`, `Android` |
| 7. Technology › AI và dữ liệu | **AI điều phối** | `AI` |
| 7. Technology › AI và dữ liệu | **Trợ lý hội thoại** | `Đang phát triển` |
| 7. Technology › Hạ tầng xe điện | **Xe VinFast kết nối** | `VinFast` |
| 7. Technology › Hạ tầng xe điện | **Trạm sạc V-Green** | `V-Green` |
| 7. Technology › Backend | **Microservices, cloud** | `Suy luận` |
| 7. Technology › Backend | **Xử lý sự kiện realtime** | `Suy luận` |
| 8. Competitors › Trực tiếp | **Grab** | `40,92%` |
| 8. Competitors › Trực tiếp | **Be** | `4,57%` |
| 9. Improvement › Giữ chân khách | **Gói hội viên** | `Ưu tiên` |
| 9. Improvement › Vận hành tài xế | **Điều phối sạc** | `Ưu tiên` |
| 9. Improvement › Mở rộng doanh thu | **Ngon và ví điện tử** | `Ưu tiên` |

#### 2.3.4 Relationship

| # | Từ node | Đến node | Nhãn liên kết |
| --- | --- | --- | --- |
| 1 | Giá biến động | Đặt xe, báo giá | giải bằng giá cố định |
| 2 | Chiết khấu cao | Platform cá nhân | chia sẻ doanh thu 80–90% |
| 3 | Đầu ra xe điện | Đội xe GSM | tạo cầu cho VinFast |
| 4 | Tài xế cá nhân | Platform cá nhân | tham gia qua Platform |
| 5 | B3 Đặt, chờ ghép | AI điều phối | do AI ghép chuyến |
| 6 | B5 Sạc V-Green | Trạm sạc V-Green | dùng hạ tầng sạc |
| 7 | Trạm sạc V-Green | Điều phối sạc | điểm nghẽn cần cải tiến |
| 8 | Grab | Gói hội viên | đối phó siêu ứng dụng |

Mỗi vấn đề ở nhánh 2 được giải bằng một tính năng (nhánh 4) hoặc một mô hình kinh doanh (nhánh 6). Trạm sạc V-Green vừa là công nghệ cốt lõi (nhánh 7) vừa là điểm nghẽn cần cải tiến (nhánh 9).

#### 2.3.5 Boundary

| Boundary | Các nhánh bên trong |
| --- | --- |
| A. Hiểu sản phẩm (Why) | 1. Product Overview, 2. Business Problem, 3. Target Users |
| B. Sản phẩm vận hành (How) | 4. Features, 5. User Flow, 6. Business Model |
| C. Thị trường và doanh thu | 7. Technology, 8. Competitors |
| D. Hướng phát triển | 9. Improvement |

#### 2.3.6 Kiểm tra MECE

| Nhánh | Tiêu chí chia nhánh con | Không trùng lặp (ME) | Đầy đủ (CE) |
| --- | --- | --- | --- |
| 1. Product Overview | Là gì · Của ai · Khi nào · Lớn cỡ nào | Mỗi nhóm trả lời một câu hỏi khác nhau | Đủ định nghĩa, chủ sở hữu, lịch sử, quy mô |
| 2. Business Problem | Theo bên chịu vấn đề | Hành khách, tài xế, hệ sinh thái là ba bên tách biệt | Đủ mọi bên liên quan tới một chuyến xe |
| 3. Target Users | Theo vai trò trên nền tảng | Một người dùng chỉ đóng một vai trò trong một giao dịch | Đặt, cung cấp, bán: đủ các phía của nền tảng |
| 4. Features | Dịch vụ · App hành khách · App tài xế | Dịch vụ là "bán gì", app là "dùng bằng gì" | Đủ cả hai phía người dùng |
| 5. User Flow | Theo luồng, đánh số bước | Mỗi luồng một chủ thể | Đặt xe, chạy cuốc, đăng ký: đủ vòng đời |
| 6. Business Model | Vận hành · Thu · Chi · Kết quả | Thu và chi tách riêng | Đủ các khối chính của Business Model Canvas |
| 7. Technology | Theo tầng: app · AI · định vị · hạ tầng · backend | Mỗi tầng một vai trò | Từ giao diện tới hạ tầng vật lý |
| 8. Competitors | Trực tiếp · Gián tiếp · Quốc tế · Lợi thế | Theo mức độ cạnh tranh | Đủ thị trường trong và ngoài nước |
| 9. Improvement | Theo mục tiêu cải tiến | Mỗi đề xuất thuộc một mục tiêu | Khách hàng, tài xế, doanh thu, bền vững |

#### 2.3.7 Kiểm tra logic hai chiều

| Nhánh | Why → How | What → So what |
| --- | --- | --- |
| 1. Product Overview | Định nghĩa, doanh nghiệp, mốc, quy mô mô tả sản phẩm là gì | Green SM là nền tảng gọi xe điện lớn nhất Việt Nam, thuộc Vingroup |
| 2. Business Problem | Liệt kê nỗi đau của từng bên | Thị trường cần dịch vụ giá ổn định, chất lượng đồng đều, xanh |
| 3. Target Users | Chỉ ra ai đặt, ai cung cấp, ai bán | Nền tảng đa phía; cốt lõi là hành khách đô thị dùng ô tô |
| 4. Features | Liệt kê dịch vụ và chức năng hai app | Đủ để một chuyến đi diễn ra trọn vẹn, an toàn |
| 5. User Flow | Mô tả từng bước của từng chủ thể | Đặt xe trong vài chạm, giá biết trước |
| 6. Business Model | Chỉ ra cách vận hành, thu, chi, kết quả | Doanh thu lớn, EBITDA dương; chuyển dần sang mô hình nền tảng |
| 7. Technology | Chỉ ra từng tầng công nghệ | Lợi thế ở tích hợp dọc xe – sạc – app, khó sao chép |
| 8. Competitors | Chỉ ra đối thủ theo mức độ và lợi thế | Dẫn đầu thị phần nhưng Grab mạnh hơn về hệ sinh thái dịch vụ |
| 9. Improvement | Đưa đề xuất theo từng mục tiêu | Ưu tiên giữ chân khách và tối ưu sạc cho tài xế |

### 2.4 Tài liệu phân tích sản phẩm Green SM

#### 2.4.1 Product Overview – Sản phẩm là gì?

Green SM (tên cũ Xanh SM) là nền tảng gọi xe và giao hàng chỉ dùng xe điện, do Công ty CP Di chuyển Xanh và Thông minh GSM (Green and Smart Mobility) vận hành. GSM do ông Phạm Nhật Vượng sáng lập tháng 3/2023, thuộc hệ sinh thái Vingroup – VinFast. Sau 3 năm, Green SM đã vượt Grab để dẫn đầu thị trường gọi xe ô tô tại Việt Nam.

| Mốc | Sự kiện |
| --- | --- |
| 06/2026 | Ra mắt tại Almaty (Kazakhstan) và Green SM Limo tại New Delhi (Ấn Độ) |
| 13/04/2026 | Đổi tên thương hiệu Xanh SM thành Green SM, ra ứng dụng mới và tổng đài 1555 ([VnExpress](https://vnexpress.net/xanh-sm-doi-ten-5062145.html)) |
| 06/2025 | Ra mắt dịch vụ giao đồ ăn Xanh SM Ngon tại Hà Nội ([The Leader](https://theleader.vn/ra-mat-dich-vu-giao-do-an-xanh-sm-ngon-d40711.html)) |
| 03/2025 | Mở bán dòng xe VinFast Green dành riêng cho tài xế, nhận 45.813 đơn cọc trong 72 giờ ([Mekong ASEAN](https://mekongasean.vn/gsm-nhan-gan-46000-don-dat-coc-xe-vinfast-green-sau-72-gio-mo-ban-39480.html)) |
| Cuối 2024 | Vào Indonesia (Jakarta) |
| 12/2023 | Ra mắt giao hàng Xanh Express ([Báo Đầu tư](https://baodautu.vn/xanh-sm-ra-mat-dich-vu-giao-hang-xanh-express-d204315.html)) |
| 11/2023 | Thị trường nước ngoài đầu tiên: Viêng Chăn (Lào) |
| 04/2023 | Ra mắt Xanh SM Taxi tại Hà Nội |
| 03/2023 | Thành lập GSM, vốn điều lệ 3.000 tỷ đồng |

**Quy mô (2026):**

- Đội xe: khoảng 288.000 xe điện (ô tô và xe máy) theo báo cáo SSI tháng 10/2026, gồm cả xe của hơn 140 đối tác vận tải ([Người Quan Sát](https://nguoiquansat.vn/sau-3-nam-gsm-da-so-huu-gan-300-000-xe-dien-nam-55-thi-phan-320964.html)).
- Hơn 620 triệu chuyến đi tính đến tháng 4/2026; khoảng 1 triệu chuyến mỗi ngày.
- Thị phần gọi xe ô tô Việt Nam quý I/2026: 54,51% (Mordor Intelligence, [LSVN](https://lsvn.vn/green-sm-chiem-gan-55-thi-phan-taxi-cong-nghe-viet-nam-trong-quy-i-2026-a172151.html)).
- Doanh thu thuần 2025: hơn 16.000 tỷ đồng theo GSM (Saigon Ratings ước 17.400 tỷ), tăng 125% so với 2024.
- Vốn điều lệ 54.000 tỷ đồng (06/2026); dự kiến IPO năm 2027–2028.

#### 2.4.2 Business Problem – Sản phẩm giải quyết vấn đề gì?

Green SM giải quyết hai bài toán cùng lúc: thị trường gọi xe thiếu tin cậy và nhu cầu tạo đầu ra cho xe điện VinFast. Bài toán thứ hai là lý do chiến lược khiến Vingroup đầu tư vào GSM.

**Phía hành khách**

- Giá không ổn định: các ứng dụng gọi xe tăng giá mạnh (surge) vào giờ cao điểm, trời mưa, dịp lễ.
- Chất lượng không đồng đều: xe của tài xế cá nhân khác nhau về đời xe, độ sạch, mùi xăng; tài xế có thể huỷ chuyến hoặc từ chối cuốc ngắn.
- An toàn và tin cậy thấp ở taxi truyền thống: tình trạng "taxi dù", chặt chém giá ở sân bay, bến xe.
- Ô nhiễm và tiếng ồn từ xe xăng ở đô thị lớn như Hà Nội, TP.HCM.

**Phía tài xế**

- Thu nhập bấp bênh, chiết khấu nền tảng cao (thường 20–30%), tự chịu chi phí xăng và bảo dưỡng.
- Rào cản vốn để sở hữu xe chạy dịch vụ.

**Phía thị trường và hệ sinh thái**

- Xe điện mới tại Việt Nam cần người dùng đầu tiên với số lượng lớn để chứng minh độ bền, chi phí vận hành thấp và tạo niềm tin.
- Hạ tầng sạc cần lưu lượng sử dụng ổn định để có lãi; đội xe dịch vụ tạo ra lưu lượng đó cho V-Green.
- Chính phủ đặt mục tiêu chuyển đổi xanh trong giao thông (cam kết Net Zero 2050), mở ra cơ hội cho dịch vụ thuần điện.

**Cách Green SM trả lời:** đội xe điện đồng nhất, giá cố định không tăng theo giờ cao điểm như đối thủ (giá có thể thay đổi theo khu vực và thời điểm), tài xế được đào tạo và mặc đồng phục, tỷ lệ chia sẻ doanh thu cao cho tài xế đối tác.

#### 2.4.3 Target Users – Đối tượng sử dụng là ai?

Green SM là nền tảng đa phía: hành khách tạo cầu, tài xế và đối tác vận tải tạo cung, nhà hàng và doanh nghiệp mở rộng doanh thu ngoài chuyến đi.

| Nhóm | Chân dung | Nhu cầu chính | Green SM đáp ứng bằng |
| --- | --- | --- | --- |
| Hành khách đô thị | Nhân viên văn phòng, sinh viên, gia đình trẻ 18–45 tuổi ở thành phố lớn | Đi lại nhanh, giá rõ ràng, xe sạch | Green SM Car, Bike; giá cố định, xe điện êm, không mùi xăng |
| Khách du lịch, đi sân bay | Khách trong nước và quốc tế | An toàn, không bị "chặt chém" | Điểm đón tại sân bay, giá báo trước, đặt trước chuyến |
| Khách cao cấp | Doanh nhân, khách sự kiện | Xe rộng, trải nghiệm sang | Dòng xe hạng sang (VF 8, VF 9), Green SM Limo |
| Người dùng giao đồ ăn, giao hàng | Người đặt đồ ăn, người bán online | Giao nhanh, đúng giờ | Xanh SM Ngon (không ghép đơn), Xanh Express |
| Tài xế | Lao động phổ thông, tài xế công nghệ chuyển từ nền tảng khác | Thu nhập ổn định, ít chi phí | Mô hình tài xế GSM hoặc đối tác Platform, chia sẻ doanh thu tới 80–90% |
| Đối tác vận tải | Hãng taxi, hợp tác xã, chủ đội xe (hơn 140 đối tác) | Khai thác xe hiệu quả | Gắn đội xe VinFast lên nền tảng Green SM |
| Nhà hàng, cửa hàng | Quán ăn, chuỗi F&B | Thêm kênh bán | Đối tác Xanh SM Ngon (hơn 2.000 nhà hàng lúc ra mắt) |
| Doanh nghiệp | Công ty cần xe cho nhân viên, khách | Quản lý chi phí đi lại tập trung | Tài khoản doanh nghiệp, thuê xe theo hợp đồng |

Phân khúc cốt lõi là hành khách đô thị dùng ô tô 4 bánh: đây là nơi Green SM chiếm hơn 54% thị phần và tạo phần lớn doanh thu.

#### 2.4.4 Features – Sản phẩm có những chức năng nào?

Ứng dụng Green SM gom gọi xe, giao đồ ăn và giao hàng vào một app; mọi dịch vụ đều chạy bằng xe điện.

**Nhóm dịch vụ**

| Dịch vụ | Mô tả | Phương tiện |
| --- | --- | --- |
| Green SM Car (Taxi) | Gọi ô tô điện 4–7 chỗ, nhiều hạng xe | VinFast VF 3, VF 5, VF e34, VF 6, VF 7, dòng Green (Minio, Herio, Nerio, Limo) |
| Hạng sang / Limo | Xe cao cấp cho khách doanh nhân, sự kiện, sân bay | VF 8, VF 9; Green SM Limo (Ấn Độ) |
| Green SM Bike | Xe ôm công nghệ bằng xe máy điện | Xe máy điện VinFast (Evo, Feliz...) |
| Xanh SM Ngon | Giao đồ ăn, giao thẳng không ghép đơn, mục tiêu dưới 30 phút cho quãng dưới 10 km | Xe máy điện |
| Xanh Express | Giao hàng, gói Siêu tốc từ 14.000 đ cho 2 km đầu | Xe máy điện |
| Thuê xe / doanh nghiệp | Thuê xe theo giờ, theo ngày, hợp đồng doanh nghiệp | Ô tô điện |

**Chức năng chính trong ứng dụng (phía hành khách)**

- Đăng ký, đăng nhập bằng số điện thoại (OTP).
- Chọn điểm đón, điểm đến trên bản đồ; lưu địa chỉ hay dùng.
- Báo giá trước khi đặt, so sánh các hạng xe.
- Đặt xe ngay hoặc đặt trước (hẹn giờ).
- Theo dõi tài xế thời gian thực, xem biển số, tên, đánh giá tài xế.
- Nhắn tin, gọi tài xế trong app; tổng đài 1555.
- Thanh toán: tiền mặt, thẻ ngân hàng, ví điện tử, mã QR.
- Khuyến mãi, mã giảm giá, chương trình hội viên.
- Chia sẻ hành trình, nút hỗ trợ khẩn cấp (SOS).
- Đánh giá chuyến đi, góp ý, khiếu nại, tìm đồ thất lạc.
- Hoá đơn điện tử cho chuyến đi.

**Chức năng phía tài xế (Green SM Driver)**

- Bật/tắt nhận cuốc, nhận chuyến được hệ thống điều phối.
- Dẫn đường, theo dõi thu nhập theo ngày/tuần.
- Gợi ý trạm sạc và ưu đãi sạc tại trạm V-Green.
- Bảng thưởng, chính sách thu nhập, đào tạo và quy tắc ứng xử.

#### 2.4.5 User Flow – Người dùng thao tác như thế nào?

Một chuyến xe đi qua ba bên: hành khách đặt, hệ thống AI ghép chuyến và báo giá, tài xế nhận và chạy chuyến. Hành khách biết giá cố định trước khi đặt.

```mermaid
flowchart TD
    A[Hành khách: mở app, đăng nhập OTP] --> B[Nhập điểm đón, điểm đến]
    B --> C[Hệ thống: báo giá cố định, ETA]
    C --> D[Chọn loại xe, cách thanh toán]
    D --> E[Đặt ngay hoặc hẹn giờ]
    E --> F[AI tìm tài xế gần nhất]
    F --> G{Tài xế nhận?}
    G -- Không --> F
    G -- Có --> H[Tài xế đến điểm đón; khách theo dõi xe, gọi/nhắn]
    H --> I[Chuyến đi: chia sẻ hành trình, nút SOS]
    I --> J[Tài xế kết thúc chuyến; hệ thống tính cước, chia doanh thu]
    J --> K[Khách thanh toán: thẻ, ví, QR]
    K --> L[Khách đánh giá tài xế, góp ý]
    J --> M[Tài xế sạc V-Green khi cần, nhận cuốc mới]
```

Nếu tài xế từ chối, hệ thống tự tìm tài xế khác; sau chuyến, tài xế sạc tại trạm V-Green khi cần rồi nhận cuốc mới.

**Luồng đăng ký tài xế đối tác (Green SM Platform)**

1. Đăng ký trên app tài xế hoặc tại trung tâm tuyển dụng, nộp CCCD, bằng lái, lý lịch.
2. Chọn hình thức: tài xế của GSM, tự mua xe VinFast (trả góp) hoặc thuê xe điện.
3. Học đào tạo về quy tắc ứng xử, vận hành xe điện, sử dụng app.
4. Nhận đồng phục, kích hoạt tài khoản và bắt đầu nhận chuyến.
5. Nhận thu nhập theo tỷ lệ chia sẻ doanh thu, theo dõi trên app.

#### 2.4.6 Business Model – Sản phẩm tạo ra doanh thu như thế nào?

Green SM kiếm tiền chủ yếu từ cước vận chuyển, và đã chuyển dần từ mô hình tự sở hữu xe, tự thuê tài xế sang mô hình nền tảng thu phí chiết khấu. Năm 2025, GSM đạt hơn 16.000 tỷ đồng doanh thu thuần, GMV trên 1 tỷ USD và EBITDA dương ([Người Quan Sát](https://nguoiquansat.vn/sau-3-nam-gsm-da-so-huu-gan-300-000-xe-dien-nam-55-thi-phan-320964.html), [Báo Pháp Luật](https://doanhnhan.baophapluat.vn/doanh-thu-gsm-vuot-16-000-ty-dong-ap-dao-tong-thu-cua-grab-mai-linh-va-vinasun.html)).

**Ba mô hình vận hành song song**

| Mô hình | Ai sở hữu xe | Green SM thu gì |
| --- | --- | --- |
| Đội xe GSM (mô hình gốc, 2023) | GSM mua hoặc thuê xe VinFast; tài xế làm việc cho GSM | Toàn bộ cước, trả lương và thưởng cho tài xế |
| Green SM Platform – đối tác cá nhân | Tài xế tự mua xe VinFast (trả góp tới 90% giá trị xe) | Chiết khấu trên mỗi chuyến; ưu đãi chia sẻ doanh thu tới 90% trong 3 năm đầu cho người mua dòng xe Green năm 2025 |
| Đối tác vận tải (hơn 140 đơn vị) | Hãng taxi, hợp tác xã, chủ đội xe | Chiết khấu trên doanh thu chuyến |

Ngoài ra có mô hình thuê xe điện để chạy độc quyền: tài xế hưởng 100% doanh thu cước trong 2 năm đầu, trả tiền thuê xe riêng ([Green SM](https://www.greensm.com/vn-vi/news/thue-xe-dien-chay-green-sm-huong-toi-100-doanh-so-van-chuyen-trong-hai-nam-dau)).

**Nguồn doanh thu**

1. Cước gọi xe ô tô và xe máy (nguồn chính).
2. Chiết khấu từ tài xế đối tác và đối tác vận tải trên Platform.
3. Phí giao đồ ăn và hoa hồng từ nhà hàng (Xanh SM Ngon).
4. Phí giao hàng (Xanh Express).
5. Cho thuê xe điện cho tài xế và doanh nghiệp.
6. Quảng cáo trên xe và trong ứng dụng, hợp tác thương hiệu.

**Cấu trúc chi phí:** khấu hao hoặc thuê đội xe, lương và thưởng tài xế, chi phí sạc điện, khuyến mãi thu hút khách, marketing, vận hành công nghệ, mở rộng thị trường quốc tế (kế hoạch đầu tư 1 tỷ USD trong 3 năm).

**Giá trị chiến lược cho Vingroup:** Green SM là khách hàng lớn của VinFast và V-Green. Lượng xe GSM mua chiếm 72% doanh số VinFast năm 2023, giảm còn 26% vào quý III/2025 khi tài xế đối tác và khách cá nhân mua nhiều hơn ([Doanh nghiệp Hội nhập](https://doanhnghiephoinhap.vn/xanh-sm-vuot-grab-o-mang-o-to-tang-toc-goi-von-huong-toi-ipo-20-ty-usd-128206.html)). Mô hình vì vậy vừa tạo doanh thu vận tải, vừa tạo cầu cho xe điện và trạm sạc trong cùng hệ sinh thái.

**Business Model Canvas tóm tắt**

| Khối | Nội dung |
| --- | --- |
| Phân khúc khách hàng | Hành khách đô thị, khách du lịch, doanh nghiệp, nhà hàng, tài xế |
| Giá trị cung cấp | Xe điện sạch, giá cố định, tài xế chuẩn mực, chia sẻ doanh thu cao cho tài xế |
| Kênh | App Green SM, tổng đài 1555, điểm đón sân bay, đối tác vận tải |
| Quan hệ khách hàng | Hội viên, khuyến mãi, chăm sóc 24/7 |
| Nguồn doanh thu | Cước, chiết khấu, phí giao hàng, cho thuê xe, quảng cáo |
| Nguồn lực chính | Đội xe điện, nền tảng công nghệ, thương hiệu, vốn từ hệ sinh thái Vingroup |
| Hoạt động chính | Điều phối chuyến, tuyển và đào tạo tài xế, quản lý đội xe, mở rộng thị trường |
| Đối tác chính | VinFast, V-Green, ngân hàng cho vay mua xe, đối tác vận tải, nhà hàng |
| Cơ cấu chi phí | Đội xe, nhân sự, sạc điện, khuyến mãi, marketing, công nghệ |

#### 2.4.7 Technology – Sản phẩm sử dụng những công nghệ gì?

Công nghệ của Green SM gồm hai lớp: nền tảng phần mềm gọi xe và hạ tầng xe điện – trạm sạc thuộc hệ sinh thái Vingroup. GSM không công bố chi tiết kiến trúc kỹ thuật; các mục đánh dấu "(suy luận)" là công nghệ phổ biến cho loại sản phẩm này, chưa được xác nhận.

| Lớp | Thành phần | Ghi chú |
| --- | --- | --- |
| Ứng dụng | App hành khách, app tài xế trên iOS và Android; web quản trị cho điều phối viên, đối tác | App mới ra mắt cùng thương hiệu Green SM (04/2026) |
| Định vị và bản đồ | GPS, bản đồ số, tính lộ trình và thời gian đến (ETA) | Theo dõi xe thời gian thực |
| Điều phối bằng AI | Ghép khách – tài xế, dự báo vùng cầu tăng, học từ thói quen đặt xe | Theo lãnh đạo GSM, AI tự học từ dữ liệu vận hành; điều phối viên vẫn quyết định các ca nhạy cảm ([Báo Mới](https://baomoi.com/sep-green-sm-chung-toi-hieu-ro-nguoi-viet-can-gi-c55678152.epi)) |
| Trợ lý AI hội thoại | Mô hình ngôn ngữ kết hợp vị trí và lịch sử sử dụng | Đang phát triển |
| Thanh toán | Tiền mặt, thẻ, ví điện tử, QR; hoá đơn điện tử | Tích hợp cổng thanh toán |
| Backend (suy luận) | Kiến trúc microservices trên cloud, xử lý luồng sự kiện thời gian thực, cơ sở dữ liệu không gian địa lý | Phổ biến ở Grab, Uber, Gojek |
| Xe điện kết nối | Ô tô, xe máy điện VinFast; dữ liệu pin, quãng đường, bảo dưỡng | Đội xe đồng nhất giúp quản lý và bảo dưỡng tập trung |
| Hạ tầng sạc | Mạng trạm sạc V-Green, sạc tại nhà cho tài xế; gợi ý lộ trình sạc trên app | Miễn phí sạc V-Green tới 06/2027 cho đối tác mua xe Green 2025 |

Lợi thế công nghệ lớn nhất của Green SM không nằm ở app mà ở tích hợp dọc: xe, trạm sạc, nền tảng và vốn cùng một hệ sinh thái, đối thủ khó sao chép trong ngắn hạn.

#### 2.4.8 Competitors – Đối thủ cạnh tranh là ai?

Đối thủ trực tiếp lớn nhất là Grab; Be giữ vị trí thứ ba, còn Gojek đã rút khỏi Việt Nam từ tháng 9/2024. Quý I/2026, Green SM chiếm 54,51% thị phần gọi xe ô tô theo GMV, Grab 40,92%, Be 4,57% (Mordor Intelligence, qua [LSVN](https://lsvn.vn/green-sm-chiem-gan-55-thi-phan-taxi-cong-nghe-viet-nam-trong-quy-i-2026-a172151.html)).

| Tiêu chí | Green SM | Grab | Be | Taxi truyền thống (Mai Linh, Vinasun) |
| --- | --- | --- | --- | --- |
| Thị phần gọi xe ô tô Q1/2026 | 54,51% | 40,92% | 4,57% | Không tính trong số liệu này |
| Doanh thu 2025 (tỷ đồng) | Hơn 16.000 | Khoảng 6.630 (Grab Việt Nam) | Không công bố | Mai Linh 2.514 (kế hoạch), Vinasun khoảng 883 |
| Phương tiện | 100% xe điện VinFast | Chủ yếu xe xăng của tài xế, có thêm xe điện | Xe xăng của tài xế, có thêm xe điện | Xe xăng của hãng, đang chuyển sang xe điện một phần |
| Giá | Cố định, ít biến động | Động, tăng giờ cao điểm | Động | Theo đồng hồ cây số |
| Hệ sinh thái | Gọi xe, đồ ăn, giao hàng; gắn với VinFast, V-Green, Vingroup | Siêu ứng dụng: xe, đồ ăn, đi chợ, tài chính, ví | Xe, đồ ăn, vé máy bay, hóa đơn | Tổng đài, app riêng, hợp tác nền tảng |
| Điểm mạnh | Xe đồng nhất, thương hiệu xanh, vốn lớn, tích hợp dọc | Mạng lưới đối tác và dịch vụ rộng, kinh nghiệm khu vực, dữ liệu lớn | Thương hiệu Việt, hợp tác ngân hàng | Khách quen, điểm đỗ sân bay, bệnh viện |
| Điểm yếu | Phụ thuộc một hãng xe, chi phí đầu tư lớn, dịch vụ ngoài gọi xe còn mỏng | Chất lượng xe không đồng đều, giá biến động | Quy mô nhỏ, thị phần giảm | Công nghệ chậm, thị phần giảm |

Nguồn doanh thu: [Báo Pháp Luật](https://doanhnhan.baophapluat.vn/doanh-thu-gsm-vuot-16-000-ty-dong-ap-dao-tong-thu-cua-grab-mai-linh-va-vinasun.html). Ở thị trường nước ngoài (Indonesia, Philippines), đối thủ chính là Grab, Gojek và các hãng taxi địa phương như Bluebird.

#### 2.4.9 Improvement – Sản phẩm có thể cải tiến điều gì?

Green SM đã thắng ở mảng gọi xe ô tô; dư địa cải tiến lớn nhất nằm ở việc giữ chân người dùng bằng hệ sinh thái dịch vụ và giảm rủi ro phụ thuộc vào vốn.

**Phân tích SWOT**

| | Tích cực | Tiêu cực |
| --- | --- | --- |
| **Bên trong** | **Điểm mạnh (S):** đội xe điện đồng nhất; giá ổn định; thương hiệu xanh; vốn và hệ sinh thái Vingroup; thị phần số 1 | **Điểm yếu (W):** phụ thuộc xe VinFast và trạm sạc V-Green; chi phí đầu tư và khuyến mãi lớn; giao đồ ăn, ví, tài chính còn mỏng so với Grab |
| **Bên ngoài** | **Cơ hội (O):** chính sách chuyển đổi xanh, hạn chế xe xăng ở nội đô; thị trường Đông Nam Á, Ấn Độ; IPO 2027–2028 | **Thách thức (T):** Grab đẩy mạnh xe điện và hạ giá; tắc nghẽn sạc giờ cao điểm; quy định khác nhau ở nước ngoài; rủi ro tài chính của hệ sinh thái mẹ |

**Đề xuất cải tiến**

| # | Đề xuất | Vấn đề giải quyết | Cách thực hiện |
| --- | --- | --- | --- |
| 1 | Gói hội viên thu phí (subscription) | Khách dễ chuyển sang app giá rẻ hơn | Phí tháng cố định, đổi lấy giảm giá mỗi chuyến, miễn phí giao đồ ăn, ưu tiên đón giờ cao điểm |
| 2 | Tích hợp điểm thưởng với hệ sinh thái Vingroup | Mỗi dịch vụ Vingroup có khách riêng | Tích điểm chung với Vinpearl, Vinmec, VinFast, VinSchool; liên kết tài khoản một lần đăng nhập |
| 3 | Đặt xe theo chuyến đi có trạm sạc | Xe điện chạy tỉnh xa lo không đủ pin | App tự tính lộ trình kèm điểm sạc, báo trước thời gian dừng; mở dịch vụ đi tỉnh, liên tỉnh |
| 4 | Điều phối sạc thông minh cho tài xế | Tài xế xếp hàng chờ sạc, mất giờ chạy | AI dự báo cầu và gợi ý sạc vào giờ thấp điểm, đặt chỗ sạc trước |
| 5 | Trợ lý AI đặt xe bằng giọng nói | Người lớn tuổi, khách du lịch khó dùng app | Đặt xe bằng tiếng Việt, tiếng Anh qua chat, giọng nói, Zalo |
| 6 | Mở rộng Xanh SM Ngon và ví điện tử | Doanh thu phụ thuộc gọi xe | Phủ thêm tỉnh thành, thêm đi chợ, giao tạp hóa; ví riêng để giữ tiền và dữ liệu khách |
| 7 | Tính năng an toàn và tiếp cận | Khách nữ đi đêm, người khuyết tật, trẻ em | Chọn tài xế nữ, xe có ghế trẻ em, xe hỗ trợ xe lăn, ghi âm chuyến đi khi khách đồng ý |
| 8 | Báo cáo CO₂ tiết kiệm | Giá trị "xanh" chưa được đo đếm | Hiển thị lượng CO₂ giảm mỗi chuyến; báo cáo ESG cho khách doanh nghiệp |

Ưu tiên ngắn hạn: đề xuất 1, 4 và 6 vì tác động trực tiếp đến tần suất sử dụng và thu nhập tài xế.

#### 2.4.10 Kết luận

Green SM thành công nhờ biến xe điện thành lợi thế cạnh tranh: giá ổn định, trải nghiệm đồng nhất và hệ sinh thái Vingroup đứng sau. Sau 3 năm, sản phẩm đã vượt Grab về thị phần gọi xe ô tô và vươn ra 6 quốc gia. Bài toán tiếp theo là chuyển từ tăng trưởng bằng vốn sang tăng trưởng bằng sự gắn bó của người dùng và lợi nhuận bền vững trước khi IPO.

### 2.5 Nguồn tham khảo

- [Xanh SM đổi tên – VnExpress (04/2026)](https://vnexpress.net/xanh-sm-doi-ten-5062145.html)
- [Green SM chiếm gần 55% thị phần taxi công nghệ quý I/2026 – LSVN](https://lsvn.vn/green-sm-chiem-gan-55-thi-phan-taxi-cong-nghe-viet-nam-trong-quy-i-2026-a172151.html)
- [Sau 3 năm GSM đã sở hữu gần 300.000 xe điện – Người Quan Sát](https://nguoiquansat.vn/sau-3-nam-gsm-da-so-huu-gan-300-000-xe-dien-nam-55-thi-phan-320964.html)
- [Green SM kinh doanh ra sao sau 2 năm ra nước ngoài – The Leader](https://theleader.vn/green-sm-kinh-doanh-ra-sao-sau-2-nam-mang-chuong-di-danh-xu-nguoi-d47075.html)
- [Doanh thu GSM vượt 16.000 tỷ đồng – Báo Pháp Luật](https://doanhnhan.baophapluat.vn/doanh-thu-gsm-vuot-16-000-ty-dong-ap-dao-tong-thu-cua-grab-mai-linh-va-vinasun.html)
- [Xanh SM vượt Grab ở mảng ô tô, hướng tới IPO – Doanh nghiệp Hội nhập](https://doanhnghiephoinhap.vn/xanh-sm-vuot-grab-o-mang-o-to-tang-toc-goi-von-huong-toi-ipo-20-ty-usd-128206.html)
- [GSM nhận gần 46.000 đơn cọc xe VinFast Green – Mekong ASEAN](https://mekongasean.vn/gsm-nhan-gan-46000-don-dat-coc-xe-vinfast-green-sau-72-gio-mo-ban-39480.html)
- [Ra mắt dịch vụ giao đồ ăn Xanh SM Ngon – The Leader](https://theleader.vn/ra-mat-dich-vu-giao-do-an-xanh-sm-ngon-d40711.html)
- [Xanh SM ra mắt dịch vụ giao hàng Xanh Express – Báo Đầu tư](https://baodautu.vn/xanh-sm-ra-mat-dich-vu-giao-hang-xanh-express-d204315.html)
- [Thuê xe điện chạy Green SM – greensm.com](https://www.greensm.com/vn-vi/news/thue-xe-dien-chay-green-sm-huong-toi-100-doanh-so-van-chuyen-trong-hai-nam-dau)
- [Sếp Green SM: Chúng tôi hiểu rõ người Việt cần gì – Báo Mới](https://baomoi.com/sep-green-sm-chung-toi-hieu-ro-nguoi-viet-can-gi-c55678152.epi)

Một số số liệu khác nhau giữa các nguồn (doanh thu 2025: 16.000 tỷ theo GSM, 17.400 tỷ theo Saigon Ratings; năm IPO: 2027 theo Reuters, 2028 theo SSI); tài liệu ghi rõ nguồn tại từng chỗ.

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
