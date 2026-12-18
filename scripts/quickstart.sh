#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="002"
SKILL_SLUG="ent-tnhh-2tv-incorporation"
REPO_URL="https://github.com/vbc-official/ent-tnhh-2tv-incorporation.git"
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
  printf '  - %s: %s\n' "Danh sách thành viên góp vốn" "Họ tên/Tên tổ chức, số CCCD/Mã số DN, địa chỉ liên lạc, phần vốn góp và tỷ lệ sở hữu (%) của từng thành viên (tổng từ 2 đến 50)."
  printf '  - %s: %s\n' "Thông tin định danh doanh nghiệp" "Tên công ty dự kiến, địa chỉ trụ sở chính, điện thoại và email liên hệ."
  printf '  - %s: %s\n' "Cơ cấu quản trị" "Chủ tịch Hội đồng thành viên, Giám đốc/Tổng giám đốc và số lượng Người đại diện theo pháp luật."
  printf '  - %s: %s\n' "Ngành nghề & Tài sản góp vốn" "Mã ngành VSIC cấp 4, tổng vốn điều lệ và loại tài sản góp vốn (VNĐ, ngoại tệ, tài sản định giá)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Giấy đề nghị đăng ký doanh nghiệp và Danh sách thành viên góp vốn."
  printf '%s\n' "2. [ ] Điều lệ Công ty TNHH Hai thành viên trở lên có chữ ký đầy đủ các thành viên."
  printf '%s\n' "3. [ ] Mẫu Giấy chứng nhận phần vốn góp và Sổ đăng ký thành viên."
  printf '%s\n' "4. [ ] Checklist thủ tục sau cấp phép và lịch theo dõi thời hạn 90 ngày góp vốn."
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
