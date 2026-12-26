# Báo cáo sai lệch từng trang: class `ib-physics` so với sách gốc

Sản phẩm nghiệm thu của Giai đoạn 12 (Blueprint §7.4). Phần "Engine" bên dưới được sinh tự động bởi `tests/report.py` từ số liệu mà 11 script `compare*.py` ghi lại tại chỗ chúng quyết định đạt hay trượt. Không số nào trong các bảng được chép tay.

## Cách đọc

- **Đơn vị:** px trên ảnh trang rộng 1569 px (1 px ≈ 0,39 bp ≈ 0,14 mm). Độ lệch là bản dựng trừ bản gốc.
- **Cùng một hàm đo** chạy trên ảnh trang gốc và ảnh bản dựng. Trang thử dùng **chữ giả**, không chép lại nội dung sách. Vì vậy báo cáo đo vị trí, kích thước, màu và hình khối, **không** đo độ giống của từng chữ hay chỗ ngắt dòng.
- **Trang ở đây** là trang thử dựng riêng cho một trang gốc, có thể chỉ gồm một phần nội dung của trang đó (xem cột "Nội dung được so"). Số 0 ở cột "Trượt" **không** có nghĩa cả trang đã giống 100 %.
- **Trung vị / P95 / Lớn nhất** tính trên các phép đo vị trí và kích thước đã đạt. Không gộp: ngoại lệ nguồn, phép đếm, phép so có/không, IoU, độ đậm, và bề rộng/cao chữ (có cột riêng vì phụ thuộc font thay thế).
- **Ngưỡng đạt** phần lớn là ±2 px (baseline, mép khối, rule) và ±3 px (mép trái chữ). IoU khối màu ≥ 0,98; IoU rule header ≥ 0,975. Một số phép đo có ngưỡng rộng hơn: bề rộng mục tiêu đề ≤ 6 px; **đáy thanh dọc hộp Nature of Science ≤ 8 px**, vì chính trang gốc lệch so với dòng cuối từ −3 đến +7 px. Sai lệch lớn nhất 8 px trong bảng là phép đo này. Ngưỡng đầy đủ nằm ở đầu mỗi script.
- **Ngoại lệ nguồn** là chỗ phép đo vượt ngưỡng, đã được xếp vào bất quy tắc của sách gốc hoặc do font thay thế, vẫn in ra và đếm riêng. Cuối mỗi phần có bảng đầy đủ kèm lý do. Đây là phán đoán của người dựng sau khi xem ảnh, không phải kết quả đo. Hiện có 94 ngoại lệ: 44 do độ đệm bên của font thay thế hoặc do cách bộ đo xử lý ký tự; 50 do bản gốc dàn không đều, do ảnh/chú thích chi phối chiều cao hộp, hoặc là hệ quả của các chỗ đó. Ngoài các ngoại lệ trong bảng còn một chỗ đặt tay trong trang thử trang 20: khoảng cách Q7 → Q8 là 44 px thay vì 46,8 px.
- Một vài ngưỡng và hằng số bố cục được **hiệu chỉnh trên chính các trang được so**. Vì vậy kết quả cho biết mức tái tạo các trang đã đo, chưa phải khả năng dự đoán một trang chưa thấy.

## Hai engine

Hồi quy từ trạng thái sạch (ngày 29/11/2026) trên mỗi engine: 141 tệp trang thử biên dịch không lỗi, không `Overfull`, không `Missing character`, không cảnh báo font; 26/26 script nghiệm thu thoát mã 0. Trong 8687 phép so, chỉ 11 bản ghi khác nhau giữa LuaLaTeX và XeLaTeX: 2 phép đo bề rộng tiêu đề khác 1 px (XeLaTeX gần gốc hơn), còn lại khác dưới 0,3 px hoặc dưới 0,0001 IoU; không phép nào đổi kết quả đạt/trượt. Bảng dưới đây lấy số của **LuaLaTeX**.

## Độ phủ: "64/64 trang" nghĩa là gì

Cả 64 trang mẫu đã phân tích đều **có** phép so trực tiếp. Điều đó **không** có nghĩa mọi thứ trên mỗi trang đã được so. Có trang chỉ có vài phép (trang 12 và 17: 2 phép mỗi trang).

Đợt thứ hai bổ sung 23 trang:

| Trang | Đã so | KHÔNG so |
|---|---|---|
| 4, 8, 10 | nhịp chữ thân, tiêu đề, danh sách (nhóm kiểm độc lập, không hằng số nào chỉnh theo); hộp ví dụ ở trang 4, 10 | header; hình, chú thích hình, chú thích lề; chữ chạy cạnh hình ở trang 8; tiêu đề mục hai dòng và tiêu đề phụ cạnh hình ở trang 10 |
| 112 | nhịp chữ thân dưới hộp; hộp câu hỏi (21 dòng, nửa trái) | header; đồ thị, ảnh, chú thích hình; chiều cao hộp bị ảnh chi phối (ngoại lệ) |
| 551, 562, 563 | baseline đầu cột, nhịp, mép trái từng dòng | header; bên trong khối phân số xếp chồng (41 phép, cột "Không so"). Cấu trúc từng cột **nhập tay** theo ảnh gốc |
| 566–576, 578–580 | như trên | header. Loại dòng đọc từ độ thụt trên ảnh gốc và chữ cái đầu mục nhập bằng mắt, nên mép trái không phải kiểm độc lập; nhịp dọc là kiểm độc lập. Khối công thức trong Glossary thay bằng dòng chữ |
| 582, 585 | như trên (585: loại dòng đọc từ ảnh gốc) | header |

**Hằng số của class được thêm hoặc đổi trong đợt này, hiệu chỉnh trên chính các trang vừa so** (vì vậy phép so tại những chỗ này không độc lập):

- `\ansbullet`, `\ansdot`: chấm ở cột ý, thụt treo 23 px (đo trên trang 562). Bản trước đặt chấm lệch trái khoảng 20 px và không thụt treo.
- Khoảng trước tiêu đề chương trong đáp án hai cột: 72 → 83 px (khớp 6 trong 9 chỗ). Ba cột giữ 72.
- "Paper" ở đầu cột: thấp hơn dòng chữ 8 px (một mẫu, trang 562).
- Công thức trong **phần đề** của hộp ví dụ: thêm 5 px trước, 15 px sau. `[HYPOTHESIS]`, một mẫu (trang 4).
- Hộp kết thúc bằng dòng chữ có phân số trong dòng: chừa thêm độ sâu mẫu số + 3 px. Quy tắc + 3 px lấy từ dải công thức; trang 10 là mẫu xác nhận.

Đợt này cũng sửa **bộ đo**: bản cũ bỏ sót chữ cái đầu mục hẹp (I, J, T, Y) trên ảnh nhiều cột. Bảy trang phần cuối sách đã so trước đó cho kết quả không đổi sau khi sửa.

## Phần không nằm trong các bảng so trang gốc

Các lỗi hay đặc điểm của bản gốc được tái tạo bằng module `ibp-compat` (R-08, R-11, R-14; R-09 bằng `opener-parity=source`) được kiểm bằng `check_compat.py`. Script này chỉ kiểm bản dựng, ví dụ tắt compat thì trang ra giống từng pixel và bật thì chỉ đúng các trang dự kiến thay đổi. Nó **không** phải phép so với ảnh gốc, trừ header trang v (có trong bảng). R-10, R-12, R-13 là dữ liệu nội dung, người soạn nhập tay. Hành vi dàn trang (không tách hộp, không bỏ rơi tiêu đề, tài liệu tích hợp cả cuốn) được kiểm bằng các script `check_*.py`.


## Engine: lualatex

Tổng: **8687 phép so** trên **64 trang gốc**; trượt 0; ngoại lệ nguồn 94. Sai lệch vị trí (px): trung vị 1,0, phân vị 95 2,0, lớn nhất 8,0.

Ngoài ra **41 phép đo cố ý KHÔNG thực hiện** (khối phân số xếp chồng trong đáp án: trang thử chỉ giữ số dòng); chúng không nằm trong tổng trên.

| Trang | PDF | Nội dung được so | Phép so | Trượt | Ngoại lệ | Không so | Trung vị | P95 | Lớn nhất | Bề rộng/cao chữ lớn nhất | IoU nhỏ nhất |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iv | 4 | mục lục, trang mở | 266 | 0 | 0 | – | 1,0 | 3,0 | 4,0 | 6,0 | 0,992 |
| v | 5 | header, mục lục | 250 | 0 | 1 | – | 1,0 | 2,0 | 4,0 | – | – |
| vi | 6 | mục lục | 120 | 0 | 0 | – | 1,0 | 2,0 | 3,0 | – | – |
| vii | 7 | lề, chú thích, nhịp, trang mở | 70 | 0 | 0 | – | 0,0 | 1,0 | 2,0 | 3,0 | 0,987 |
| viii | 8 | header, lưới, nhịp | 58 | 0 | 0 | – | 1,0 | 1,0 | 2,0 | – | 0,990 |
| 1 | 10 | lề, chú thích, nhịp, trang mở | 90 | 0 | 0 | – | 0,0 | 1,0 | 2,0 | 5,0 | 0,992 |
| 2 | 11 | bảng, hình, header, hộp, lưới, lề, chú thích | 130 | 0 | 0 | – | 0,0 | 3,0 | 8,0 | – | 0,995 |
| 3 | 12 | bảng, hình, header, lưới, lề, chú thích | 105 | 0 | 1 | – | 0,0 | 3,0 | 4,0 | – | 0,992 |
| 4 | 13 | hộp, nhịp | 67 | 0 | 3 | – | 1,0 | 3,0 | 3,0 | – | 0,997 |
| 5 | 14 | bảng, hình, lề, chú thích | 311 | 0 | 0 | – | 0,1 | 1,0 | 2,0 | – | – |
| 6 | 15 | hộp, lề, chú thích | 83 | 0 | 2 | – | 0,0 | 2,0 | 2,0 | – | 0,986 |
| 7 | 16 | nhịp | 35 | 0 | 0 | – | 0,0 | 1,0 | 2,0 | – | – |
| 8 | 17 | nhịp | 19 | 0 | 0 | – | 1,0 | 2,0 | 2,0 | – | – |
| 9 | 18 | nhịp | 39 | 0 | 0 | – | 1,0 | 2,0 | 2,0 | – | – |
| 10 | 19 | hộp, nhịp | 57 | 0 | 0 | – | 1,0 | 2,0 | 3,0 | – | 0,983 |
| 11 | 20 | hộp, nhịp, toán | 98 | 0 | 3 | – | 0,1 | 1,0 | 2,0 | – | 0,999 |
| 12 | 21 | bảng, hình | 2 | 0 | 0 | – | 1,0 | 1,0 | 1,0 | – | – |
| 13 | 22 | bảng, hình, lề, chú thích | 19 | 0 | 0 | – | 0,0 | 1,0 | 1,0 | – | – |
| 14 | 23 | bảng, hình, toán | 19 | 0 | 1 | – | 0,5 | 2,0 | 2,0 | – | – |
| 15 | 24 | bảng, hình, lề, chú thích | 14 | 0 | 0 | – | 1,0 | 3,0 | 3,0 | – | – |
| 16 | 25 | bảng, hình, nhịp, toán | 21 | 0 | 0 | – | 1,0 | 2,0 | 2,0 | – | – |
| 17 | 26 | bảng, hình | 2 | 0 | 0 | – | 0,0 | 0,0 | 0,0 | – | – |
| 18 | 27 | bảng, hình, hộp | 67 | 0 | 0 | – | 0,0 | 2,0 | 3,0 | – | 0,991 |
| 19 | 28 | câu hỏi thi, header | 152 | 0 | 0 | – | 0,0 | 2,0 | 3,0 | 5,0 | 0,994 |
| 20 | 29 | câu hỏi thi, header | 136 | 0 | 0 | – | 0,0 | 2,0 | 3,0 | – | 0,995 |
| 109 | 118 | bảng, hình, header, lề, chú thích | 17 | 0 | 0 | – | 0,0 | 2,0 | 2,0 | – | 0,980 |
| 110 | 119 | header | 10 | 0 | 0 | – | 0,0 | 2,0 | 2,0 | – | 0,982 |
| 111 | 120 | hộp | 30 | 0 | 2 | – | 0,0 | 2,0 | 2,0 | – | 0,985 |
| 112 | 121 | hộp, nhịp | 55 | 0 | 2 | – | 1,0 | 3,0 | 3,0 | – | – |
| 113 | 122 | hộp | 23 | 0 | 1 | – | 1,0 | 1,0 | 1,0 | – | 0,983 |
| 114 | 123 | bảng, hình, lề, chú thích | 69 | 0 | 0 | – | 0,0 | 1,0 | 2,0 | – | – |
| 115 | 124 | lề, chú thích, toán | 11 | 0 | 1 | – | 1,0 | 2,0 | 2,0 | – | – |
| 116 | 125 | hộp, toán | 66 | 0 | 0 | – | 1,0 | 2,0 | 2,0 | – | 0,995 |
| 117 | 126 | lề, chú thích, nhịp | 9 | 0 | 0 | – | 0,0 | 1,0 | 1,0 | – | – |
| 118 | 127 | hộp | 76 | 0 | 0 | – | 1,0 | 2,0 | 2,0 | – | 0,986 |
| 119 | 128 | bảng, hình | 4 | 0 | 2 | – | 1,0 | 1,0 | 1,0 | – | – |
| 548 | 557 | phần cuối sách | 104 | 0 | 1 | – | 1,0 | 2,0 | 3,0 | 4,0 | – |
| 549 | 558 | header | 9 | 0 | 0 | – | 0,0 | 1,0 | 1,0 | – | 0,986 |
| 550 | 559 | header | 9 | 0 | 0 | – | 0,0 | 2,0 | 2,0 | – | 0,990 |
| 551 | 560 | phần cuối sách | 343 | 0 | 5 | – | 1,0 | 2,0 | 3,0 | – | – |
| 561 | 570 | phần cuối sách | 177 | 0 | 4 | – | 1,0 | 2,0 | 3,0 | 6,0 | – |
| 562 | 571 | phần cuối sách | 182 | 0 | 8 | 26 | 1,0 | 2,0 | 3,0 | – | – |
| 563 | 572 | phần cuối sách | 183 | 0 | 8 | 15 | 1,0 | 2,0 | 3,0 | – | – |
| 565 | 574 | phần cuối sách | 229 | 0 | 4 | – | 1,0 | 2,0 | 3,0 | 6,0 | – |
| 566 | 575 | phần cuối sách | 246 | 0 | 1 | – | 1,0 | 2,0 | 2,0 | – | – |
| 567 | 576 | phần cuối sách | 246 | 0 | 0 | – | 1,0 | 1,0 | 2,0 | – | – |
| 568 | 577 | phần cuối sách | 242 | 0 | 5 | – | 1,0 | 2,0 | 2,0 | – | – |
| 569 | 578 | phần cuối sách | 242 | 0 | 1 | – | 1,0 | 1,0 | 3,0 | – | – |
| 570 | 579 | phần cuối sách | 238 | 0 | 1 | – | 1,0 | 2,0 | 2,0 | – | – |
| 571 | 580 | phần cuối sách | 246 | 0 | 4 | – | 1,0 | 2,0 | 3,0 | – | – |
| 572 | 581 | phần cuối sách | 242 | 0 | 0 | – | 1,0 | 1,0 | 2,0 | – | – |
| 573 | 582 | phần cuối sách | 238 | 0 | 3 | – | 1,0 | 2,0 | 2,0 | – | – |
| 574 | 583 | phần cuối sách | 240 | 0 | 2 | – | 1,0 | 1,0 | 3,0 | – | – |
| 575 | 584 | phần cuối sách | 246 | 0 | 1 | – | 1,0 | 3,0 | 3,0 | – | – |
| 576 | 585 | phần cuối sách | 222 | 0 | 7 | – | 1,0 | 2,0 | 3,0 | – | – |
| 577 | 586 | phần cuối sách | 242 | 0 | 4 | – | 1,0 | 1,0 | 2,0 | – | – |
| 578 | 587 | phần cuối sách | 246 | 0 | 1 | – | 1,0 | 2,0 | 3,0 | – | – |
| 579 | 588 | phần cuối sách | 242 | 0 | 2 | – | 1,0 | 1,0 | 2,0 | – | – |
| 580 | 589 | phần cuối sách | 222 | 0 | 8 | – | 1,0 | 2,0 | 3,0 | – | – |
| 581 | 590 | phần cuối sách | 107 | 0 | 2 | – | 1,0 | 1,0 | 2,0 | 6,0 | – |
| 582 | 591 | phần cuối sách | 87 | 0 | 2 | – | 0,0 | 2,0 | 2,0 | – | – |
| 583 | 592 | phần cuối sách | 337 | 0 | 0 | – | 1,0 | 2,0 | 3,0 | 1,0 | – |
| 584 | 593 | phần cuối sách | 359 | 0 | 1 | – | 1,0 | 2,0 | 3,0 | – | – |
| 585 | 594 | phần cuối sách | 361 | 0 | 0 | – | 1,0 | 2,0 | 3,0 | – | – |

**Độ phủ:** 64/64 trang mẫu đã phân tích có phép so trực tiếp.

### Ngoại lệ nguồn theo trang

Lý do được ghi không dấu, lấy nguyên văn từ biến `KNOWN` của script so.

| Trang | Nhóm | Phép so | Lệch (px) hoặc IoU | Lý do |
|---|---|---|---|---|
| v | header | `rule header` | 0,915 | trang v: rule goc day 5.67 px, cac trang khac khoang 5.2 px |
| 3 | bảng, hình | `cot 0 dong 3 baseline` | -4,0 | phep do tren anh goc bi lech vi o co nhieu chu duoi (hang ke ben dung nhip) |
| 4 | hộp | `hop weframe x@292` | -4,0 | dong cong thuc mo dau bang P nghieng (dem ben khac font) |
| 4 | hộp | `hop weframe x@512` | -4,0 | dong mo dau bang chu i (dem ben khac font thay the) |
| 4 | hộp | `hop wefill x@512` | -4,0 | dong mo dau bang chu i (dem ben khac font thay the) |
| 6 | hộp | `hop q bottom` | -5,0 | p6: dem day 18 px; p116/p118 la 14 |
| 6 | hộp | `hop weframe bottom` | 6,0 | p6: day khung cach panel 11 px; cac mau khac 15-20 |
| 11 | hộp | `hop weframe bottom` | -9,0 | he qua cua day panel p11 |
| 11 | hộp | `hop wefill bottom` | -7,0 | p11: dem day panel 22 px; p6/p18/p116 la 14-15 |
| 11 | hộp | `hop wefill` | 0,966 | he qua cua day panel p11 |
| 14 | toán | `dong@630` | – | p14: dong chu sau cong thuc chi cach 42 px; moi mau khac 53-55 |
| 111 | hộp | `hop tok bottom` | -5,0 | p111: dem day 22 px; cac mau khac 15-16 |
| 111 | hộp | `hop tok` | 0,979 | he qua cua dem day p111 |
| 112 | hộp | `hop q bottom` | -23,0 | p112: chieu cao hop do chu thich hinh ben phai quyet dinh |
| 112 | hộp | `hop q` | 0,975 | he qua cua day hop p112 |
| 113 | hộp | `hop panel bottom` | -14,0 | p113: dem day 28 px; p118 la 16 |
| 115 | lề, chú thích | `dinh` | -8,0 | trang 115: dinh icon banh rang trong goc lech quy luat cua cac trang khac |
| 119 | bảng, hình | `o vuong 0 x` | -4,0 | trang 119 thut o chu thich 3 px so voi mep hinh |
| 119 | bảng, hình | `o vuong 1 x` | -3,0 | trang 119 thut o chu thich 2-3 px so voi mep hinh |
| 548 | phần cuối sách | `cot 1 dong 0 mep trai` | -9,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 551 | phần cuối sách | `cot 1 dong 12 nhip` | -3,0 | trang 551: muc 'a i, ii' in bang co chu lon hon cac muc khac |
| 551 | phần cuối sách | `cot 1 dong 14 nhip` | -3,0 | trang 551: muc 'a i, ii' in bang co chu lon hon cac muc khac |
| 551 | phần cuối sách | `cot 1 dong 15 nhip` | -3,0 | trang 551: muc 'a i, ii' in bang co chu lon hon cac muc khac |
| 551 | phần cuối sách | `cot 3 dong 25 nhip` | -3,0 | trang 551: khoang giua hai muc 34 px; tren trang nay khoang cung loai phan lon 31..32 |
| 551 | phần cuối sách | `cot 3 dong 31 nhip` | -3,0 | trang 551: khoang giua hai muc 34 px; tren trang nay khoang cung loai phan lon 31..32 |
| 561 | phần cuối sách | `cot 1 dong 0 mep trai` | -9,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 561 | phần cuối sách | `cot 1 dong 5 nhip` | 12,0 | khoang truoc tieu de chuong trong goc dan tay: 71 px (mac dinh hai cot 83; khop 6 trong 9 cho) |
| 561 | phần cuối sách | `cot 2 dong 28 nhip` | -3,0 | trang 561: muc 3c in bang co chu lon hon cac muc khac |
| 561 | phần cuối sách | `cot 2 dong 29 nhip` | -3,0 | trang 561: muc 3c in bang co chu lon hon cac muc khac |
| 562 | phần cuối sách | `cot 1 dong 2 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 562 | phần cuối sách | `cot 1 dong 6 mep trai` | 5,0 | trang 562: cham dau lech trai 7 px so voi cham thu hai (dan tay) |
| 562 | phần cuối sách | `cot 1 dong 7 mep trai` | 6,0 | trang 562: cham dau lech trai 7 px so voi cham thu hai (dan tay) |
| 562 | phần cuối sách | `cot 1 dong 17 mep trai` | -4,0 | trang 562: cac dong noi cua y 3a lui phai 4..5 px so voi cot noi dung |
| 562 | phần cuối sách | `cot 2 dong 4 mep trai` | 10,0 | trang 562: nhan 'ii' trong goc bi keo sang trai 10 px (dan tay) |
| 562 | phần cuối sách | `cot 2 dong 9 nhip` | 20,0 | khoang truoc tieu de chuong trong goc dan tay: 63 px (mac dinh hai cot 83; khop 6 trong 9 cho) |
| 562 | phần cuối sách | `cot 2 dong 15 nhip` | 6,0 | trang 562 cot 2: khoang quanh 'Paper 2' bi nen lai 5..6 px |
| 562 | phần cuối sách | `cot 2 dong 16 nhip` | 5,0 | trang 562 cot 2: khoang quanh 'Paper 2' bi nen lai 5..6 px |
| 563 | phần cuối sách | `cot 1 dong 24 mep trai` | 6,0 | trang 563: chu cua y d, e dat lech trai 6 px so voi cac y khac |
| 563 | phần cuối sách | `cot 1 dong 25 mep trai` | 6,0 | trang 563: chu cua y d, e dat lech trai 6 px so voi cac y khac |
| 563 | phần cuối sách | `cot 2 dong 14 nhip` | 7,0 | khoang truoc tieu de chuong trong goc dan tay: 76 px (mac dinh hai cot 83; khop 6 trong 9 cho) |
| 563 | phần cuối sách | `cot 2 dong 14 mep trai` | -10,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 563 | phần cuối sách | `cot 2 dong 35 mep trai` | -10,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 563 | phần cuối sách | `cot 2 dong 38 mep trai` | -5,0 | dong luoi dap an mo dau bang chu so 7 (dem ben khac font thay the) |
| 563 | phần cuối sách | `cot 2 dong 41 nhip` | -3,0 | trang 563: doan 1a cuoi trang duoc dan nhip 31 px thay vi 28.5 |
| 563 | phần cuối sách | `cot 2 dong 43 nhip` | -3,0 | trang 563: doan 1a cuoi trang duoc dan nhip 31 px thay vi 28.5 |
| 565 | phần cuối sách | `cot 1 dong 0 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 565 | phần cuối sách | `cot 1 dong 18 mep trai` | -4,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 565 | phần cuối sách | `cot 1 dong 41 mep trai` | -4,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 565 | phần cuối sách | `cot 2 dong 52 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 566 | phần cuối sách | `cot 1 dong 28 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 568 | phần cuối sách | `cot 1 dong 3 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 568 | phần cuối sách | `cot 1 dong 24 nhip` | -9,0 | trang 568: khoi cong thuc trong muc Equations of motion duoc dan rieng (khoang them truoc, sau va giua cac dong) |
| 568 | phần cuối sách | `cot 1 dong 25 nhip` | -3,0 | trang 568: khoi cong thuc trong muc Equations of motion duoc dan rieng (khoang them truoc, sau va giua cac dong) |
| 568 | phần cuối sách | `cot 1 dong 27 nhip` | -3,0 | trang 568: khoi cong thuc trong muc Equations of motion duoc dan rieng (khoang them truoc, sau va giua cac dong) |
| 568 | phần cuối sách | `cot 1 dong 28 nhip` | -16,0 | trang 568: khoi cong thuc trong muc Equations of motion duoc dan rieng (khoang them truoc, sau va giua cac dong) |
| 569 | phần cuối sách | `cot 2 dong 43 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 570 | phần cuối sách | `cot 1 dong 44 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 571 | phần cuối sách | `cot 1 dong 40 mep trai` | -4,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 571 | phần cuối sách | `cot 1 dong 51 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 571 | phần cuối sách | `cot 2 dong 7 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 571 | phần cuối sách | `cot 2 dong 23 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 573 | phần cuối sách | `cot 1 dong dau baseline` | -27,0 | cot goc bat dau thap hon mot dong (26..27 px) so voi cac cot trang tiep khac |
| 573 | phần cuối sách | `cot 1 dong 11 mep trai` | -4,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 573 | phần cuối sách | `cot 2 dong dau baseline` | -27,0 | cot goc bat dau thap hon mot dong (26..27 px) so voi cac cot trang tiep khac |
| 574 | phần cuối sách | `cot 1 dong dau baseline` | -26,0 | cot goc bat dau thap hon mot dong (26..27 px) so voi cac cot trang tiep khac |
| 574 | phần cuối sách | `cot 2 dong 38 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 575 | phần cuối sách | `cot 1 dong 34 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 576 | phần cuối sách | `cot 1 dong 0 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 576 | phần cuối sách | `cot 1 dong 1 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 576 | phần cuối sách | `cot 1 dong 3 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 576 | phần cuối sách | `cot 1 dong 6 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 576 | phần cuối sách | `cot 1 dong 7 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 576 | phần cuối sách | `cot 1 dong 30 mep trai` | -7,0 | dong cong thuc G = ... trong goc duoc thut them bang tay |
| 576 | phần cuối sách | `cot 2 dong 21 nhip` | -3,0 | trang 576: mot khoang 31 px giua hai dong thuong, khong thay nguyen nhan |
| 577 | phần cuối sách | `cot 1 dong 1 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 577 | phần cuối sách | `cot 1 dong 51 nhip` | -3,0 | dong cong thuc co phan so xep chong cao hon dong thuong |
| 577 | phần cuối sách | `cot 1 dong 56 mep trai` | -11,0 | dong 1/C_series trong goc duoc thut them bang tay |
| 577 | phần cuối sách | `cot 2 dong 23 mep trai` | -4,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 578 | phần cuối sách | `cot 1 dong 10 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 579 | phần cuối sách | `cot 1 dong 29 nhip` | -3,0 | trang 579: khoang truoc chu cai 31 px; 36 trong 40 khoang cung loai tren cac trang Glossary la 28..29 |
| 579 | phần cuối sách | `cot 1 dong 39 nhip` | -3,0 | trang 579: khoang truoc chu cai 31 px; 36 trong 40 khoang cung loai tren cac trang Glossary la 28..29 |
| 580 | phần cuối sách | `cot 1 dong 6 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 580 | phần cuối sách | `cot 1 dong 9 mep trai` | -5,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
| 580 | phần cuối sách | `cot 1 dong 37 nhip` | -6,0 | dong cong thuc co phan so xep chong cao hon dong thuong |
| 580 | phần cuối sách | `cot 1 dong 48 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 580 | phần cuối sách | `cot 1 dong 50 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 580 | phần cuối sách | `cot 1 dong 52 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 580 | phần cuối sách | `cot 1 dong 54 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 580 | phần cuối sách | `cot 2 dong 5 mep trai` | -5,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 581 | phần cuối sách | `cot 1 dong 13 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 581 | phần cuối sách | `cot 1 dong 14 mep trai` | -6,0 | dong mo dau bang chu T hoa / ky hieu nghiang (dem ben khac font thay the) |
| 582 | phần cuối sách | `cot 1 dong 6 mep trai` | -4,0 | dong mo dau bang chu W hoa (dem ben khac font thay the) |
| 582 | phần cuối sách | `cot 1 dong 26 mep trai` | -14,0 | dong mo dau bang dau gach duoi, ham do bo qua net thap nen mep tinh tu chu F |
| 584 | phần cuối sách | `cot 1 dong 58 mep trai` | -5,0 | dong mo dau bang chu so 1 (dem ben cua font goc rong hon) |
