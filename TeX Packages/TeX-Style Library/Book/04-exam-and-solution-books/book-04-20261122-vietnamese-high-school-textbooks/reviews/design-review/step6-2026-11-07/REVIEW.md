# Bước 6 — Tinh chỉnh nhãn, nét và điều hướng

Hoàn thành ngày 07/11/2026. Giữ diện mạo thiết kế, font và cỡ chữ thân bài, lề, bìa, bố cục một/hai cột, nhịp khoảng cách và họ hộp hỗ trợ đã hoàn thiện. Thay đổi tập trung vào các tín hiệu nhỏ cần rõ hơn khi đọc hoặc tra cứu.

## 1. Kết quả chính

| Bản chính | Trước → sau |
|---|---|
| Màn hình | 26 → 26 trang |
| In hai mặt | 34 → 34 trang |
| Đọc tuyến tính | 25 → 25 trang |

Dữ liệu đề, đáp án và tập đích câu hỏi/đáp án/lời giải không đổi. Các câu hỏi vẫn ở cùng trang; độ dịch chuyển lớn nhất của điểm đích câu hỏi đo được là 0,15 point PDF ở main, 0,75 ở print và 0,30 ở reading, do tinh chỉnh nét. Bìa trước/sau giữ nguyên hiển thị. Không thu nhỏ chữ hoặc đổi lề để đạt số trang này.

[Trang đề trước](evidence/before-main-07.png) · [Sau](evidence/after-main-07.png) · [Chân trang trước](evidence/before-main-footer.png) · [Sau](evidence/after-main-footer.png).

## 2. Chữ điều hướng rõ hơn

- Chân trang tăng từ 8/10 pt lên 9/12 pt.
- Đầu trang và dòng liên kết trong mục lục dùng cùng vai trò điều hướng riêng, thay vì phụ thuộc cỡ chữ thông tin phụ.
- Màu chữ điều hướng đậm hơn, vẫn theo màu chính của theme.
- Khoảng cách giữa các mục là 2,5 đơn vị, mặc định 10 pt; các vùng bấm được kiểm tra không chồng nhau hoặc lấn số trang.
- Số trang giữ vai trò cỡ chữ small như trước, độc lập với cỡ menu và không thêm hình bao quanh.

```tex
\vnthptsetup{navigation-size=9,navigation-leading=12}
```

Cỡ điều hướng cho phép 8–12 pt; leading không nhỏ hơn cỡ chữ và không quá 16 pt. Bản kiểm tra 11/14 pt vẫn giữ vùng bấm trong trang và không chồng lấn. Font thân bài, giãn dòng, lề và vị trí vùng nội dung không đổi. Với tên sách dài, dùng SetBookRunningTitle để chọn tên chạy ngắn.

## 3. Nhãn và đường nét cùng hệ

| Thành phần | Tinh chỉnh |
|---|---|
| Vòng nhãn A–D | Dùng rule 0,45 pt thay cho số riêng 0,5 pt; màu viền màn hình rõ hơn |
| Ô chọn Đúng/Sai | Cùng rule 0,45 pt; viền xám rõ hơn trên màn hình |
| Ô trả lời ngắn | Dùng 1,5 lần rule = 0,675 pt, giữ phân cấp của vùng viết |
| Nhãn mức độ và nguồn | Vai trò meta 9 pt, chữ đậm màu hơn; viền theo hairline |
| Nhãn phụ, chú thích ma trận/bảng đáp án/phiếu | Màu phụ được pha đậm hơn, giữ cỡ và chức năng thứ cấp |
| Nét đầu trang | Theo đúng hairline 0,3 pt, màu rõ hơn trên màn hình, bù khoảng nét bằng cùng giá trị |

Nhãn câu, chữ A–D và chữ trong ô Đúng/Sai giữ cỡ hiện có theo vai trò; không bắt các vai trò khác nhau dùng cùng một cỡ chữ. Kích thước vòng và ô không đổi. Bản in giữ màu nét đậm; bìa và đồ thị không được vẽ lại theo các thay đổi này.

Đã đo trên PDF: nét vòng A–D mặc định khoảng 0,4483 point PDF và nét ô trả lời khoảng 0,6725; khi chọn rule=0,6 pt, chúng lần lượt khoảng 0,5978 và 0,8967. Sai khác với số khai báo do đơn vị TeX/PDF. Đường kính vòng A–D giữ nguyên khoảng 14,7404 point PDF.

Các nhãn NB/TH/VD/VDC và nguồn ở bản giáo viên được xem và kiểm tra tương phản trên nền thực tế. [Trang nhãn giáo viên sau chỉnh](evidence/after-navigation-proof-teacher-03.png) · [Bản giáo viên đầy đủ mới](after/teacher.pdf).

## 4. Điều hướng chỉ hiện phần có thật

Chân trang chỉ tạo mục khi có đích tương ứng trong bản PDF đã biên dịch ổn định:

- Có mục lục thì hiện Mục lục.
- Có phần đề, đáp án hoặc lời giải thì hiện mục tương ứng.
- Tài liệu chỉ có đề không còn hiện Mục lục/Đáp án/Lời giải giống một liên kết chưa dùng được.
- Tài liệu không có các đích này giữ chân trang gọn với số trang.

Nhãn trong nội dung vẫn được giữ; chỉ menu điều hướng ẩn mục chưa có đích. Bản in tiếp tục không có menu chân trang.

[Ví dụ tài liệu không có mục điều hướng](evidence/navigation-empty-01.png).

### Trang có hai đề

Đầu trang ghi cả hai số đề và mã đề. Chân trang có liên kết phân biệt Đề 01/Đáp án 01 và Đề 02/Đáp án 02, thêm Mục lục nếu có. Đã kiểm tra từng vùng bấm dẫn đúng đích mang tên tương ứng, không chỉ kiểm tra rằng liên kết tồn tại.

[Trang hai đề](evidence/after-navigation-proof-05.png).

### Chuyển sang ngữ cảnh chung

Khi SetBookNavigation chuyển một trang có đề về tiêu đề chung, gói không coi ID 0 là một đề thứ hai. Điều này sửa trường hợp trước có thể tạo “Đề 02–00” và các chữ điều hướng 00 không có đích. Đầu trang mới hiển thị đúng tiêu đề chung; chân trang chỉ giữ mục hợp lệ.

[Trước](evidence/control-navigation-proof-03.png) · [Sau](evidence/after-navigation-proof-03.png).

## 5. Kiểm chứng

Đã biên dịch ba lượt cho 39 trường hợp mới, thêm bản gói một tệp và bốn mẫu đối chứng dùng nguồn Bước 5. [Kết quả chi tiết](validation.json):

| Trường hợp | Trang | Liên kết kiểm tra |
|---|---:|---:|
| main | 26 | 156 |
| print | 34 | 103 |
| reading | 25 | 156 |
| a4 | 26 | 156 |
| print-a4 | 32 | 103 |
| reading-a4 | 25 | 156 |
| teacher | 30 | 172 |
| keyonly | 21 | 100 |
| accessibility-test | 4 | 21 |
| columns-test | 4 | 31 |
| semantic-test | 6 | 24 |
| pageflow-regression | 10 | 42 |
| column-transitions | 6 | 46 |
| column-transitions-flow | 6 | 46 |
| column-transitions-reading | 6 | 46 |
| column-transitions-inherit | 6 | 46 |
| compact | 26 | 156 |
| relaxed | 26 | 157 |
| spacing-proof | 3 | 12 |
| spacing-proof-compact | 3 | 12 |
| spacing-proof-relaxed | 3 | 12 |
| spacing-proof-unit5 | 3 | 12 |
| spacing-proof-custom | 3 | 12 |
| support-proof | 3 | 0 |
| support-proof-softbadge | 3 | 0 |
| support-proof-crimson | 3 | 0 |
| support-proof-forest | 3 | 0 |
| support-proof-print | 3 | 0 |
| support-proof-print-softbadge | 3 | 0 |
| main-softbadge | 26 | 156 |
| navigation-minimal | 1 | 1 |
| navigation-empty | 1 | 0 |
| navigation-proof | 6 | 51 |
| navigation-proof-no-toc | 5 | 34 |
| navigation-proof-print | 10 | 33 |
| navigation-proof-forest | 6 | 51 |
| navigation-proof-teacher | 5 | 46 |
| navigation-proof-large | 6 | 51 |
| main-rule-proof | 26 | 156 |

Các kiểm tra đã qua:

- Không có cảnh báo, tràn hộp, thiếu ký tự hoặc thông báo cần chạy lại ở lượt ba của 39 trường hợp.
- Ba bản chính giữ số trang, dữ liệu `.vndata` và tập đích câu hỏi/đáp án/lời giải. Điểm đích câu hỏi vẫn cùng trang; các bìa giữ nguyên ảnh render.
- Liên kết có đích hợp lệ, vùng bấm nằm trong trang; các vùng bấm chân trang không chồng nhau hoặc lấn số trang.
- Mẫu hai đề có đúng năm mục khi có mục lục, bốn mục khi không có mục lục; các đích đúng theo từng mục. Ngữ cảnh chung không còn mã đề 00.
- navigation-minimal chỉ có mục Đề bài hợp lệ; navigation-empty không có liên kết menu giả. Bản in không có liên kết chân trang.
- Chữ đầu/chân trang trong các PDF kiểm tra đạt mục tiêu tương phản nội bộ 4,5:1 trên nền trắng. Nhãn NB/TH/VD/VDC có cỡ mặc định 9 pt và được kiểm tra tương phản với nền thực.
- Đo trực tiếp nét trên PDF ở cấu hình mặc định và rule=0,6 pt; vòng A–D giữ kích thước cũ.
- Các kiểm tra họ hộp hỗ trợ màu/đơn sắc, hai kiểu Đúng/Sai, mật độ, unit=5pt và khoảng cách đoạn tùy chỉnh tiếp tục qua.
- Các kiểm tra chuyển cột, giữ nhãn cùng lời giải ngắn, giữ tham chiếu qua công thức rộng, bộ đếm thực thi một lần, chú thích chân trang một lần và lời giải dài tiếp tục qua.
- Poppler ở chế độ thường và raw giữ 12 marker câu hỏi/phương án/lời giải đúng một lần, đúng thứ tự và giữ ActualText Unicode. [Bằng chứng thứ tự đọc](reading-order.json).
- Bản gói một tệp cho main.pdf giống bản mô-đun từng điểm ảnh và dữ liệu.
- Chạy thêm lượt bốn cho 13 trường hợp trọng tâm: nhãn `.aux` và ảnh render giống lượt ba. [Bằng chứng hội tụ](convergence.json).
- Bộ chuẩn Bước 1 và bản chụp Bước 5 trong before giữ nguyên mã băm.

Đã xem ảnh cuối ở các trang đề, bản giáo viên, chân trang, trang hai đề, trang ngữ cảnh chung và trang không có menu. Các ảnh chân trang được phóng để kiểm tra; cỡ chữ thật được đo từ PDF. Chưa thử in vật lý hoặc kiểm định bằng trình đọc màn hình/PDF/UA. Những báo cáo validation cũ ở thư mục gói vẫn là hồ sơ của các đợt trước; kết quả mới được lưu riêng tại đây.

## 6. Nguồn và đầu ra

Chỉnh các mô-đun config, questions, editorial, foundation và màu chữ phụ ở solutions/support; cập nhật README. Không đổi main.tex, nội dung toán, dữ liệu đề, chính sách mở trang hoặc lựa chọn cột. Bản standalone được tạo lại tự động. [So sánh nguồn với Bước 5](source-changes.diff).

Ba PDF chính và nhật ký build ở thư mục gói đã được cập nhật. Các biến thể khác được giữ trong after, không giả định mọi PDF demo cấp gốc đều đã được tạo lại.

- before/: nguồn và ba PDF của Bước 5 theo before-manifest.json.
- control/: bốn mẫu đối chứng điều hướng dùng nguồn Bước 5.
- after/: 39 trường hợp và nguồn biên dịch.
- standalone/: kiểm chứng bản gói một tệp.
- evidence/: ảnh trước/sau và các trường hợp điều hướng.
- build-cases.py, converge.py, validate.py: cách lặp lại kiểm chứng.

Bước 6 hoàn thiện nhãn, hệ nét và phần tra cứu; các quyết định thiết kế và cải thiện luồng đọc của các bước trước được giữ.
