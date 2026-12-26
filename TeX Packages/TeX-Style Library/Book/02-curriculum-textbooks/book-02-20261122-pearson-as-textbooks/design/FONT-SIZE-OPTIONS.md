# B5 — Cỡ chữ mặc định và tùy chọn

Ngày: 05/11/2026. **Mặc định mới: 11 TeX pt**, giãn dòng thân bài 13,2 pt; Heros cho diễn giải, giữ cấu hình Termes Math cho công thức.

## Vì sao chọn 11 pt

Đây là điểm xuất phát được đề xuất trong B4: tăng độ rõ của diễn giải và chú giải so với 10 pt, trong khi vùng hai cột chưa chịu mức xuống dòng của 12 pt. Bản mẫu đầy đủ tăng từ 9 lên 11 trang. 12 pt cũng có 11 trang trong trích đoạn thử nhưng không đồng nghĩa cùng mật độ; 10,5 pt tiết kiệm hơn với 10 trang nhưng mức cải thiện đọc nhỏ hơn.

Chọn 11 pt không có nghĩa bản dàn trang đã hoàn thiện. Chấp nhận và ghi rõ Underfull ở thẻ context, điểm ngắt Example 3 còn sớm và các vấn đề đặt đầu trang/cảnh báo đã phát hiện ở B4, thay vì thu nhỏ toàn bộ chữ để né chúng. Những việc đó thuộc các bước chỉnh bố cục tiếp theo.

## Dùng gói `.sty`

```latex
\documentclass[10pt,twoside,openany]{book}
\usepackage{pearson-cp1} % mặc định của gói là 11 TeX pt
```

Chọn cỡ khác bằng khóa của gói:

```latex
\usepackage[fontsize=10.5]{pearson-cp1}
% Các giá trị hỗ trợ: 10, 10.5, 11, 12 — không thêm đơn vị pt.
```

Cỡ của lớp nền, ví dụ `book[10pt]`, không thay thế khóa `fontsize` của gói. Điều này giữ mặc định 11 pt ngay cả với nguồn mẫu đang dùng lớp book/10pt. Đã kiểm tra lớp book nền 10/11/12 pt đều nhận đúng cỡ thân bài 11 pt mặc định của gói.

Không dùng `\usepackage[11pt]{pearson-cp1}`: các tên `10pt`/`11pt`/`12pt` là tùy chọn tiện dụng của **lớp đồng hành**, không phải tùy chọn trần của gói. Cách viết tường minh dùng được ở cả hai đường nạp là `fontsize=...`.

## Dùng lớp `.cls`

```latex
\documentclass{pearson-cp1} % mặc định 11 TeX pt
```

Các cách chọn cỡ hợp lệ:

```latex
\documentclass[11pt]{pearson-cp1}
\documentclass[10.5pt]{pearson-cp1}
\documentclass[fontsize=12]{pearson-cp1}
```

Lớp nhận `10pt`, `10.5pt`, `11pt`, `12pt` và chuyển thành khóa `fontsize` tương ứng trước khi nạp gói; không truyền các tên cỡ đó thành khóa không tồn tại. Nếu khai báo nhiều cỡ, tùy chọn đứng sau thắng; nên chỉ chọn một cỡ cho dễ đọc nguồn.

Giá trị ngoài tập hỗ trợ, ví dụ `fontsize=13`, gây thông báo lỗi rõ ràng. Nếu người dùng yêu cầu TeX tiếp tục sau lỗi, gói đặt lại giá trị 11; phép biên dịch dừng khi dùng `-halt-on-error`. Không coi đây là hỗ trợ cỡ 13 pt.

## Thang chữ mặc định

| Cấp chữ | Cỡ TeX pt | Giãn dòng pt |
|---|---:|---:|
| normalsize | 11 | 13,2 |
| small | 9,9 | 12,1 |
| footnotesize | 8,8 | 10,45 |
| Large tương đối | 15,84 | 19,8 |

Các cấp tương đối tăng theo cùng tỷ lệ; các cỡ cố định như tên/số chương và Review được giữ như B4. Toán có khai báo kích thước tương ứng; không có thay đổi sang họ toán sans.

`\cpBodySize` cho biết cỡ thân bài được cấu hình, không có đơn vị. Nó không phải lệnh đổi cỡ trong tài liệu; các lệnh chuẩn như `\small`/`\normalsize` vẫn dùng bình thường.

## Phạm vi tương thích và thời điểm áp dụng

Cỡ được áp dụng ngay trước khi bắt đầu nội dung. Nhờ vậy các độ thụt/chiều rộng tính bằng em trong thiết lập thành phần không tự tăng chỉ vì chuyển cơ chế B4 vào core. Kết quả mặc định đã khớp bản 11 pt của B4 theo từng pixel ở 120 dpi.

Gói giữ các thiết lập không phải cỡ chữ của lớp nền, như glue danh sách/display. Vì vậy cùng cỡ chữ không đồng nghĩa mọi lớp nền khác nhau có bố cục giống hệt. Với cấu hình chuẩn book/10pt của mẫu và lớp `pearson-cp1`, đã xác nhận toàn bộ PDF cùng nội dung giống nhau. Các lớp tài liệu khác chưa được chứng nhận.

Không phụ thuộc `tests/visual/size-comparison.sty` trong mã sản xuất. Công cụ thử B4 được điều chỉnh thứ tự hook để vẫn chọn được một cỡ thử độc lập với mặc định mới; đã kiểm tra lại hồ sơ 10,5 pt.

Kết quả đầy đủ: [hồ sơ B5](validation/B5-2026-11-05/README.md). Chưa kiểm tra bản in vật lý hoặc các trình biên dịch ngoài LuaLaTeX trong bước này.
