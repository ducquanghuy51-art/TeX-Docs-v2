# Quyết định kiến trúc: trạng thái khi phát hành M7

Nội dung đầy đủ: `../plans/plan-001_*.md`, mục I.2. Bảng này ghi trạng thái và chỗ làm khác.

| ADR | Chủ đề | Trạng thái | Ghi chú triển khai |
|---|---|---|---|
| 01 | Font | Dùng mặc định Q1 = A | **Khác plan:** sans = Source Sans Pro; toán tử = glyph TeX Gyre Termes Regular (không STIX); chữ và số toán = Termes Math; viết tay = Comic Neue; hiệu chỉnh bằng `FakeStretch` và tracking. `original` chưa kiểm được |
| 02 | Bleed | Khoá | |
| 03 | Đáy B = 261,0 mm | Khoá | khớp ngắt trang mục lục mẫu |
| 04 | Opener trang chẵn | Q2 = A (người dùng duyệt) | |
| 05 | Ảnh, màu theo chương | Khoá | thiếu ảnh: nền COL-02 + W06 |
| 06 | COL-04 | Khoá | |
| 07 | 5,67 bp; tắt ff | Khoá, **đổi cơ chế** | xoá cặp ff trong bảng ligature thay vì chèn U+200C (M1-notes) |
| 08 | eso-pic | Khoá | |
| 09 | Hộp không ngắt trang | Khoá | cao hơn trang: E05 |
| 10 | Lề, ghi chú bên phải | Khoá | thêm vá `marginnote` (M2-notes) |
| 11 | Neo ghi chú | Khoá | ghi chú bị đẩy lên không dời ghi chú phía trên |
| 12 | Checklist một trang | Khoá | |
| 13 | Dải navy theo phần | Khoá | |
| 14 | muskip, display | Khoá | 5 mu / 6,6 mu; `\mathsurround` 1,2 bp; `\apmdisplay` đặt theo baseline |
| 15 | Cross-topic | Khoá | 4 trang là do nội dung, lớp không ép |
| 16 | Tiêu đề chương dài | Khoá | |
| 17 | Explore, chấm dẫn, TOC 2 chữ số | Khoá | số hai chữ số trong mục lục sát chữ (xem dưới) |
| 18 | Nhóm WL phụ | Khoá | |
| 19 | Tiền, hậu truyện | Q3 = A (mặc định) | chỉ khung và `\apmstubpage` |
| 20 | SPC-12b | Khoá | |
| 21 | Ngoặc trong TOC | Khoá | |
| 22 | Reset bộ đếm | Khoá | |
| 23 | API | Q4 = A (mặc định) | tên theo II.3.b; lệnh bổ sung liệt kê ở README |

## Mặc định cho các `[HYPOTHESIS]` đang dùng (`APM-W14` liệt kê khi `draft`)

| Mã | Giả thuyết | Mặc định đang dùng | Cần gì để chốt |
|---|---|---|---|
| COL-04 | mực gốc là K100 | RGB `#231F20`; `print` dùng K100 | tệp in |
| COL-21 | trang Cross-topic dùng cam | nhãn và rule COL-21 | trang mẫu |
| GEO-15 | Checklist trang lẻ là ảnh gương | gương theo lề | trang mẫu |
| GEO-18 | thụt số hai chữ số | giữ +14,0 / +22,0. "10" chỉ cách chữ khoảng 0,5 bp, **trông dính** | mục lục có chương ≥ 10 |
| CMP-02 | mỗi chương một ảnh | `\chapterimage` | trang mở chương khác |
| CMP-03 | tiêu đề hai dòng | đáy dải cố định, mọc lên | mẫu tiêu đề dài |
| CMP-07 | navy tiền truyện 153,3 mm | tham số `hdrdark` | trang tiền truyện khác |
| GR-12 | bộ đếm reset theo chương | `\newcounter[chapter]` | chương 2 |
| GR-24 | cách tắt ff | vá bảng ligature | thử trên font gốc |
| SPC-11 | đệm panel Checklist | 14,9 / 15,1 / 36,0 | Checklist khác |
| WL-28 | font thay thế đủ gần | đạt CAL ± 1,5%; chuỗi khác có thể lệch hơn | font gốc |
| WL-33 | opener trang chẵn | phương án A | trang mẫu chương 3 |

## Mở

- **GAP-01:** hồ sơ không có chữ trong ô bảng Checklist.
- Hình đặt cạnh câu hỏi (M6.3 #5) chưa có lệnh hỗ trợ.
