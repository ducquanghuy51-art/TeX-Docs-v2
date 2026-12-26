# Pearson CP1 — Đánh giá và định hướng thẩm mỹ

Ngày: 05/11/2026. Phạm vi: thiết kế trang sách từ `pearson-cp1.sty`, không phải giao diện của trình soạn thảo hoặc trang web. Đã xét phiên bản sau khi cải thiện ngắt Example và Summary.

## Kết luận thiết kế

Mẫu hiện tại có hệ thống và dễ nhận diện nhưng chưa chuyển tải đầy đủ chất biên tập của nguyên mẫu. Khác biệt quan trọng nhất không phải độ giống của từng chiếc nhãn: đó là cách điều khiển sự chú ý. Nguyên mẫu để chữ, công thức và nội dung dẫn mắt; bản hiện tại trao nhiều trọng lượng thị giác cho nền màu, viền và hộp lồng nhau.

Đề xuất chính: **biên tập toán học hiện đại**. Giữ sự rõ ràng và nhận diện xanh của Pearson; xây dựng bản sắc bằng tỷ lệ chữ, nhịp điệu, lưới căn chỉnh và biểu thức toán học. Mục tiêu là đọc lâu dễ chịu, giải thích rõ, có điểm nhấn nghệ thuật đúng chỗ. Không thêm trang trí vào mọi trang.

## Cơ sở và giới hạn

- Mã: `pearson-cp1.sty`, đặc biệt các phần font, palette, chapter opener, callout, worked example, summary và review.
- Bản hiện tại: `sample.pdf`, 9 trang. Các bảng nguồn dùng ảnh đã kết xuất từ bản mẫu này.
- Nguyên mẫu: `Pearson-Edexcel-AS-and-A-level-Further-Mathematics-Core-Pure-Mathematics-Book-1AS-Textbook.pdf`, tệp trích đoạn 13 trang. Đối chiếu chủ yếu trang sách 1, 2, 3 và phần hướng dẫn cấu trúc sách. Không suy rộng thành kết luận đã kiểm tra toàn bộ sách.
- Hai bảng nguồn trên canvas dùng ảnh trang thật; ba bảng đề xuất là bản dựng HTML có thể chỉnh sửa. Chúng không phải bản kết xuất LaTeX và không chứng minh khả năng phân trang tự động.
- Trang đề xuất chủ động rút gọn nội dung để thể hiện phân cấp. Objectives gộp một số mục; Prior knowledge chỉ dùng hai câu; bài học chỉ minh họa một ví dụ; Summary dùng phần bài tập chọn lọc. Không dùng số trang của các bản dựng để ước lượng số trang của sách hoàn chỉnh.
- Kiểm tra canvas bằng công cụ `check`: 5 artboard, 0 lỗi cấu trúc. Chưa kết xuất hoặc kiểm tra trực quan canvas mới trong trình duyệt. Độ đẹp cuối cùng, việc tải font và xuất PDF vẫn cần đánh giá ở vòng triển khai.

## Đối chiếu theo các trục thiết kế

| Trục | Nguyên mẫu quan sát được | Mẫu hiện tại | Hướng cải thiện |
|---|---|---|---|
| Nhận diện | Xanh thiên cyan/teal, dải đầu trang lớn, các nhãn bo tròn | Xanh dương đậm, đầu trang chữ nhỏ, nhãn chữ nhật | Xác định rõ mục tiêu: phục dựng sát hoặc phát triển độc lập; tránh pha hai hệ vô thức |
| Phân cấp | Tên mục đi cùng dải nền; ví dụ có điểm neo gọn | Tiêu đề, nền xanh ví dụ, nền trắng lời giải, nền vàng chú giải cùng xuất hiện | Dành tương phản mạnh cho tiêu đề và công thức quan trọng; giảm lớp bao quanh |
| Ngữ nghĩa màu | Links xanh nhạt; Notation/Watch out hồng; giải thích vàng nhạt | Nhiều chức năng phụ cùng vàng kem và nhãn cam | Hai họ màu chính, kết hợp nhãn chữ rõ; không chỉ dựa vào màu để phân biệt |
| Chữ | Văn bản diễn giải nhìn thiên sans; phần toán có hình thức riêng | Thân bài Termes, tiêu đề Heros, chú giải sans nhỏ | Dùng Heros cho diễn giải và điều hướng; giữ Termes Math cho toán; kiểm tra lại mật độ |
| Ví dụ | Chú giải nằm sát các dòng tương ứng; vùng toán tương đối nhẹ | Lời giải nằm trong nhiều lớp nền, có đường nối dài | Một vùng toán sạch, cột giải thích ổn định; nối khi vị trí chưa đủ biểu thị |
| Mở chương | Ảnh người đạp xe gắn trực tiếp với đoạn giới thiệu dòng khí | Nền đường uốn lượn mang tính trang trí | Hình có nội dung hoặc nghệ thuật chữ gắn với khái niệm chương |
| Nhịp trang | Không đủ nguồn để kết luận toàn bộ sách | Ngắt Example/Summary đã cải thiện; còn nhiều khoảng cách cố định | Thử bằng bộ trang có mật độ khác nhau, không chỉ một trang đẹp |

Màu xanh phẳng phổ biến trong ảnh trang nguyên mẫu được lấy mẫu ở RGB `#0091B0`. Đây là giá trị từ tệp ảnh tham chiếu, không phải thông số thương hiệu hay màu mực in đã được xác minh. Xanh hiện tại trong mã là `#0072BC`. Vì vậy, nếu mục tiêu là giống Pearson, sai khác sắc xanh là có thật. Tuy nhiên, đổi riêng màu này không khôi phục được cấu trúc biên tập của bản gốc.

## Những điểm nên giữ

1. Khổ 195 × 265 mm có tỷ lệ phù hợp sách học toán. Chưa có lý do thiết kế đủ mạnh để đổi khổ.
2. Hệ thuật ngữ Example, Exercise, Summary và các thành phần hỗ trợ đã rõ.
3. Mô hình lời giải đi cùng lý do từng bước có giá trị sư phạm; cần giữ quan hệ này.
4. Bộ Heros/Termes Math hiện có cho phép triển khai mà không phải phụ thuộc một bộ font thương mại mới.
5. Những cải thiện ngắt trang vừa thực hiện cần được giữ và kiểm tra hồi quy sau mỗi thay đổi về chữ hoặc khoảng cách.

## Vấn đề thẩm mỹ cần xử lý tận gốc

### 1. Trọng lượng thị giác chưa đúng thứ tự

Trong nhiều ví dụ, nhãn xanh, đường xanh, nền xanh, khối trắng, hộp vàng và đường cam đều khá dễ thấy. Hệ này làm việc nhận diện nhanh hơn nhưng khiến mắt phải xử lý nhiều dấu hiệu đồng thời. Thứ tự mong muốn là: tên mục → đề bài → chuỗi toán → lời giải thích → điều hướng. Mỗi lớp đồ họa phải chứng minh rằng nó giúp thứ tự đó.

Giải pháp: phần lớn trang là trắng; nền xanh nhẹ dành cho kiến thức cốt lõi hoặc liên hệ; nền vàng chỉ dành cho diễn giải. Tên ví dụ có thể là chữ xanh đủ lớn thay vì một thẻ đặc. Giảm viền bao quanh thành phần đã rõ bằng khoảng cách.

### 2. Màu dùng tốt cho trang trí chưa chắc tốt cho chữ

Cam `#F39200` với chữ trắng có tương phản RGB danh nghĩa khoảng 2,35:1. Nó thích hợp làm tín hiệu nhỏ hơn là nền cho nhãn chữ nhỏ. Thiết kế mới dùng chữ tối trên vàng nhạt; màu xanh đậm được dùng cho thông tin có chữ. Các tỷ lệ trên màn hình không thay thế bản in thử hoặc phép đo màu in.

### 3. Chữ chưa được tổ chức như một hệ biên tập

Cần chốt ba vai trò: diễn giải, công thức, điều hướng. Đề xuất Heros cho hai vai trò văn bản; Termes Math cho toán. Điều này không có nghĩa thay cả sách thành một kiểu chữ: công thức cần giữ bộ chữ toán với đầy đủ ký hiệu và khoảng cách chuẩn của TeX.

Trong canvas, thân bài đề xuất là 16 CSS px, tương đương 12 pt theo tỷ lệ 96 px/in; đây là hướng ưu tiên khả năng đọc. Mẫu hiện tại dùng thân bài 10 pt. Tăng chữ sẽ giảm lượng nội dung trên mỗi trang. Nếu cần giữ gần mật độ cũ, phải thử riêng phiên bản 10,5–11 pt trên bản in; không thể hứa đồng thời tăng chữ, tăng khoảng trắng và giữ số trang.

### 4. Nghệ thuật chưa có quan hệ đủ chặt với toán

Nền dòng chảy hiện tại có thể dùng cho nhiều chủ đề, nên chưa tạo bản sắc riêng cho chương số phức. Bốn ô gradient ở Review cũng không truyền tải chủ đề cụ thể.

Hướng đề xuất dùng `z = a + bi` như một cấu trúc thị giác lớn ở trang mở chương: phần thực và phần ảo được phân biệt bằng trọng lượng và sắc màu, nhưng vẫn đọc như một biểu thức. Ở các chương khác, chọn một ý tưởng tương ứng: cấu trúc ô của ma trận, nhịp của dãy, hoặc ký hiệu vector. Không lặp cùng một công thức như họa tiết trang trí khắp sách.

Một hướng hợp lệ khác là ảnh ứng dụng như nguyên mẫu, với ảnh được lựa chọn riêng cho từng chương và cắt đúng tỷ lệ. Canvas hiện chọn hướng nghệ thuật chữ để tạo bản sắc nhất quán và không phụ thuộc ảnh chưa có.

## Ba lựa chọn chiến lược

| Phương án | Giá trị | Đánh đổi |
|---|---|---|
| A. Phục dựng Pearson | Gần nguyên mẫu nhất: teal, dải đầu trang, hệ nhãn, ảnh ứng dụng | Ít bản sắc riêng; cần phục dựng và kiểm tra các chi tiết nguồn một cách chính xác |
| B. Biên tập toán học hiện đại — đề xuất | Giữ tinh thần sư phạm; nhẹ hơn, nhất quán hơn; dùng typography làm nghệ thuật | Cần chấp nhận thay đổi mật độ và thiết kế lại một số thành phần |
| C. Sách toán cổ điển có chú giải | Thân serif, màu rất tiết chế, công thức làm trung tâm | Phù hợp sách chuyên khảo hơn; xa không khí giáo khoa Pearson |

Canvas minh họa B. Không xem A hoặc C là phương án kém hơn trong mọi hoàn cảnh: A đúng khi độ giống là tiêu chí số một; C đúng khi đối tượng chuyển sang độc giả chuyên sâu.

## Hệ thiết kế đề xuất cho B

- Nền trắng `#FFFFFF`; chữ chính `#1B2C32`; chữ phụ `#34525C`.
- Xanh cấu trúc `#006B80`, phát triển theo họ teal của nguồn và đậm hơn cho chữ; nền xanh `#EDF5F7`.
- Giải thích dùng nền `#FFF4DC`, chữ `#60430D`; cảnh báo có nhãn chữ rõ, không chỉ một đổi màu.
- Không gradient, bóng đổ hay nhiều mức bo góc. Góc vuông làm mặc định của vùng biên tập.
- Một cấp khoảng cách nhỏ cho các bước giải, một cấp cho các đoạn, một cấp lớn cho chuyển đơn vị nội dung. Khi triển khai, quy về các biến kích thước tập trung thay vì số rải rác.
- Giữ lề trong lớn hơn lề ngoài. Tăng lề trong chỉ sau khi biết số trang và cách đóng sách.
- Trang mở chương có một điểm nhấn lớn. Trang học thường tiết chế để không cạnh tranh với nội dung.

## Chuyển sang LaTeX

| Vùng mã | Thay đổi cụ thể | Điều kiện đạt |
|---|---|---|
| `cp-core` | Tập trung màu, vai trò chữ, khoảng cách, độ dày nét; chọn phương án diễn giải sans | Toàn bộ thành phần kế thừa cùng một hệ; công thức giữ bộ font toán |
| `cp-badges` | Tách nhãn cấu trúc, nhãn phụ và huy hiệu bài tập; giảm nền đặc ở nhãn phụ | Thấy được ưu tiên mà không cần đọc hết nhãn |
| `cp-chapter` | Bố cục theo các vùng có đo chiều cao; nghệ thuật chữ hoặc ảnh theo tỷ lệ | Tiêu đề dài và Objectives dài không va chạm; ảnh không méo |
| `cp-boxes` | Links/KeyPoint có nền nhẹ; cảnh báo dùng nhãn và khoảng cách; giảm cùng một kiểu pill | Nhận ra vai trò bằng chữ và cấu trúc cả khi in xám |
| `cp-example` | Giữ ngắt trang mới; bỏ một lớp bao; chú giải theo từng bước; tùy chọn đường nối | Đường nối không cắt chữ; lời giải và lý do vẫn gắn chính xác |
| `cp-exercise` | Chuẩn hóa hàng, lề số câu, phần a/b, chỗ điểm số; cột theo độ dài bài | Câu dài và ma trận không bị ép vào cột quá hẹp |
| `cp-review` | Bỏ dải gradient; nhấn bằng chữ và cấu trúc; giữ Summary vừa trang nguyên khối | Không tách nhãn khỏi nội dung; phần tiếp tục rõ |
| `cp-pagestyle` | Đầu trang gọn và chính xác theo loại nội dung; số trang ổn định | Nội dung Summary/Review không mang đầu mục cũ gây hiểu nhầm |

Ưu tiên thực hiện: (1) hệ chữ và màu, (2) trang học và ví dụ, (3) mở chương, (4) bài tập và ôn tập, (5) kiểm tra toàn bộ mẫu. Chữ thay đổi làm đổi điểm ngắt, vì vậy không nên hoàn thiện trang mở chương trước rồi mới quyết định chữ thân bài.

## Cách xác nhận phương án trước khi áp dụng toàn bộ

Tạo một mẫu thử LaTeX gồm trang mở chương, trang văn bản nhiều, ví dụ dài qua trang, bài tập dày, câu có ma trận, Summary ngắn và Summary dài. So sánh cùng nội dung, cùng khổ với phiên bản hiện tại. Kiểm tra cả trang đơn và cặp trang đối diện, bản màu và xám, PDF và bản in 100%.

Tiêu chí: chữ đọc thoải mái ở kích thước thật; không có nhãn cô lập; công thức không tràn; chú giải không mơ hồ; đầu trang đúng ngữ cảnh; mức độ thưa/dày không thay đổi đột ngột; đồ họa có liên quan tới nội dung. Đo số trang thay đổi để người dùng quyết định đánh đổi giữa độ thoáng và chi phí in.

Hiện tại chỉ có canvas và báo cáo được tạo mới. Chưa áp dụng các thay đổi thẩm mỹ đề xuất vào `pearson-cp1.sty` hoặc các mô-đun.
