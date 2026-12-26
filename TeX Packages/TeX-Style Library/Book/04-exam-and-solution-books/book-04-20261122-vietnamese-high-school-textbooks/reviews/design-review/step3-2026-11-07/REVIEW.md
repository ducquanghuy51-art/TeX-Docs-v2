# Bước 3 — Luồng một/hai cột và chuyển tiếp

Hoàn thành ngày 07/11/2026. Giữ nguyên phong cách thiết kế: font, cỡ chữ, màu, nét, khoảng cách mặc định, hình học trang, bìa và các phiếu học tập. Các bản chuẩn của Bước 1 và Bước 2 được bảo toàn.

## 1. Kết quả nhìn thấy được

| Bản | Trước → sau | Trang PDF thay đổi so với Bước 2 |
|---|---|---|
| Màn hình | 26 → 26 | 20 |
| In hai mặt | 34 → 34 | 25–26 |
| Đọc tuyến tính | 26 → 26 | 19, do cập nhật một câu mô tả bố cục |

Các trang còn lại giống bản trước từng điểm ảnh ở phép render kiểm tra. Riêng bản in giữ nguyên bảy trang trắng phục vụ chính sách xuất bản. Số trang PDF trong báo cáo đếm từ 1.

### Bản mẫu đề 02

- Câu 1–2 của phần A trình bày một cột; lời dẫn, công thức rộng và câu tiếp của câu 2 đi theo một mạch từ trên xuống.
- Câu 3–4 là hai lời giải ngắn và tiếp tục dùng hai cột.
- Phần B tự luận trở lại một cột, nên nhãn câu, gợi ý, chứng minh và kết luận không bị phân tán giữa hai cột.
- Câu mô tả sau công thức trong nguồn demo được sửa cho đúng bố cục mới. Nội dung toán, dữ liệu đề và đáp án không đổi.

Ảnh đối chiếu: [màn hình trước](evidence/before-main-20.png) · [màn hình sau](evidence/after-main-20.png) · [bản in trước, trang 26](evidence/before-print-26.png) · [bản in sau, trang 26](evidence/after-print-26.png).

Ở bản in mới, lời dẫn và công thức câu 2 cùng nằm trên PDF trang 25; PDF trang 26 bắt đầu với câu 3–4, rồi chuyển sang tự luận. [Bản in mới, trang 25](evidence/after-print-25.png).

## 2. Quy tắc mới

### Chọn số cột theo vai trò và nội dung

Thêm hai API, sử dụng trước khi xuất lời giải:

```tex
\SetPartSolutionColumns{đề}{phần}{số-cột}
\SetQuestionSolutionColumns{đề}{phần}{câu}{số-cột}
```

Số cột là 1 hoặc 2. Đề/phần dùng số thứ tự nội bộ; số câu dùng số đã lưu trong phần, kể cả khi nguồn chọn đánh số liên tục.

Thứ tự ưu tiên: cấu hình đề → chính sách tự luận → cấu hình phần → cấu hình câu. Bản đọc tuyến tính luôn ưu tiên một cột. Việc chọn diễn ra trước nhãn và gợi ý, thay vì chỉ đổi bề ngang thân lời giải.

Lời giải tự luận mặc định dùng một cột. Có thể đặt:

```tex
\vnthptsetup{essay-solution-columns=inherit}
```

để tự luận kế thừa số cột của đề như trước. Khóa cũng chấp nhận 1 hoặc 2. Tài liệu không tự suy đoán độ khó của câu hoặc độ rộng công thức; người biên tập chọn một cột cho những lập luận cần giữ thành một luồng.

Cấu hình demo mới:

```tex
\SetExamSolutionColumns{2}{2}
\SetPartSolutionColumns{2}{1}{1}
\SetQuestionSolutionColumns{2}{1}{3}{2}
\SetQuestionSolutionColumns{2}{1}{4}{2}
```

### Chuyển cột tại ranh giới câu/phần

Luồng hai cột được kết thúc trước nhãn câu hoặc tiêu đề cần một cột. Khi trở lại hai cột, gói mở một luồng mới, giữ đúng thứ tự các câu. Các bản ghi gợi ý và lời giải của cùng một câu dùng cùng chính sách.

`solution-sections=fullwidth` tiếp tục giữ tiêu đề phần trải ngang; gói dự trữ cả chỗ cho tiêu đề và phần mở hai cột sau đó. `solution-sections=flow` tiếp tục cho tiêu đề đi trong luồng cột khi phù hợp; nếu phần kế tiếp chọn một cột, gói kết thúc cột trước tiêu đề.

Sửa thêm việc cấu hình riêng của đề trước bị kế thừa ngoài ý muốn: mỗi đề bắt đầu từ cấu hình chung, rồi áp dụng lựa chọn riêng của chính đề đó.

### Giữ nhãn với lời giải ngắn khi cân bằng cột

Khi đóng một đoạn hai cột chỉ có ít câu, bộ cân bằng có thể đẩy nhãn câu sang cột khác với thân lời giải. Quy tắc mới đặt nhãn và thân lời giải ngắn trong cùng khối đo một lần; khối dài vẫn được thả cho ngắt, theo giới hạn của Bước 2.

Gợi ý và các bản ghi không đi qua bộ giữ khối được xuất nhãn trước nội dung như trước. Không thực thi lại nội dung để thử bố cục. [Trường hợp kiểm chứng một lời giải ngắn rồi chuyển sang một cột](evidence/column-transitions-05.png).

### Công thức trải ngang giữa luồng hai cột

`wideformula` vẫn kết thúc tạm luồng cột, đặt công thức toàn chiều ngang rồi nối lại hai cột. Bước này sửa sự không khớp giữa chỗ dự trữ trước công thức và yêu cầu khi mở lại cột:

- Tính cả chiều cao công thức, khoảng cách trước/sau và các khoảng hiển thị thực tế.
- Phần nối lại chỉ cần tối thiểu bốn dòng cơ sở, thay vì áp dụng yêu cầu mở đoạn hai cột ban đầu khoảng mười dòng với cấu hình mặc định.
- Giữ số câu và đích tham chiếu trước/sau công thức.

Khi cả lời dẫn và kết luận cần bề ngang lớn, lựa chọn tốt hơn trong hệ thống mới là đặt cả câu một cột. `wideformula` riêng lẻ không tự kéo ngược những đoạn đã xuất trong hai cột; nếu không đủ chỗ, nó vẫn có thể ngắt trang. Chỉ một câu có công thức rộng không đồng nghĩa phải đổi cả đề sang một cột.

## 3. Kiểm chứng

Đã biên dịch ba lượt cho 16 trường hợp. Kết quả ở [validation.json](validation.json):

| Trường hợp | Trang | Liên kết kiểm tra |
|---|---:|---:|
| main | 26 | 157 |
| print | 34 | 103 |
| reading | 26 | 160 |
| a4 | 26 | 156 |
| print-a4 | 32 | 103 |
| reading-a4 | 25 | 156 |
| teacher | 30 | 173 |
| keyonly | 21 | 100 |
| accessibility-test | 4 | 21 |
| columns-test | 4 | 31 |
| semantic-test | 6 | 24 |
| pageflow-regression | 10 | 42 |
| column-transitions | 6 | 46 |
| column-transitions-flow | 6 | 46 |
| column-transitions-reading | 6 | 46 |
| column-transitions-inherit | 6 | 46 |

Các kiểm tra đã qua:

- Không có cảnh báo, tràn hộp, thiếu ký tự hoặc thông báo cần chạy lại ở lượt ba của 16 trường hợp.
- Ba bản chính có dữ liệu `.vndata` và tập đích câu hỏi/đáp án/lời giải giống Bước 2. Liên kết có đích hợp lệ và vùng bấm nằm trong trang.
- Main: 25/26 trang giống từng điểm ảnh. Print: 32/34 trang giống từng điểm ảnh. Reading: 25/26 trang giống từng điểm ảnh; trang khác chỉ đổi câu mô tả chuyển tiếp.
- Bìa, mục lục, trang mở phần, toàn bộ đề bài và phiếu học tập giữ nguyên. Trang trắng bản in không thay đổi.
- Fixture mới kiểm chứng các chuyển tiếp 2 → 1 → 2, ưu tiên phần/câu, gợi ý cùng bề ngang lời giải và khôi phục cấu hình chung ở đề kế tiếp. Đã đo bề ngang thực được TeX sử dụng, không chỉ kiểm tra giá trị cấu hình.
- Fixture được chạy với tiêu đề phần trải ngang, tiêu đề đi trong cột, chính sách tự luận kế thừa và bản đọc tuyến tính. Bản đọc tuyến tính giữ một cột dù nguồn yêu cầu hai cột.
- Trường hợp một lời giải ngắn đứng riêng trước chuyển cột giữ nhãn và nội dung cùng trang, cùng cột; marker nội dung xuất hiện đúng một lần.
- `columns-test`: bộ đếm thực thi và chú thích chân trang đều một lần; các khối ngắn giữ phần mở/kết trên cùng trang; nhãn trước/sau công thức rộng cùng tham chiếu câu 3.
- `semantic-test`: các điểm biên mở câu và kết luận còn được giữ đúng.
- Fixture dài của Bước 2: đủ 38 đoạn Đúng/Sai và 44 đoạn `[short]` quá dài, mỗi đoạn xuất hiện đúng một lần, không tràn. Không dùng số trang của fixture cố ý kéo dài này làm mục tiêu tối ưu.
- Bản gói một tệp cho main.pdf giống bản mô-đun từng điểm ảnh và dữ liệu.
- Chạy thêm lượt bốn cho sáu trường hợp trọng tâm: nhãn `.aux` và ảnh render mọi trang không đổi so với lượt ba. [Bằng chứng hội tụ](convergence.json).
- Kiểm tra mã băm xác nhận bộ chuẩn Bước 1 và bản chụp Bước 2 trong thư mục before không bị thay đổi.

Đã xem ảnh cuối của các trang thay đổi và các fixture chuyển cột. Chưa thử in vật lý; các kiểm tra này không thay thế kiểm định trình đọc màn hình hoặc PDF/UA. Những báo cáo validation cũ ở thư mục gói vẫn là hồ sơ của các đợt kiểm tra trước; báo cáo hiện tại được lưu riêng tại đây.

## 4. Nguồn và đầu ra

Thay đổi trong `vnthptbook-solutions.code.tex`, `vnthptbook-config.code.tex`, `main.tex` và `README.md`. Bản `standalone/vnthptbook.sty` được tạo lại tự động. [So sánh nguồn với Bước 2](source-changes.diff).

Ba PDF chính và nhật ký build tương ứng ở thư mục gói đã được cập nhật. Các trường hợp kiểm tra khác được giữ riêng trong after; không giả định toàn bộ PDF demo cấp gốc đã được tạo lại.

- before/: nguồn và ba PDF trước thay đổi, kèm mã băm trong before-manifest.json.
- after/: nguồn và 16 trường hợp đã biên dịch kiểm tra.
- standalone/: biên dịch bằng một tệp gói, không có mô-đun rời bên cạnh.
- evidence/: ảnh trước/sau và tổng quan ba bản chính.
- build-cases.py, converge.py, validate.py: cách lặp lại kiểm chứng.

## 5. Phần để lại cho các bước sau

Luồng một/hai cột và các chuyển tiếp của Bước 3 đã được thực hiện. Chưa đổi nhịp khoảng cách toàn gói, độ mạnh hộp Đúng/Sai, bảng màu hoặc chữ điều hướng. Khoảng trắng cuối đề tự luận, cách phân bố ma trận/đáp án và các trang sổ tay có ngắt chủ động vẫn giữ theo quyết định ở Bước 2.
