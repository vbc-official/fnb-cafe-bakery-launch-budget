#!/usr/bin/env python3
"""Python runner and input validator for fnb-cafe-bakery-launch-budget."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "322",
  "slug": "fnb-cafe-bakery-launch-budget",
  "title": "Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt",
  "description": "Lập bảng dự toán chi tiết tổng mức đầu tư ban đầu (CapEx) để mở quán Cafe - Bánh ngọt, phân bổ dòng tiền vốn lưu động dự phòng 3-6 tháng đầu, xây dựng cơ cấu chi phí vận hành (OpEx) và tính toán chính xác điểm hòa vốn (Break-Even Point) theo số ly/ngày.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Quy mô & diện tích mặt bằng",
      "detail": "Diện tích sàn (m2), số chỗ ngồi dự kiến, giá thuê mặt bằng/tháng, tiền cọc thuê nhà và thời gian miễn phí sửa chữa (Fit-out)."
    },
    {
      "field": "Mô hình phục vụ",
      "detail": "Quán Cafe Take-away nhỏ, Cafe ngồi tại chỗ, hay kết hợp Xưởng bánh tại quán (In-house Bakery)."
    },
    {
      "field": "Tổng ngân sách dự kiến",
      "detail": "Số vốn tối đa chủ đầu tư có thể huy động được và kỳ vọng thời gian hoàn vốn (Payback Period)."
    },
    {
      "field": "Giá bán & Food Cost dự kiến",
      "detail": "Giá bán trung bình 1 hóa đơn/ly (AOV) và tỷ lệ giá vốn nguyên liệu dự kiến (thường 22-28% cho Cafe & Bánh)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Bóc tách chi tiết 5 nhóm Chi phí đầu tư ban đầu (CapEx)",
      "actions": [
        "Nhóm 1 (Mặt bằng & Pháp lý): Tiền cọc thuê nhà (thường 2-3 tháng), tiền thuê trả trước, chi phí thành lập doanh nghiệp/HKD, giấy phép ATTP, PCCC.",
        "Nhóm 2 (Thiết kế & Cải tạo xây dựng): Thiết kế 2D/3D, phần thô (điện, nước, chống thấm, trần, sàn, sơn bả), bảng hiệu, hệ thống điều hòa và âm thanh/camera.",
        "Nhóm 3 (Máy móc thiết bị Bar & Bếp bánh): Máy pha cà phê, máy xay, máy làm đá, tủ mát trưng bày bánh, lò nướng, máy trộn bột, tủ đông và hệ thống POS/máy in.",
        "Nhóm 4 (Nội thất & Dụng cụ): Bàn ghế, quầy bar, ly tách, khay đĩa, dụng cụ pha chế và trang trí (Decor).",
        "Nhóm 5 (Chi phí tiền khai trương & Dự phòng): Nguyên liệu đợt đầu, đồng phục, Marketing khai trương và Quỹ dự phòng phát sinh thi công (10-15% tổng CapEx)."
      ]
    },
    {
      "stepTitle": "Thiết lập Quỹ Vốn lưu động dự phòng (Working Capital Buffer)",
      "actions": [
        "Tính tổng chi phí cố định 1 tháng (Tiền thuê nhà + Lương nhân viên + Điện nước + Khấu hao/Bảo trì).",
        "Trích riêng một khoản tiền mặt tương đương tối thiểu 3 tháng chi phí vận hành (không được dùng tiền này để đập vào trang trí nội thất) để nuôi quán giai đoạn đầu chưa có khách ổn định."
      ]
    },
    {
      "stepTitle": "Tính Điểm hòa vốn (Break-Even Point) theo Doanh thu và Số ly/ngày",
      "actions": [
        "Xác định Tỷ lệ Lãi gộp đóng góp (Contribution Margin Ratio = 100% - % Giá vốn nguyên liệu - % Phí giao hàng/Chiết khấu).",
        "Chia Tổng chi phí cố định tháng (OpEx cố định) cho Tỷ lệ Lãi gộp đóng góp để ra Doanh thu hòa vốn tháng, sau đó chia cho 30 ngày và Giá bán trung bình để ra Số đơn/ly tối thiểu mỗi ngày."
      ]
    },
    {
      "stepTitle": "Kiểm tra tính khả thi thực tế (Sanity Check) và Thời gian hoàn vốn",
      "actions": [
        "So sánh Số ly hòa vốn/ngày với năng lực phục vụ thực tế của mặt bằng (số ghế x vòng quay khách/ngày) và lưu lượng người qua lại khu vực đó.",
        "Tính toán Thời gian hoàn vốn (Payback Period = Tổng CapEx / Lợi nhuận ròng trung bình tháng); nếu > 24-30 tháng cho mô hình quán vừa và nhỏ thì cần xem lại giá thuê mặt bằng hoặc giảm CapEx."
      ]
    },
    {
      "stepTitle": "Lập 3 kịch bản dòng tiền 12 tháng đầu (Thận trọng - Cơ sở - Lạc quan)",
      "actions": [
        "Xây dựng dự báo doanh thu theo từng tháng với giả định tăng trưởng dần từ tháng 1 đến tháng 6.",
        "Đặt ngưỡng cắt lỗ hoặc tái cấu trúc rõ ràng (ví dụ: sau 4-6 tháng liên tiếp lỗ tiền mặt vượt quỹ dự phòng thì phải chuyển đổi mô hình hoặc sang nhượng)."
      ]
    }
  ],
  "rules": [
    "Tổng vốn cần chuẩn bị = Tổng CapEx (gồm 10-15% dự phòng thi công) + Vốn lưu động dự phòng 3-6 tháng + Tiền cọc mặt bằng.",
    "Doanh thu hòa vốn tháng (Break-Even Revenue) = Tổng chi phí cố định tháng / (1 - Tỷ lệ chi phí biến đổi %).",
    "Số đơn hàng hòa vốn/ngày = Doanh thu hòa vốn tháng / (30 ngày x Giá trị hóa đơn trung bình AOV).",
    "Nguyên tắc vàng thuê mặt bằng F&B: Tiền thuê nhà hàng tháng không nên vượt quá 10% - 15% doanh thu kỳ vọng (tối đa 18% với vị trí đắc địa bán mang đi)."
  ],
  "pitfalls": [
    "Dồn 100% số tiền có được vào việc sửa sang, trang trí quán thật đẹp (đội CapEx lên gấp rưỡi), đến ngày khai trương thì hết sạch tiền chạy Marketing và trả lương tháng đầu.",
    "Tính điểm hòa vốn mà quên cộng chi phí khấu hao máy móc, phí bảo trì, thuế và tiền phí chiết khấu của các app giao hàng.",
    "Chọn mặt bằng có tiền thuê quá cao (chiếm > 25% doanh thu khả thi) khiến quán lúc nào cũng đông khách nhưng cuối tháng tiền lời chỉ đủ trả cho chủ nhà."
  ],
  "checklist": [
    "Bảng dự toán CapEx chi tiết 5 nhóm hạng mục kèm cột Dự toán vs Thực tế (Budget Tracker).",
    "Bảng tính OpEx hàng tháng và Công cụ tính Điểm hòa vốn (Break-Even) theo Số ly/ngày.",
    "Mô hình dòng tiền 12 tháng đầu với 3 kịch bản (Thận trọng - Cơ sở - Lạc quan).",
    "Checklist thẩm định mặt bằng F&B trước khi đặt bút ký hợp đồng thuê."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
