# Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-cafe-bakery-launch-budget` | **Giấy phép:** MIT

Lập bảng dự toán chi tiết tổng mức đầu tư ban đầu (CapEx) để mở quán Cafe - Bánh ngọt, phân bổ dòng tiền vốn lưu động dự phòng 3-6 tháng đầu, xây dựng cơ cấu chi phí vận hành (OpEx) và tính toán chính xác điểm hòa vốn (Break-Even Point) theo số ly/ngày.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhà đầu tư hoặc chủ quán đang lên kế hoạch mở quán Cafe, Trà sữa, Tiệm bánh ngọt hoặc Bistro đầu tiên.
- Cần thuyết phục cổ đông góp vốn hoặc ngân hàng bằng một bản dự toán tài chính thực tế, không bị thiếu hụt vốn giữa chừng khi đang thi công.
- Đang cân nhắc lựa chọn giữa 2-3 mặt bằng có giá thuê và hiện trạng khác nhau, cần tính số ly phải bán mỗi ngày để hòa vốn.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-cafe-bakery-launch-budget` để thực hiện: Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nguyên tắc lập dự toán đầu tư (CapEx Budgeting) và kế hoạch vận hành (OpEx Financial Modeling) trong ngành F&B.
- Phương pháp phân tích Hòa vốn (Cost-Volume-Profit / Break-Even Analysis) theo sản lượng và doanh thu.
- Nguyên tắc bảo toàn thanh khoản: Dự phòng vốn lưu động tối thiểu 3-6 tháng chi phí cố định (Working Capital Runway).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Quy mô & diện tích mặt bằng** | Diện tích sàn (m2), số chỗ ngồi dự kiến, giá thuê mặt bằng/tháng, tiền cọc thuê nhà và thời gian miễn phí sửa chữa (Fit-out). |
| **Mô hình phục vụ** | Quán Cafe Take-away nhỏ, Cafe ngồi tại chỗ, hay kết hợp Xưởng bánh tại quán (In-house Bakery). |
| **Tổng ngân sách dự kiến** | Số vốn tối đa chủ đầu tư có thể huy động được và kỳ vọng thời gian hoàn vốn (Payback Period). |
| **Giá bán & Food Cost dự kiến** | Giá bán trung bình 1 hóa đơn/ly (AOV) và tỷ lệ giá vốn nguyên liệu dự kiến (thường 22-28% cho Cafe & Bánh). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Quy mô & diện tích mặt bằng": "<Diện tích sàn (m2), số chỗ ngồi dự kiến, giá thu>",
  "Mô hình phục vụ": "<Quán Cafe Take-away nhỏ, Cafe ngồi tại chỗ, hay >",
  "Tổng ngân sách dự kiến": "<Số vốn tối đa chủ đầu tư có thể huy động được và>",
  "Giá bán & Food Cost dự kiến": "<Giá bán trung bình 1 hóa đơn/ly (AOV) và tỷ lệ g>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Bóc tách chi tiết 5 nhóm Chi phí đầu tư ban đầu (CapEx)
  - Nhóm 1 (Mặt bằng & Pháp lý): Tiền cọc thuê nhà (thường 2-3 tháng), tiền thuê trả trước, chi phí thành lập doanh nghiệp/HKD, giấy phép ATTP, PCCC.
  - Nhóm 2 (Thiết kế & Cải tạo xây dựng): Thiết kế 2D/3D, phần thô (điện, nước, chống thấm, trần, sàn, sơn bả), bảng hiệu, hệ thống điều hòa và âm thanh/camera.
  - Nhóm 3 (Máy móc thiết bị Bar & Bếp bánh): Máy pha cà phê, máy xay, máy làm đá, tủ mát trưng bày bánh, lò nướng, máy trộn bột, tủ đông và hệ thống POS/máy in.
  - Nhóm 4 (Nội thất & Dụng cụ): Bàn ghế, quầy bar, ly tách, khay đĩa, dụng cụ pha chế và trang trí (Decor).
  - Nhóm 5 (Chi phí tiền khai trương & Dự phòng): Nguyên liệu đợt đầu, đồng phục, Marketing khai trương và Quỹ dự phòng phát sinh thi công (10-15% tổng CapEx).

### Bước 2: Thiết lập Quỹ Vốn lưu động dự phòng (Working Capital Buffer)
  - Tính tổng chi phí cố định 1 tháng (Tiền thuê nhà + Lương nhân viên + Điện nước + Khấu hao/Bảo trì).
  - Trích riêng một khoản tiền mặt tương đương tối thiểu 3 tháng chi phí vận hành (không được dùng tiền này để đập vào trang trí nội thất) để nuôi quán giai đoạn đầu chưa có khách ổn định.

### Bước 3: Tính Điểm hòa vốn (Break-Even Point) theo Doanh thu và Số ly/ngày
  - Xác định Tỷ lệ Lãi gộp đóng góp (Contribution Margin Ratio = 100% - % Giá vốn nguyên liệu - % Phí giao hàng/Chiết khấu).
  - Chia Tổng chi phí cố định tháng (OpEx cố định) cho Tỷ lệ Lãi gộp đóng góp để ra Doanh thu hòa vốn tháng, sau đó chia cho 30 ngày và Giá bán trung bình để ra Số đơn/ly tối thiểu mỗi ngày.

### Bước 4: Kiểm tra tính khả thi thực tế (Sanity Check) và Thời gian hoàn vốn
  - So sánh Số ly hòa vốn/ngày với năng lực phục vụ thực tế của mặt bằng (số ghế x vòng quay khách/ngày) và lưu lượng người qua lại khu vực đó.
  - Tính toán Thời gian hoàn vốn (Payback Period = Tổng CapEx / Lợi nhuận ròng trung bình tháng); nếu > 24-30 tháng cho mô hình quán vừa và nhỏ thì cần xem lại giá thuê mặt bằng hoặc giảm CapEx.

### Bước 5: Lập 3 kịch bản dòng tiền 12 tháng đầu (Thận trọng - Cơ sở - Lạc quan)
  - Xây dựng dự báo doanh thu theo từng tháng với giả định tăng trưởng dần từ tháng 1 đến tháng 6.
  - Đặt ngưỡng cắt lỗ hoặc tái cấu trúc rõ ràng (ví dụ: sau 4-6 tháng liên tiếp lỗ tiền mặt vượt quỹ dự phòng thì phải chuyển đổi mô hình hoặc sang nhượng).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tổng vốn cần chuẩn bị = Tổng CapEx (gồm 10-15% dự phòng thi công) + Vốn lưu động dự phòng 3-6 tháng + Tiền cọc mặt bằng.
- Doanh thu hòa vốn tháng (Break-Even Revenue) = Tổng chi phí cố định tháng / (1 - Tỷ lệ chi phí biến đổi %).
- Số đơn hàng hòa vốn/ngày = Doanh thu hòa vốn tháng / (30 ngày x Giá trị hóa đơn trung bình AOV).
- Nguyên tắc vàng thuê mặt bằng F&B: Tiền thuê nhà hàng tháng không nên vượt quá 10% - 15% doanh thu kỳ vọng (tối đa 18% với vị trí đắc địa bán mang đi).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Dồn 100% số tiền có được vào việc sửa sang, trang trí quán thật đẹp (đội CapEx lên gấp rưỡi), đến ngày khai trương thì hết sạch tiền chạy Marketing và trả lương tháng đầu.
- [!] Tính điểm hòa vốn mà quên cộng chi phí khấu hao máy móc, phí bảo trì, thuế và tiền phí chiết khấu của các app giao hàng.
- [!] Chọn mặt bằng có tiền thuê quá cao (chiếm > 25% doanh thu khả thi) khiến quán lúc nào cũng đông khách nhưng cuối tháng tiền lời chỉ đủ trả cho chủ nhà.

### Checklist đầu ra bắt buộc
- [ ] Bảng dự toán CapEx chi tiết 5 nhóm hạng mục kèm cột Dự toán vs Thực tế (Budget Tracker).
- [ ] Bảng tính OpEx hàng tháng và Công cụ tính Điểm hòa vốn (Break-Even) theo Số ly/ngày.
- [ ] Mô hình dòng tiền 12 tháng đầu với 3 kịch bản (Thận trọng - Cơ sở - Lạc quan).
- [ ] Checklist thẩm định mặt bằng F&B trước khi đặt bút ký hợp đồng thuê.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-cafe-bakery-launch-budget.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-cafe-bakery-launch-budget` (Windows) hoặc `~/.gemini/config/plugins/fnb-cafe-bakery-launch-budget` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-cafe-bakery-launch-budget/` vào `.agents/skills/fnb-cafe-bakery-launch-budget` hoặc `.claude/skills/fnb-cafe-bakery-launch-budget`.

### Cấu trúc tệp trong Repository
```text
fnb-cafe-bakery-launch-budget/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-cafe-bakery-launch-budget/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
