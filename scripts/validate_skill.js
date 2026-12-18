#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
