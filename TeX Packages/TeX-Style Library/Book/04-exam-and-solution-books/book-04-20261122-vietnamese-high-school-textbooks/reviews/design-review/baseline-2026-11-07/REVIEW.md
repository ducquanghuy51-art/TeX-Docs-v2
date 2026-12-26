# Bước 1 — Bản chuẩn và danh sách trang cần xem xét

Ngày lưu: 07/11/2026. Phạm vi: giữ nguyên hình thức thiết kế, chuẩn bị bằng chứng cho việc tinh chỉnh. Chưa sửa gói, nguồn demo hoặc PDF gốc.

## 1. Bộ chuẩn đã lưu

| Bản | Tệp lưu nguyên trạng | Số trang |
|---|---|---:|
| Màn hình | [main.pdf](pdf/main.pdf) | 27 |
| In hai mặt | [print.pdf](pdf/print.pdf) | 34 |
| Đọc tuyến tính | [reading.pdf](pdf/reading.pdf) | 26 |

Ba PDF được sao chép từng byte, không biên dịch lại. SHA-256, dung lượng và thời điểm sửa tệp nguồn được ghi trong [manifest.json](manifest.json); đã kiểm tra mã băm của toàn bộ 76 tệp lưu. Thư mục source giữ các nguồn TeX/STY cấp gốc, công cụ build cấp gốc, tài liệu và các báo cáo validation hiện có, cùng nhật ký build và dữ liệu của ba bản chuẩn. Không coi báo cáo validation cũ là kết quả kiểm tra mới.

Đây là bản chuẩn của PDF đang có, không phải chứng nhận rằng môi trường hiện tại biên dịch ra PDF giống hệt. Nhật ký build cũ có đường dẫn TeX Live trên Linux; chưa chụp môi trường font/TeX, chưa kiểm chứng tái lập trên Windows. Thư mục source không phải bản sao đầy đủ mọi thư mục con của dự án. Các PDF và nguồn được lưu để làm bằng chứng đối chiếu, không ghi đè trong các bước sau.

## 2. Phương pháp và giới hạn

Đã xem tổng quan trực quan toàn bộ 87 trang qua 9 bảng ảnh; xem ảnh lớn các điểm trọng tâm. Đã đối chiếu mã liên quan tới mở trang, giữ khối ngắn, chuyển cột, hộp Đúng/Sai và ngắt trang trong sổ tay. Không thực hiện thay đổi thử nghiệm nên các nguyên nhân ghi là giả thuyết khi chưa có bằng chứng trực tiếp đủ mạnh.

Số trang PDF trong báo cáo đếm từ 1; số in là số nhìn thấy ở chân trang. Dùng số PDF làm định danh ổn định trong bộ chuẩn. Nhận xét thị giác có tính chuyên môn; chưa thay thế in thử và đánh giá khả năng đọc ở kích thước vật lý.

[Danh mục từng trang](PAGE-REGISTER.md) và [CSV](page-inventory.csv) phân loại mọi trang. Chỉ số body_tail_fraction trong [dữ liệu đo](page-inventory.json) là khoảng đuôi tính từ khối văn bản cuối trong vùng loại trừ 60 pt đầu/cuối trang, chuẩn hóa gần đúng; không đo diện tích trắng thực, không nhận diện hình/nét viết tay và không dùng để tự kết luận lỗi. Nó chỉ hỗ trợ sàng lọc.

## 3. Danh sách cần xem xét

Ưu tiên cao: xử lý nguyên nhân trước khi chỉnh khoảng cách toàn cục. Ưu tiên vừa: tinh chỉnh sau khi mạch trang ổn định. Không có mục nào cho phép thay đổi ngôn ngữ thiết kế.

### R01 — Trang cuối lời giải đề 01 quá thưa — ưu tiên cao

- Main: PDF 19, số in 14; print: PDF 23, số in 17; reading: PDF 18, số in 13.
- Quan sát: main chỉ còn câu trả lời ngắn 2–6; reading chỉ còn câu 4–6. Print có cả phần III nhưng vẫn kết thúc sớm. Hiện tượng lặp ở cả ba bản.
- Phân loại: khoảng trắng cần xem xét; đây là đuôi của một luồng lời giải, không phải vùng viết tay được thiết kế.
- Bằng chứng nguồn: editorial dòng 424 bắt đầu lời giải mỗi đề bằng clearpage/cleardoublepage; solutions dòng 174 gọi chính sách này. Việc dồn nội dung từ các trang trước, mật độ hộp và ngắt nhóm cũng có thể tác động; chưa xác định mức đóng góp riêng.
- Bước sau: thử riêng chính sách chuyển đề và mức giữ khối; so sánh trang trước–sau, không tự động nối hai đề hoặc nén chữ.
- Đạt khi: giảm đuôi lời giải rời rạc mà vẫn phân biệt rõ đề và giữ mạch đọc.
- Ảnh: [main 19](evidence/main-p19.png), [print 23](evidence/print-p23.png), [reading 18](evidence/reading-p18.png).

### R02 — Cuối đề 02 chỉ có hai câu tự luận — ưu tiên vừa

- Main: PDF 13, số in 8; print: PDF 16, số in 10; reading: PDF 12, số in 7.
- Quan sát: main và print còn vùng trống lớn dưới hai câu. Reading còn hình và phương án từ câu trước ở đầu trang nên phân bố khác.
- Phân loại: cần quyết định biên tập. Vùng trống có thể hữu ích khi làm bài nhưng chưa được ghi là vùng viết có chức năng; không kết luận đây là lỗi ngắt trang.
- Nguồn: main dòng 186–209 có phần tự luận và kết thúc đề, ngay sau đó mở phần mới. Cần đối chiếu lượng nội dung và quy tắc giữ phần mở đầu.
- Bước sau: thử bố trí phần B cùng trang trước nếu đủ chỗ; nếu chủ ý chừa làm bài thì xác lập vai trò này rõ ràng. Không thêm dòng kẻ trong Bước 1.
- Ảnh: [main 13](evidence/main-p13.png), [reading 12](evidence/reading-p12.png).

### R03 — Một ý Đúng/Sai bị chuyển sang đầu trang kế — ưu tiên cao

- Main: PDF 17–18, số in 12–13; print: PDF 21–22, số in 15–16. Reading PDF 16–17 là đối chứng: nhóm ngắt ở ranh giới câu khác.
- Quan sát: main PDF 17 kết thúc ở ý c của câu 2, PDF 18 bắt đầu bằng ý d mà chưa lặp nhãn câu; print PDF 22 bắt đầu từ ý c của câu 2.
- Tác động: người đọc phải quay trang trước để biết ý đang thuộc câu nào. Không phải hộp bị vỡ hoặc thiếu nội dung.
- Nguồn: support dòng 10–16 dựng từng ý thành hộp độc lập; nhóm tfsol không cung cấp tiêu đề tiếp nối. Chưa thử giải pháp giữ một nhóm ý hoặc nhãn tiếp nối.
- Bước sau: thử giữ nhóm nhỏ khi đủ chỗ; với nhóm dài, ưu tiên điểm ngắt hợp lý và dấu hiệu tiếp nối. Không giữ nguyên cả nhóm bằng mọi giá.
- Ảnh: [main 17](evidence/main-p17.png), [main 18](evidence/main-p18.png).

### R04 — Nhịp chuyển hai cột / công thức rộng / phần tự luận — ưu tiên cao

- Main: PDF 20–21, số in 15–16; print: PDF 25–26, số in 19–20. Reading PDF 19–20 là đối chứng một cột.
- Quan sát: main đưa công thức rộng xuống gần cuối trang 20, lời dẫn tiếp tục sang trang 21. Print chuyển chính công thức này lên đầu trang 26. Trên trang tiếp theo có hai vùng hai cột, ngăn bởi tiêu đề phần B toàn chiều ngang; nhãn câu 6 và phần chứng minh đi qua cột nên cần đánh giá mạch đọc.
- Điều chỉnh nhận định trước: đây không đơn thuần là “cột không cân”. Có cả lượng nội dung ngắn, đổi luồng cột và ngắt trang giữa lời dẫn/công thức/đoạn tiếp.
- Nguồn: solutions dòng 115–144 đo và giữ khối ngắn, đóng/mở multicols quanh wideformula; dòng 303–320 đóng/mở cột tại phần mới. Main dòng 165–170 chủ động dùng solution[flow] và wideformula; dòng 190–205 dùng argumentblock cho tự luận.
- Bước sau: tách thử từng yếu tố: chuyển công thức rộng, mức giữ khối ngắn, chính sách tiêu đề toàn chiều ngang. Chưa kết luận macro nào sai.
- Đạt khi: người đọc theo được lời dẫn → công thức → kết luận và nhận ra câu nào tiếp tục qua cột.
- Ảnh: [main 20](evidence/main-p20.png), [main 21](evidence/main-p21.png), [print 25](evidence/print-p25.png), [print 26](evidence/print-p26.png).

### R05 — Nhóm đáp án trả lời ngắn nằm riêng đầu trang kế — ưu tiên vừa

- Main: PDF 15–16, số in 10–11; print: PDF 19–20, số in 13–14; reading: PDF 14–15, số in 9–10.
- Quan sát: main/print để nhóm I–II ở trang đầu, nhóm III xuất hiện đầu trang sau trước phần lời giải. Reading dùng danh sách dọc nên dòng đáp án tiếp tục qua trang, không áp dụng yêu cầu “toàn bộ đáp án phải cùng một trang”.
- Phân loại: ứng viên cải thiện nhịp và tra cứu, chưa phải lỗi. Giữ nhóm III trọn khối có thể là lựa chọn hợp lý.
- Nguồn: solutions dòng 285–295 dự trữ chỗ cho nhóm đáp án nhỏ; tiêu đề, ma trận và đáp án cùng chia sẻ chiều cao trang.
- Bước sau: kiểm tra ưu tiên phân bố giữa ma trận và bảng đáp án; không giảm cỡ chữ để ép vừa trang.
- Ảnh: [main 15](evidence/main-p15.png), [tổng quan trang 16](evidence/main-overview-2.jpg).

### C01 — Độ nhấn hộp Đúng/Sai mạnh hơn họ thành phần hỗ trợ — ưu tiên vừa

- Main PDF 17–18 so với PDF 25; reading PDF 16–17 so với PDF 24; print PDF 21–22 so với PDF 31.
- Quan sát: nhãn xanh/đỏ nền đặc lặp dày, kèm hộp có viền; Hướng dẫn/Nhận xét là khối chữ mở, Lưu ý dùng vạch bên và nền nhẹ, Mẹo máy tính dùng nền nhẹ. Không cần làm tất cả giống nhau, nhưng mức nổi của Đúng/Sai đang vượt phần còn lại.
- Nguồn: support dòng 2–16 quy định màu trạng thái và nhãn; dòng 33–56 quy định bốn vai trò hỗ trợ.
- Bước sau: làm hai mẫu cùng hình thức hiện tại, chỉ khác độ mạnh nền/nhãn/nét; giữ chữ ĐÚNG/SAI và khả năng đọc đơn sắc.
- Ảnh: [main 18](evidence/main-p18.png), [main 25](evidence/main-p25.png).

### C02 — Chữ điều hướng và thông tin phụ cần kiểm chứng kích thước thật — ưu tiên thấp

- Trang đối chứng: main PDF 4 và 7–9, 12–13, 15–21; reading PDF 4, 7–12, 14–20. Đây là tập trang đại diện, không kết luận tất cả có lỗi.
- Quan sát: ở chế độ vừa cả trang, liên kết chân trang và thông tin phụ có trọng lượng nhỏ so với nhãn câu/tiêu đề. Print chủ động không giữ cùng bộ liên kết chân trang như bản màn hình nên không ép giống nhau.
- Phân loại: rủi ro cần kiểm chứng, chưa xác nhận chữ dưới ngưỡng đọc hoặc không đạt tiêu chuẩn tương phản.
- Bước sau: xem/in ở 100%, sau đó mới cân nhắc tăng độ đậm/màu/khoảng cách. Giữ cấu trúc điều hướng hiện tại.

### D01 — Trang sổ tay thưa do nguồn demo ngắt trang chủ động — chỉ theo dõi

- Main PDF 23–26; print PDF 29–32; reading PDF 22–25.
- Quan sát: các chủ đề mở trang riêng; Typography và Phân cấp nội dung hỗ trợ kết thúc khá sớm.
- Nguyên nhân trực tiếp xác nhận: main dòng 236, 254, 262 có clearpage trước các chủ đề.
- Phân loại: quyết định trình bày của demo, không quy lỗi cho bộ phân trang. Chỉ sửa nếu quyết định đổi cách tổ chức sổ tay; không dùng để biện minh giảm khoảng cách toàn gói.
- Ảnh: [main 24](evidence/main-p24.png), [main 25](evidence/main-p25.png).

## 4. Khoảng trắng cần bảo vệ

- Bìa trước/sau, trang tên sách và thông tin xuất bản: bố cục biên tập riêng, không đánh giá theo mật độ trang đề.
- Trang mở phần: main PDF 6, 14, 22; print PDF 7, 17, 27; reading PDF 6, 13, 21. Giữ nhịp nghỉ và hình thức hiện tại.
- Phiếu trả lời/tự đánh giá: main PDF 10–11, print PDF 12–13. Vùng viết và khoảng phân chia có chức năng; reading cố ý bỏ các phiếu này.
- Print PDF 2, 8, 14, 18, 24, 28, 33 là trang trắng. Các trang 2/8/14/18/24/28 phù hợp chính sách mở bên phải; trang 33 phục vụ đặt bìa sau bên trái. Đối chiếu options dòng 23–26, editorial dòng 253 và 423–426. Không xóa theo phép đo độ trống.
- Trang hướng dẫn main/reading PDF 5 và print PDF 6: văn bản ngắn trước trang mở phần; giữ làm đối chứng, không ưu tiên lấp đầy.

## 5. Tập trang bắt buộc đối chiếu ở bước sau

| Nhóm | Main PDF | Print PDF | Reading PDF |
|---|---|---|---|
| Bìa, mục lục, trang mở phần | 1, 4, 6 | 1, 5, 7–8 | 1, 4, 6 |
| Đề và lựa chọn | 7–9, 12–13 | 9–11, 15–16 | 7–12 |
| Phiếu học tập | 10–11 | 12–13 | Không có theo thiết kế |
| Đáp án → lời giải | 15–16 | 19–20 | 14–15 |
| Đúng/Sai và đuôi lời giải | 17–19 | 21–24 | 16–18 |
| Hai cột, công thức rộng, tự luận | 20–21 | 25–26 | 19–20, một cột |
| Họ thành phần hỗ trợ | 24–26 | 30–32 | 23–25 |

## 6. Kết luận của Bước 1

Có 8 mục theo dõi: 3 ưu tiên cao (R01, R03, R04), 3 ưu tiên vừa (R02, R05, C01), 1 ưu tiên thấp cần thử đọc/in (C02), 1 quyết định demo cần giữ riêng (D01). Đây là nhóm vấn đề, không phải số trang lỗi.

Ưu tiên Bước 2 là kiểm nghiệm nguyên nhân của R01/R03/R04, từng thay đổi một. Chưa thay font, bảng màu, cấu trúc bìa, cỡ chữ hoặc khoảng cách mặc định. Chưa tuyên bố đã sửa bất kỳ vấn đề nào.
