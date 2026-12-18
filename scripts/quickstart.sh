#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="322"
SKILL_SLUG="fnb-cafe-bakery-launch-budget"
REPO_URL="https://github.com/vbc-official/fnb-cafe-bakery-launch-budget.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Quy mô & diện tích mặt bằng" "Diện tích sàn (m2), số chỗ ngồi dự kiến, giá thuê mặt bằng/tháng, tiền cọc thuê nhà và thời gian miễn phí sửa chữa (Fit-out)."
  printf '  - %s: %s\n' "Mô hình phục vụ" "Quán Cafe Take-away nhỏ, Cafe ngồi tại chỗ, hay kết hợp Xưởng bánh tại quán (In-house Bakery)."
  printf '  - %s: %s\n' "Tổng ngân sách dự kiến" "Số vốn tối đa chủ đầu tư có thể huy động được và kỳ vọng thời gian hoàn vốn (Payback Period)."
  printf '  - %s: %s\n' "Giá bán & Food Cost dự kiến" "Giá bán trung bình 1 hóa đơn/ly (AOV) và tỷ lệ giá vốn nguyên liệu dự kiến (thường 22-28% cho Cafe & Bánh)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng dự toán CapEx chi tiết 5 nhóm hạng mục kèm cột Dự toán vs Thực tế (Budget Tracker)."
  printf '%s\n' "2. [ ] Bảng tính OpEx hàng tháng và Công cụ tính Điểm hòa vốn (Break-Even) theo Số ly/ngày."
  printf '%s\n' "3. [ ] Mô hình dòng tiền 12 tháng đầu với 3 kịch bản (Thận trọng - Cơ sở - Lạc quan)."
  printf '%s\n' "4. [ ] Checklist thẩm định mặt bằng F&B trước khi đặt bút ký hợp đồng thuê."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
