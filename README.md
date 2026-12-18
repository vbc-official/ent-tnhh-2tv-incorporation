# Thành lập Công ty TNHH Hai thành viên trở lên

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-tnhh-2tv-incorporation` | **Giấy phép:** MIT

Hỗ trợ soạn thảo hồ sơ thành lập Công ty TNHH Hai thành viên trở lên (từ 2 đến 50 thành viên), thiết lập tỷ lệ vốn góp, cơ cấu Hội đồng thành viên và hoàn thiện thủ tục đăng ký doanh nghiệp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thành lập Công ty TNHH Hai thành viên trở lên** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Từ 2 đến 50 cá nhân hoặc tổ chức cùng góp vốn thành lập Công ty TNHH.
- Cần tính toán tỷ lệ phần vốn góp, quyền biểu quyết và phân công Người đại diện theo pháp luật.
- Cần lập Danh sách thành viên, Điều lệ công ty và nộp hồ sơ đăng ký kinh doanh trực tuyến.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-tnhh-2tv-incorporation` để thực hiện: Thành lập Công ty TNHH Hai thành viên trở lên."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thành lập Công ty TNHH Hai thành viên trở lên."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thành lập Công ty TNHH Hai thành viên trở lên."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 (Chương III, Mục 1 về Công ty TNHH Hai thành viên trở lên).
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành (Nghị định 01/2021/NĐ-CP và các quy định sửa đổi, bổ sung).
- Quyết định 27/2018/QĐ-TTg về Hệ thống ngành kinh tế Việt Nam.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Danh sách thành viên góp vốn** | Họ tên/Tên tổ chức, số CCCD/Mã số DN, địa chỉ liên lạc, phần vốn góp và tỷ lệ sở hữu (%) của từng thành viên (tổng từ 2 đến 50). |
| **Thông tin định danh doanh nghiệp** | Tên công ty dự kiến, địa chỉ trụ sở chính, điện thoại và email liên hệ. |
| **Cơ cấu quản trị** | Chủ tịch Hội đồng thành viên, Giám đốc/Tổng giám đốc và số lượng Người đại diện theo pháp luật. |
| **Ngành nghề & Tài sản góp vốn** | Mã ngành VSIC cấp 4, tổng vốn điều lệ và loại tài sản góp vốn (VNĐ, ngoại tệ, tài sản định giá). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh sách thành viên góp vốn": "<Họ tên/Tên tổ chức, số CCCD/Mã số DN, địa chỉ li>",
  "Thông tin định danh doanh nghiệp": "<Tên công ty dự kiến, địa chỉ trụ sở chính, điện >",
  "Cơ cấu quản trị": "<Chủ tịch Hội đồng thành viên, Giám đốc/Tổng giám>",
  "Ngành nghề & Tài sản góp vốn": "<Mã ngành VSIC cấp 4, tổng vốn điều lệ và loại tà>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thẩm định cơ cấu thành viên và tỷ lệ vốn góp
  - Xác nhận số lượng thành viên nằm trong khoảng từ 2 đến 50 và không thuộc trường hợp bị cấm góp vốn.
  - Kiểm tra tổng giá trị phần vốn góp của các thành viên khớp 100% với vốn điều lệ đăng ký.

### Bước 2: Tra cứu tên, trụ sở và mã ngành kinh doanh
  - Tra cứu trùng lặp tên doanh nghiệp trên hệ thống quốc gia và kiểm tra điều kiện trụ sở.
  - Chuẩn hóa danh mục ngành nghề kinh doanh theo mã ngành cấp 4 VSIC 2018.

### Bước 3: Soạn thảo bộ hồ sơ thành lập và Điều lệ
  - Lập Giấy đề nghị đăng ký doanh nghiệp và Danh sách thành viên Công ty TNHH Hai thành viên trở lên.
  - Soạn Điều lệ công ty quy định rõ tỷ lệ thông qua nghị quyết HĐTV, nguyên tắc chuyển nhượng vốn và xử lý thành viên không góp đủ vốn.

### Bước 4: Ký hồ sơ và nộp qua Cổng thông tin quốc gia
  - Thu thập chữ ký của tất cả thành viên (hoặc người đại diện theo ủy quyền) trên các văn bản bắt buộc.
  - Nộp hồ sơ điện tử, theo dõi phản hồi của Phòng Đăng ký kinh doanh và nhận Giấy chứng nhận ĐKDN.

### Bước 5: Cấp Giấy chứng nhận phần vốn góp và thủ tục sau thành lập
  - Theo dõi tiến độ góp vốn trong 90 ngày; cấp Giấy chứng nhận phần vốn góp và lập Sổ đăng ký thành viên.
  - Thực hiện khắc dấu, treo biển hiệu, đăng ký chữ ký số, tài khoản ngân hàng và khai thuế ban đầu.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Giới hạn thành viên: Tối thiểu 02 thành viên và tối đa không quá 50 thành viên (nếu vượt quá 50 phải chuyển đổi sang Công ty Cổ phần).
- Thời hạn góp vốn: 90 ngày kể từ ngày cấp Giấy chứng nhận ĐKDN; nếu thành viên không góp đủ, phải đăng ký thay đổi vốn điều lệ và tỷ lệ vốn góp trong 30 ngày kể từ ngày cuối cùng phải góp đủ.
- Tỷ lệ thông qua nghị quyết HĐTV mặc định: >= 65% tổng số vốn góp của các thành viên dự họp (hoặc >= 75% đối với các vấn đề trọng yếu theo Điều 59 Luật Doanh nghiệp).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ghi sai tổng tỷ lệ phần vốn góp hoặc làm tròn số thập phân dẫn đến tổng tỷ lệ khác 100%.
- [!] Không lập Sổ đăng ký thành viên và không cấp Giấy chứng nhận phần vốn góp cho từng thành viên sau khi hoàn tất góp vốn.
- [!] Để quá hạn 90 ngày góp vốn mà không điều chỉnh giảm vốn điều lệ theo số vốn thực góp, dẫn đến bị xử phạt vi phạm hành chính.

### Checklist đầu ra bắt buộc
- [ ] Giấy đề nghị đăng ký doanh nghiệp và Danh sách thành viên góp vốn.
- [ ] Điều lệ Công ty TNHH Hai thành viên trở lên có chữ ký đầy đủ các thành viên.
- [ ] Mẫu Giấy chứng nhận phần vốn góp và Sổ đăng ký thành viên.
- [ ] Checklist thủ tục sau cấp phép và lịch theo dõi thời hạn 90 ngày góp vốn.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-tnhh-2tv-incorporation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-tnhh-2tv-incorporation` (Windows) hoặc `~/.gemini/config/plugins/ent-tnhh-2tv-incorporation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-tnhh-2tv-incorporation/` vào `.agents/skills/ent-tnhh-2tv-incorporation` hoặc `.claude/skills/ent-tnhh-2tv-incorporation`.

### Cấu trúc tệp trong Repository
```text
ent-tnhh-2tv-incorporation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-tnhh-2tv-incorporation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
