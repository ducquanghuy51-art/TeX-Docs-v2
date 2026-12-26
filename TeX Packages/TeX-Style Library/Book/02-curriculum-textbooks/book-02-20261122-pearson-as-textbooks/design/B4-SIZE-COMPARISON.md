# B4 — So sánh cỡ chữ 10,5 / 11 / 12 pt

Ngày: 05/11/2026. **Đã hoàn thành phép so sánh; chưa chọn cỡ mặc định B5.** Gói, các mô-đun, `sample.tex` và `sample.pdf` hiện tại giữ nguyên trạng thái B3.

## 1. Phương pháp

Ba bản cùng dùng nguyên bộ nội dung A3: components chứa toàn bộ mẫu thật; pagination chứa các ca P01–P09; typography kiểm tra họ chữ và công thức. Không rút đề, lời giải hoặc Summary. Tổng cộng tạo 9 PDF: 3 tài liệu cho mỗi cỡ.

Lớp thử riêng `tests/visual/size-comparison.sty` được nạp sau gói, chỉ ở các driver so sánh. Cỡ thân bài là **đúng 10,5 / 11 / 12 TeX pt**, không lấy tùy chọn `11pt` của lớp book làm giá trị chính xác 11 pt. Một TeX pt bằng 1/72,27 inch; cỡ đo trong PDF dùng đơn vị 1/72 inch nên lần lượt xấp xỉ 10,4608 / 10,9589 / 11,9552 PDF pt. Đã đo và xác nhận từ chữ REGULAR trong từng PDF typography.

Các cấp cỡ tương đối và giãn dòng được tăng tuyến tính từ thang book/10pt hiện tại. Cỡ toán được khai báo theo cỡ chữ tương ứng, chỉ số/chỉ số kép dùng tỷ lệ 0,7/0,5 trong phép thử. Các cỡ đặt tường minh bằng `\fontsize` như tên/số chương và tiêu đề Review giữ nguyên. Khoảng cách danh sách/display, khổ, lề, kích thước hộp, tỷ lệ cột và nội dung đều giữ nguyên. Đây là phép thử có kiểm soát, không phải ba tùy chọn lớp book nguyên bản vốn thay nhiều thông số cùng lúc.

| Thành phần | 10,5 pt | 11 pt | 12 pt |
|---|---:|---:|---:|
| Thân bài | 10,5 | 11 | 12 |
| Giãn dòng thân bài | 12,6 | 13,2 | 14,4 |
| `small` | 9,45 | 9,9 | 10,8 |
| `footnotesize` | 8,4 | 8,8 | 9,6 |
| `Large` tương đối | 15,12 | 15,84 | 17,28 |

Đã xác nhận toàn bộ 9 tài liệu có cùng khổ 195 × 265 mm, vùng chữ, lề chẵn/lẻ và thông số đầu/chân trang từ nhật ký geometry. Không thay các thông số đó để giúp một cỡ riêng vừa trang.

## 2. Kết quả định lượng

| Chỉ tiêu | 10,5 pt | 11 pt | 12 pt |
|---|---:|---:|---:|
| Components — nội dung mẫu đầy đủ | **10 trang** | **11 trang** | **11 trang** |
| So với mẫu B3 10 pt, 9 trang | +1 (+11,1%) | +2 (+22,2%) | +2 (+22,2%) |
| Pagination — tài liệu stress | 20 trang | 20 trang | 20 trang |
| Typography | 1 trang | 1 trang | 1 trang |
| Overfull ở components / pagination | 0 / 0 | 0 / 0 | 0 / 0 |
| Underfull ở components / pagination | 0 / 0 | 1 / 1 | 0 / 0 |
| Thiếu ký tự / cảnh báo font | 0 / 0 | 0 / 0 | 0 / 0 |
| Đoạn diễn giải chung ở trang 2 | 4 dòng | 4 dòng | 4 dòng |

Tất cả 9 tài liệu ổn định tham chiếu sau 3 lượt LuaLaTeX. Hai cảnh báo nền unicode-math/mathtools mỗi tài liệu vẫn có như trước. Typography không có Overfull/Underfull ở cả ba cỡ.

Cảnh báo Underfull ở 11 pt là cùng đoạn context về engineers/physicists trong thẻ mở chương, lặp lại ở hai tài liệu; không phải hai vấn đề nội dung độc lập. Badness 1024 phản ánh dòng chữ giãn thưa. Không có cảnh báo tràn công thức trong bộ thử; điều này không bảo đảm mọi công thức ngoài bộ thử đều vừa.

**11 và 12 pt bằng số trang không có nghĩa cùng mật độ.** Ngắt trang và các khối giữ nguyên tạo các bước nhảy không tuyến tính. Ví dụ 11 pt tách Example 3 qua trang, còn 12 pt đẩy trọn ví dụ sang trang sau. Số trang của trích đoạn mẫu cũng không thể ngoại suy trực tiếp thành tỷ lệ tăng của một cuốn sách đầy đủ.

## 3. Cách xuống dòng và phân trang

Đoạn bắt đầu “You can find solutions to the equation…” vẫn có 4 dòng, nhưng điểm kết thúc dòng đầu lần lượt là:

- **10,5:** “… system to include √−1.”
- **11:** “… system to include”
- **12:** “… number system to”

Do đó không thể dùng riêng số dòng để kết luận bố cục không đổi. Chi tiết từng dòng nằm trong `comparison.json`.

| Nội dung | 10,5 pt | 11 pt | 12 pt |
|---|---|---|---|
| Example 3 | Trang 4, nguyên ví dụ | Bắt đầu trang 4, continued trang 5 | Trang 5, nguyên ví dụ |
| Example 4 | Trang 5 | Trang 5 | Trang 5 |
| Exercise 1B | Bắt đầu trang 5 | Bắt đầu trang 6 | Bắt đầu trang 6 |
| Example 5 | Trang 6 | Trang 7 | Trang 7 |
| Example 6 | Trang 7 | Trang 7 | Trang 7 |
| Mixed exercise | Bắt đầu trang 8 | Bắt đầu trang 9 | Bắt đầu trang 9 |
| Summary ngắn | Trang 9, nguyên khối | Trang 10, nguyên khối | Trang 10, nguyên khối |
| Review | Trang 10 | Trang 11 | Trang 11 |

Trong tài liệu stress, cả ba cỡ đều giữ được ca P01 chuyển ví dụ nguyên khối, P04 chuyển Summary nguyên khối và P05 đủ 35 mục liên tục. Các ví dụ dài có nhãn continued, tham chiếu cuối vẫn là 1.1, 2.1, 3.1. Khoảng trắng lớn của stress là có chủ đích, không dùng để đánh giá mức tiết kiệm giấy.

## 4. Đánh giá khả năng đọc trên PDF

Đã xem ảnh tổng quan màu toàn bộ 95 trang của 9 PDF, ảnh xám của ba components và ảnh chữ/công thức đặt cạnh nhau ở **cùng tỷ lệ 144 dpi**. Các trang toàn bộ được kết xuất 120 dpi để kiểm tra bố cục. Ảnh đặt cạnh nhau không phóng lớn riêng bản chữ nhỏ. **Chưa có bản in vật lý**; đánh giá dưới đây là quan sát thiết kế trên PDF.

| Cỡ | Điểm mạnh | Đánh đổi |
|---|---|---|
| **10,5 pt** | Gần mật độ hiện tại nhất; tăng nhẹ độ rõ; ít tăng trang nhất trong mẫu | Chú giải còn ở khoảng 8,4 pt; mức cải thiện đọc lâu khá nhỏ; Summary vẫn tạo trang thưa |
| **11 pt** | Cân bằng kích thước diễn giải và khả năng bố trí hai cột; phù hợp làm điểm xuất phát cho B5 theo kế hoạch | Mẫu tăng lên 11 trang; Example 3 bị chia sau hàng giải đầu; thẻ context giãn chữ thưa; chưa phải bản dàn trang hoàn thiện |
| **12 pt** | Văn bản và công thức rõ nhất trong so sánh cùng tỷ lệ; chú giải khoảng 9,6 pt dễ đọc hơn | Các vùng hẹp như thẻ mở chương và Review có nhiều dòng/ngắt từ hơn; cần thiết kế lại bố cục để đọc liền mạch, không chỉ tăng chữ |

Kết luận tạm thời: **giữ 11 pt làm ứng viên xuất phát cho B5, không coi nó đã thắng chỉ bằng số trang.** 12 pt là ứng viên hợp lý nếu ưu tiên khả năng đọc và chấp nhận chỉnh bố cục mạnh hơn. 10,5 pt phù hợp nếu mật độ là ràng buộc cao. Chưa có lý do để ép các bản về 9 trang bằng cách rút nội dung hoặc thu nhỏ chú giải riêng lẻ.

Nếu B5 dùng cơ chế thay cỡ khác lớp thử này, cần kiểm tra lại các số đo liên quan; đặc biệt không tự coi tùy chọn book/11pt là giống hoàn toàn hồ sơ 11 TeX pt ở đây.

## 5. Các điểm cần xử lý khi chọn cỡ mới

| ID thử | Hiện tượng | Bằng chứng | Bước liên quan |
|---|---|---|---|
| S01 | 11 pt có context mở chương giãn chữ thưa | Components 1; pagination 17; nhật ký Underfull | B5 đánh đổi cỡ; D1/D3 bố trí thẻ |
| S02 | Đầu trang Mixed exercise mang “Summary of key points” khi Summary chuyển sang trang sau | Components 9 ở 11/12 pt, trong khi Summary nằm trang 10 | E7: đặt marks theo nội dung thực được chuyển trang |
| S03 | Example 3 ở 11 pt chỉ giữ đề và một hàng giải đầu ở cuối trang, phần chính sang trang sau | Components 4–5, 11 pt | C9: kiểm tra mức “phần đầu lời giải đủ ý”, không chỉ một hàng bất kỳ |
| S04 | Watch out của Example 1 chuyển sang đầu trang sau ở 11/12 pt | Components 2–3 | C4: quan hệ và độ gần giữa cảnh báo với nội dung |

Đây là phát hiện từ các bản thử, chưa phải thay đổi được áp dụng vào cấu hình sản xuất. Các vấn đề nền Q01–Q04 vẫn được giữ; Q05 đã xử lý ở B2 không bị đảo ngược.

## 6. Tệp bàn giao và chạy lại

- [Bản 10,5 pt](validation/B4-2026-11-05/10p5/components/components.pdf)
- [Bản 11 pt](validation/B4-2026-11-05/11/components/components.pdf)
- [Bản 12 pt](validation/B4-2026-11-05/12/components/components.pdf)
- [Ảnh so sánh chữ ở cùng tỷ lệ](validation/B4-2026-11-05/reading-comparison.png)
- [Số đo đầy đủ](validation/B4-2026-11-05/comparison.json)
- [Nhật ký biên dịch và mã băm đầu vào](validation/B4-2026-11-05/build-result.json)

Từ gốc dự án:

```powershell
python tests/visual/compare-sizes.py
python tests/visual/analyze-sizes.py
```

Các driver và lớp đổi cỡ chỉ nằm trong vùng thử. Không nạp `size-comparison.sty` vào mẫu chính như một triển khai B5 tạm thời. Đã xác nhận mã băm của toàn bộ đầu vào sản xuất và tài liệu thử không đổi trong quá trình biên dịch/so sánh; chỉ thêm công cụ và các đầu ra B4. PDF mẫu chính vẫn là bản B3 10 pt, 9 trang.
