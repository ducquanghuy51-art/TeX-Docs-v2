# C1 — Tiêu đề mục

Ngày thực hiện: 05/11/2026. Đóng **Q01** trên các trường hợp đã thử.

## Thiết kế và thay đổi

- Giữ phân cấp màu/chữ B2–B5: số trắng trên ô xanh, tên mục Heros đậm màu chữ chính, cỡ Large. Không thay hệ huy hiệu khác của C2.
- Đo chiều rộng ô số thực tế; phần tên mục nhận phần chiều rộng còn lại sau khe 3 mm. Các dòng tiếp căn dưới tên, kể cả khi tác giả dùng `\\`; ô số căn đỉnh với dòng đầu tên mục.
- Tên mục căn trái, mép phải tự nhiên, tránh giãn trắng và các ngắt từ vụn đã thấy ở mốc A4. Tiêu đề không số dùng toàn chiều rộng.
- Tên mục là một khối không ngắt; số nằm cùng khối đó. Giữ cơ chế chống ngắt của titlesec giữa tiêu đề và phần đầu đoạn sau, kết hợp dự trữ sớm 5 dòng. Không đóng hộp cả phần nội dung dài phía sau.
- Trước mục 6 mm, sau mục 3 mm, khe số–tên 3 mm. Hai vai trò sau có thông số riêng `\cpSectionAfter`, `\cpSectionLabelGap` trong core, không buộc vào phần đệm hộp khác.
- Giữ `\section`, `\section*`, tên ngắn trong ngoặc vuông, bộ đếm, nhãn và tham chiếu; vẫn cung cấp `\cpSectionHeader{<số>}{<tên>}` cho cách gọi trực tiếp. Đồng bộ mô-đun và gói đơn tệp bằng trình dựng hiện có.

## Bộ thử

Kết quả cuối: components **11 trang**, pagination **20 trang**, typography **1 trang**, bộ thử tiêu đề **6 trang**; mẫu chính **11 trang**. Tất cả tài liệu ổn định sau hai lượt xác nhận cuối có dùng lại tham chiếu. Đã xem ảnh màu các tiêu đề ngắn/dài/ngắt chủ động, hai ca sát đáy và trang 2 mẫu chính; đã xem P06 ở bản xám.

`tests/visual/section-headings.tex` thêm ca ngắn, dài ba dòng, không số, ngắt dòng chủ động, số nhiều chữ số 12.10–12.13, tiêu đề có/không số ở sát đáy trang, nhãn và tên ngắn trong mục lục. Đây là nội dung kiểm thử, không sửa nội dung sách.

`check-headings.py` đọc PDF thực: kiểm tra trục trái các dòng, nhóm tiêu đề, trang chứa đoạn đầu và giá trị nhãn/mục lục. Hai ca còn 35/20 mm đều chuyển tiêu đề cùng đoạn đầu sang trang tiếp. Tệp `heading-checks.json` lưu tọa độ và kết quả.

Ảnh đối chiếu Q01: `p06-before.png`, `p06-after.png`, `p06-after-gray.png`. Các ảnh trang đầu/ca cuối trang của bộ thử riêng và trang 2 mẫu chính cũng được kết xuất để xem trực tiếp.

## Giới hạn

Tiêu đề phải ngắn hơn một trang và có chỗ ngắt giữa các từ; không coi một đoạn dài hơn trang hoặc một chuỗi không thể ngắt dài hơn cột là tiêu đề được hỗ trợ. Ca chữ Latin không thay thế kiểm tra mọi hệ chữ. Chưa chạy XeLaTeX/pdfLaTeX hoặc in thật.

Phát hiện bổ sung **S06**: mục lục kiểu `book` mặc định có ô số mục hẹp đối với nhãn 12.10 ở cỡ 11 pt. Bộ thử mới ghi bốn Overfull 2,22195 pt tại các dòng mục lục; nhãn/tham chiếu vẫn đúng. Không đổi định dạng mục lục trong C1 để che cảnh báo này; ghi riêng cho đợt điều hướng/mục lục. Ba tài liệu hồi quy cũ không phát sinh Overfull; vẫn có Underfull context 1024 và hai cảnh báo unicode-math/mathtools đã biết.

Các vấn đề mở chương Q02, Review Q03, trang trống Q04 và S01–S05 tiếp tục theo các bước đã phân công.

## Chạy lại

`python tests/visual/build.py --out validation/C1-2026-11-05 --documents components pagination typography section-headings`

`python validation/C1-2026-11-05/update-sample.py`

`python validation/C1-2026-11-05/check-headings.py`

Xem `build-result.json`, `sample-build.json` cho lượt biên dịch cuối và `heading-checks.json` cho số trang thực tế. `before.pdf` giữ mẫu chính trước C1; các bản B6/A4 không bị cập nhật.
