# Bước 2 — Tinh chỉnh quy tắc giữ khối và ngắt trang

Hoàn thành ngày 07/11/2026. Giữ nguyên font, cỡ chữ, bảng màu, kiểu hộp, bìa, hình học trang và các giá trị khoảng cách mặc định. Bộ chuẩn của Bước 1 được giữ nguyên và kiểm tra lại mã băm của cả 76 tệp.

## Kết quả chính

| Bản | Trước, cùng môi trường | Sau | Kết luận |
|---|---:|---:|---|
| Màn hình | 27 trang | 26 trang | Dùng phần trống cuối lời giải đề 01 để mở đáp án đề 02 khi đủ chỗ |
| In hai mặt | 34 trang | 34 trang | Giữ nguyên mở trang bên phải và các trang trắng; bổ sung ngữ cảnh khi Đúng/Sai chuyển trang |
| Đọc tuyến tính | 26 trang | 26 trang | Toàn bộ trang hiển thị giống bản trước từng điểm ảnh ở phép render kiểm tra |

Các tệp chính main.pdf, print.pdf, reading.pdf và nhật ký build tương ứng tại thư mục gói đã được cập nhật. [Bản mới lưu riêng](after/) giữ cả nguồn và kết quả kiểm tra. [Bản trước cùng môi trường](before/) được biên dịch từ nguồn của bộ chuẩn Bước 1 bằng cùng XeLaTeX/Windows với bản sau; đây là đối chứng chính để tách thay đổi do mã khỏi thay đổi do môi trường.

## 1. Những quy tắc đã chỉnh

### Mở phần lời giải kế tiếp có điều kiện

Thêm khóa `solution-openings=adaptive|page`.

- `adaptive` là mặc định cho lời giải màn hình thông thường: từ đề thứ hai, chỉ tiếp tục trên cùng trang khi còn ít nhất khoảng 65% vùng chữ cộng khoảng cách chuyển tiếp. Khi không đủ chỗ, chuyển trang.
- Phần lời giải đầu tiên luôn mở trang riêng. Bản in, bản đọc tuyến tính, chế độ chỉ đáp án và chính sách mở bên phải tiếp tục dùng trang riêng.
- `solution-openings=page` khôi phục cách mở trang riêng của phiên bản trước cho mọi đề.
- Trang chung có đầu trang ghi cả hai số đề/mã đề và chân trang chứa liên kết phân biệt từng đề; không để phần đầu trang chỉ nhận diện đề mới trong khi phía trên còn lời giải đề cũ.

Ở bản mẫu chính, PDF trang 19 (số in 14) nay chứa phần trả lời ngắn còn lại của đề 01 và phần mở đầu đáp án đề 02. Lời giải chi tiết đề 02 nằm ở PDF trang 20. Đây là sử dụng phần trống, không phải nén chữ. [Ảnh trước](evidence/before-main-19.png) · [Ảnh sau](evidence/after-main-19.png).

Đã thử nối tương tự ở bản đọc tuyến tính trong quá trình tinh chỉnh nhưng không chọn: nó khiến phần nhận xét cuối lời giải bị đẩy thành trang đuôi. Chính sách cuối cùng bảo vệ cấu trúc bản đọc này.

### Giữ ngữ cảnh khi lời giải Đúng/Sai chuyển trang

Giữ cách chia từng ý thành hộp như hiện tại, không khóa cứng cả câu:

- Dự trữ chỗ cho phần mở đầu một ý trước khi đặt hộp.
- Khi một ý mới xuất hiện ở trang khác với cuối ý trước, thêm dòng nhỏ `Câu … (tiếp)`.
- Nếu một ý dài tự ngắt qua trang, phần hộp tiếp theo ghi `Câu … (tiếp) · ý …`.
- Đối chiếu theo trang vật lý qua `zref-abspage`, không dựa vào bộ đếm số trang có thể đổi giữa phần đầu và thân sách. Theo dõi cả trang bắt đầu và trang kết thúc ý để tránh lặp nhãn không cần thiết sau một ý dài.
- Cho phép nội dung nhiều đoạn ở cả cú pháp một đối số và ba đối số của `tfitem`.

Kết quả chính: main PDF trang 18 và print PDF trang 22 có nhãn tiếp nối cho câu 2. Các hộp vẫn giữ nền, màu, cỡ chữ và đường viền ban đầu. [Màn hình](evidence/main-18.png) · [Bản in](evidence/print-22.png) · [Ý dài sang nhiều trang](evidence/fixture-04.png).

### Giới hạn mức giữ cứng của khối ngắn

Trong lời giải hai cột, `[short]` không còn giữ cứng khối cao hơn 80% vùng chữ: khối quá dài được thả cho ngắt bình thường. Nội dung vẫn chỉ thực thi một lần. Các khối ngắn hợp lệ tiếp tục được giữ như trước.

Quy tắc này không phá các ràng buộc tác giả chủ động đặt bên trong như `argumentblock`, hình không ngắt hay công thức nguyên khối. Những thành phần đó vẫn phải đặt vừa trang.

### Giữ tiêu đề lời giải với phần mở đầu

Tăng lượng chỗ được dự trữ trước cụm “HƯỚNG DẪN & LỜI GIẢI CHI TIẾT” từ 8 lên 12 dòng cơ sở, để tính cả tiêu đề phần, nhãn câu và dòng mở đầu. Đây là quy tắc quyết định ngắt trang, không tăng khoảng cách hiển thị hay thay cỡ chữ.

## 2. Phạm vi thay đổi nguồn

- `vnthptbook-solutions.code.tex`: chính sách mở phần lời giải, giới hạn giữ khối quá cao và dự trữ đầu mục.
- `vnthptbook-support.code.tex`: nhãn tiếp nối Đúng/Sai, mốc trang đầu/cuối và giải thích nhiều đoạn.
- `vnthptbook-editorial.code.tex`: đầu/chân trang nhận diện hai đề trên trang chung.
- `vnthptbook-config.code.tex`: khóa cấu hình `solution-openings`.
- `README.md`: cách sử dụng và giới hạn của các quy tắc mới.
- `build-standalone.py`: chỉ định UTF-8 khi đọc/ghi để tạo bản một tệp đúng tiếng Việt trên Windows.
- `standalone/vnthptbook.sty`: được tạo lại tự động từ các mô-đun và đã biên dịch đối chiếu.

Không chỉnh dữ liệu đề, nội dung câu hỏi, lời giải mẫu, bảng màu hay các mô-đun nền tảng chữ/lề trang. [Bản so sánh mã với Bước 1](source-changes.diff).

## 3. Kiểm chứng

[validation.json](validation.json) ghi kết quả hiện tại; các báo cáo validation cấp gốc là bằng chứng của đợt kiểm tra cũ, chưa được viết lại như thể toàn bộ bộ kiểm tra phát hành đã chạy lại.

Đã biên dịch ba lượt cho 13 trường hợp:

| Trường hợp | Trang | Liên kết kiểm tra |
|---|---:|---:|
| main | 26 | 157 |
| print | 34 | 103 |
| reading | 26 | 160 |
| main-page | 27 | 160 |
| a4 | 26 | 156 |
| print-a4 | 32 | 103 |
| reading-a4 | 25 | 156 |
| teacher | 30 | 173 |
| keyonly | 21 | 100 |
| pageflow-regression | 10 | 42 |
| accessibility-test | 4 | 21 |
| columns-test | 4 | 31 |
| semantic-test | 6 | 24 |

Các phép kiểm tra đã qua:

- Không có cảnh báo, tràn hộp, thiếu ký tự hoặc thông báo cần chạy lại ở lượt ba của 13 trường hợp.
- Dữ liệu `.vndata` và tập đích câu hỏi/đáp án/lời giải của ba bản chính không đổi so với bản trước cùng môi trường.
- Liên kết nội bộ có đích hợp lệ và vùng bấm nằm trong trang.
- Print: 33/34 trang giống bản trước từng điểm ảnh; chỉ trang 22 thêm nhãn tiếp nối. Số trang và trang trắng không đổi.
- Reading: 26/26 trang giống từng điểm ảnh.
- Main với `solution-openings=page`: 27 trang như trước; chỉ trang 18 khác do thêm nhãn tiếp nối. Đây là kiểm tra khả năng quay về chính sách cũ.
- Các trang bìa, trang mở phần đầu sách, phiếu học tập và các trang đề được bảo vệ; thay đổi ở mục lục và liên kết chỉ phản ánh số trang mới. Thân sổ tay và trang mở phần cuối giống bản trước sau khi đối chiếu theo vị trí mới.
- `columns-test`: nội dung thực thi một lần; chú thích chân trang xuất hiện một lần; các lời giải ngắn S1/S2 giữ phần mở và kết trong cùng trang.
- `semantic-test`: hai dòng mở câu ở cùng trang; bước cuối và kết luận ở cùng trang, sau điểm biên thử nghiệm.
- `pageflow-regression`: 38 đoạn giải thích Đúng/Sai và 44 đoạn bị đánh dấu `[short]` quá dài đều xuất hiện đúng một lần; không tràn; hộp tiếp nối có ngữ cảnh. Đây là fixture mới phục vụ đúng hai rủi ro phân trang này.
- Bản gói một tệp tạo ra main.pdf có hiển thị và dữ liệu giống bản mô-đun.
- Chạy thêm lượt bốn cho main/print/reading và fixture mới: nhãn trong `.aux` và ảnh render mọi trang không đổi so với lượt ba. [Bằng chứng hội tụ](convergence.json).

Đã xem ảnh cuối ở các điểm thay đổi và điểm biên; [tổng quan bản màn hình](evidence/main-all-2.jpg), [bản in](evidence/print-all-2.jpg), [bản đọc](evidence/reading-all-2.jpg). Chưa thử in vật lý hoặc chạy toàn bộ bộ kiểm định PDF/UA/trình đọc màn hình; không suy diễn những kiểm tra đó từ kiểm tra phân trang.

## 4. Trạng thái các mục ở Bước 1

| Mã | Sau Bước 2 |
|---|---|
| R01 | Cải thiện ở bản màn hình: hết trang đuôi lời giải đứng riêng; bản in và bản đọc giữ chính sách riêng nên khoảng trắng tương ứng vẫn còn |
| R02 | Giữ nguyên: chưa quyết định chuyển phần tự luận hoặc biến vùng trắng thành vùng làm bài |
| R03 | Đã bổ sung ngữ cảnh cho cả ngắt giữa ý và ngắt trong ý dài; không khóa cả nhóm thành một khối |
| R04 | Bản màn hình mẫu nay có lời dẫn, công thức rộng và phần tiếp trong cùng trang; luồng cột chưa được thiết kế lại, bản in vẫn giữ điểm ngắt cũ |
| R05 | Giữ nguyên cách phân nhóm đáp án; chưa đổi ma trận hoặc kích thước thẻ |
| C01/C02 | Giữ nguyên độ nhấn hộp và kiểu chữ điều hướng; chưa thực hiện bước đồng bộ mỹ thuật |
| D01 | Giữ nguyên các ngắt trang chủ động của sổ tay |

Không kết luận mọi trang thưa đã được giải quyết. Bước 2 hoàn thiện các quy tắc nền; việc chọn luồng một/hai cột và tinh chỉnh chuyển tiếp theo nội dung vẫn thuộc bước tiếp theo.

## 5. Sử dụng và đối chiếu

Bản mới tại thư mục chính của gói có thể dùng ngay. Nếu muốn giữ mỗi đề lời giải mở trang riêng:

```tex
\vnthptsetup{solution-openings=page}
```

Để trở lại chính sách mới:

```tex
\vnthptsetup{solution-openings=adaptive}
```

Biên dịch ít nhất ba lượt và tiếp tục nếu còn thông báo cần chạy lại. `zref-abspage` đã có trong TeX Live dùng để kiểm tra. Không sửa thư mục `baseline-2026-11-07`; các script `build-cases.py`, `converge.py`, `validate.py` trong thư mục này giữ cách lặp lại phép kiểm tra.
