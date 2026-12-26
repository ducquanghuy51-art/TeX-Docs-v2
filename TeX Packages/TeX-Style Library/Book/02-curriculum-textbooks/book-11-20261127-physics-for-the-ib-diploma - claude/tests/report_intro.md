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

