#!/usr/bin/env python3
"""Python runner and input validator for ent-tnhh-2tv-incorporation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "002",
  "slug": "ent-tnhh-2tv-incorporation",
  "title": "Thành lập Công ty TNHH Hai thành viên trở lên",
  "description": "Hỗ trợ soạn thảo hồ sơ thành lập Công ty TNHH Hai thành viên trở lên (từ 2 đến 50 thành viên), thiết lập tỷ lệ vốn góp, cơ cấu Hội đồng thành viên và hoàn thiện thủ tục đăng ký doanh nghiệp.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Danh sách thành viên góp vốn",
      "detail": "Họ tên/Tên tổ chức, số CCCD/Mã số DN, địa chỉ liên lạc, phần vốn góp và tỷ lệ sở hữu (%) của từng thành viên (tổng từ 2 đến 50)."
    },
    {
      "field": "Thông tin định danh doanh nghiệp",
      "detail": "Tên công ty dự kiến, địa chỉ trụ sở chính, điện thoại và email liên hệ."
    },
    {
      "field": "Cơ cấu quản trị",
      "detail": "Chủ tịch Hội đồng thành viên, Giám đốc/Tổng giám đốc và số lượng Người đại diện theo pháp luật."
    },
    {
      "field": "Ngành nghề & Tài sản góp vốn",
      "detail": "Mã ngành VSIC cấp 4, tổng vốn điều lệ và loại tài sản góp vốn (VNĐ, ngoại tệ, tài sản định giá)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thẩm định cơ cấu thành viên và tỷ lệ vốn góp",
      "actions": [
        "Xác nhận số lượng thành viên nằm trong khoảng từ 2 đến 50 và không thuộc trường hợp bị cấm góp vốn.",
        "Kiểm tra tổng giá trị phần vốn góp của các thành viên khớp 100% với vốn điều lệ đăng ký."
      ]
    },
    {
      "stepTitle": "Tra cứu tên, trụ sở và mã ngành kinh doanh",
      "actions": [
        "Tra cứu trùng lặp tên doanh nghiệp trên hệ thống quốc gia và kiểm tra điều kiện trụ sở.",
        "Chuẩn hóa danh mục ngành nghề kinh doanh theo mã ngành cấp 4 VSIC 2018."
      ]
    },
    {
      "stepTitle": "Soạn thảo bộ hồ sơ thành lập và Điều lệ",
      "actions": [
        "Lập Giấy đề nghị đăng ký doanh nghiệp và Danh sách thành viên Công ty TNHH Hai thành viên trở lên.",
        "Soạn Điều lệ công ty quy định rõ tỷ lệ thông qua nghị quyết HĐTV, nguyên tắc chuyển nhượng vốn và xử lý thành viên không góp đủ vốn."
      ]
    },
    {
      "stepTitle": "Ký hồ sơ và nộp qua Cổng thông tin quốc gia",
      "actions": [
        "Thu thập chữ ký của tất cả thành viên (hoặc người đại diện theo ủy quyền) trên các văn bản bắt buộc.",
        "Nộp hồ sơ điện tử, theo dõi phản hồi của Phòng Đăng ký kinh doanh và nhận Giấy chứng nhận ĐKDN."
      ]
    },
    {
      "stepTitle": "Cấp Giấy chứng nhận phần vốn góp và thủ tục sau thành lập",
      "actions": [
        "Theo dõi tiến độ góp vốn trong 90 ngày; cấp Giấy chứng nhận phần vốn góp và lập Sổ đăng ký thành viên.",
        "Thực hiện khắc dấu, treo biển hiệu, đăng ký chữ ký số, tài khoản ngân hàng và khai thuế ban đầu."
      ]
    }
  ],
  "rules": [
    "Giới hạn thành viên: Tối thiểu 02 thành viên và tối đa không quá 50 thành viên (nếu vượt quá 50 phải chuyển đổi sang Công ty Cổ phần).",
    "Thời hạn góp vốn: 90 ngày kể từ ngày cấp Giấy chứng nhận ĐKDN; nếu thành viên không góp đủ, phải đăng ký thay đổi vốn điều lệ và tỷ lệ vốn góp trong 30 ngày kể từ ngày cuối cùng phải góp đủ.",
    "Tỷ lệ thông qua nghị quyết HĐTV mặc định: >= 65% tổng số vốn góp của các thành viên dự họp (hoặc >= 75% đối với các vấn đề trọng yếu theo Điều 59 Luật Doanh nghiệp)."
  ],
  "pitfalls": [
    "Ghi sai tổng tỷ lệ phần vốn góp hoặc làm tròn số thập phân dẫn đến tổng tỷ lệ khác 100%.",
    "Không lập Sổ đăng ký thành viên và không cấp Giấy chứng nhận phần vốn góp cho từng thành viên sau khi hoàn tất góp vốn.",
    "Để quá hạn 90 ngày góp vốn mà không điều chỉnh giảm vốn điều lệ theo số vốn thực góp, dẫn đến bị xử phạt vi phạm hành chính."
  ],
  "checklist": [
    "Giấy đề nghị đăng ký doanh nghiệp và Danh sách thành viên góp vốn.",
    "Điều lệ Công ty TNHH Hai thành viên trở lên có chữ ký đầy đủ các thành viên.",
    "Mẫu Giấy chứng nhận phần vốn góp và Sổ đăng ký thành viên.",
    "Checklist thủ tục sau cấp phép và lịch theo dõi thời hạn 90 ngày góp vốn."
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
