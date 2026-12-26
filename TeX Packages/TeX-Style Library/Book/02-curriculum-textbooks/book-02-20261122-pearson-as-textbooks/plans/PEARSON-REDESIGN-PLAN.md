# Kế hoạch chỉnh sửa thẩm mỹ Pearson CP1

Ngày lập: 05/11/2026. Trạng thái: đã hoàn thành A1–A4, B1–B6 và C1–C4; tiêu đề mục dài căn theo trục tên mục, giữ cùng phần đầu nội dung.

### Tiến độ thực hiện

- [x] **C4 — 07/11/2026:** phân biệt Notation/Watch out/Hint/Problem-solving bằng nhãn nội tuyến, dấu cảnh báo, chữ nghiêng và kiểu nét; không thêm họ màu. [Quy chuẩn](CALLOUT-ROLES.md), [kiểm chứng C4](validation/C4-2026-11-07/README.md). Mẫu chính 11 trang; bộ callout 3 trang đạt; hồi quy C1/C3 đạt; S04 về cảnh báo tách đoạn vẫn mở.

- [x] **C3 — 05/11/2026:** KeyPoint và Links dùng chung nền xanh nhạt, một nét trái nhẹ; Links bỏ khung/nhãn nổi và phần chừa tương ứng, giữ các cách đặt. [Quy chuẩn](KNOWLEDGE-PANELS.md), [kiểm chứng C3](validation/C3-2026-11-05/README.md). Mẫu chính 11 trang; KeyPoint dài giữ đủ 32 mục qua hai trang; hồi quy C1 đạt.

- [x] **C2 — 05/11/2026:** tách nhãn cấu trúc, thông tin phụ và huy hiệu câu hỏi; làm nhẹ nhãn phụ, thu gọn huy hiệu, giữ tên lệnh cũ. [Quy chuẩn](BADGE-ROLES.md), [kiểm chứng C2](validation/C2-2026-11-05/README.md). Mẫu chính 11 trang; hồi quy C1 đạt, tương phản chữ nhãn phụ mặc định đạt tối thiểu 5,63:1.

- [x] **C1 — 05/11/2026:** thiết kế cột số/tên đo theo chiều rộng thực, căn dòng tiếp và dòng ngắt chủ động; tách thông số trước/sau/khe nhãn, giữ tiêu đề với đoạn đầu. Đóng Q01 trên bộ thử; kiểm tra cả nhãn, tham chiếu và tên ngắn mục lục. [Báo cáo C1](validation/C1-2026-11-05/README.md). Ghi riêng S06 về ô số mục lục nhiều chữ số.

- [x] **B6 — 05/11/2026:** tập trung nhịp hàng giải/đoạn/khối, nét, phần đệm và hình học tại core; đồng bộ các mô-đun và gói đơn tệp. [Hệ quy chuẩn](SPACING-GEOMETRY.md), [xác nhận](validation/B6-2026-11-05/README.md). Bộ thử giữ 11/20/1 trang; mẫu chính 11 trang; sai khác làm tròn được ghi rõ trong báo cáo.

- [x] **B5 — 05/11/2026:** chọn và triển khai mặc định 11 TeX pt, cùng thang chữ B4; thêm khóa `fontsize`, alias cỡ ở lớp và kiểm tra giá trị. [Hướng dẫn](FONT-SIZE-OPTIONS.md), [kết quả B5](validation/B5-2026-11-05/README.md). 19 trường hợp tùy chọn đạt, gói/lớp khớp mẫu đầy đủ, toàn bộ PDF thử khớp B4 11 pt ở 120 dpi. Mẫu chính cập nhật 11 trang. Giữ các đánh đổi/vấn đề bố cục đã ghi nhận, không thay hình học để ép số trang.

- [x] **B4 — 05/11/2026:** tạo 3 hồ sơ 10,5/11/12 TeX pt cùng nội dung, khổ/lề; 9 PDF thử ổn định sau 3 lượt. [Báo cáo so sánh](B4-SIZE-COMPARISON.md): components 10/11/11 trang; không tràn hộp; 11 pt có dòng context giãn thưa. Đã đo cỡ chữ, kiểm tra geometry, xuống dòng, ảnh màu/xám và khả năng đọc cùng tỷ lệ. Ghi các phát hiện S01–S04 cho các bước sau; không sửa gói hoặc PDF mẫu B3. B5 chưa thực hiện.

- [x] **B3 — 05/11/2026:** chuẩn hóa 5 vai trò chữ, áp dụng Heros cho diễn giải/điều hướng, giữ Termes Math và roman tường minh; đồng bộ 8 mô-đun. [Bảng vai trò](FONT-ROLES.md), [kết quả kiểm tra](validation/B3-2026-11-05/README.md). Xác nhận font thường/đậm/nghiêng/đậm nghiêng từ PDF; bộ thử 9/20 trang và 1 trang typography, không có lỗi/tràn hộp mới. PDF mẫu cập nhật 9 trang. Giữ cỡ chữ hiện tại; B4 chưa thực hiện.

- [x] **B2 — 05/11/2026:** áp dụng màu theo vai trò cho các thành phần, đồng bộ 8 mô-đun và gói đơn tệp; giữ tên màu cũ. [Kết quả và bằng chứng](validation/B2-2026-11-05/README.md). Cả 29 trang giữ nguyên văn bản/tọa độ từ so với A4; các cặp chữ/nền mặc định kiểm tra đạt ít nhất 4,5:1; đã xem màu/xám. Đóng Q05 ở cấu hình mặc định; Q01–Q04 giữ nguyên. `sample.pdf` cập nhật 9 trang; không thay khổ, font, hình học hay cơ chế ngắt trang.

- [x] **B1 — 05/11/2026:** khai báo 7 màu theo vai trò, đồng bộ gói đơn tệp và `modules/cp-core.sty`; giữ nguyên giá trị tên màu cũ. [Bảng vai trò và nơi sử dụng](COLOR-ROLES.md), [kết quả kiểm tra](validation/B1-2026-11-05/README.md). Hai tài liệu thử ổn định sau 3 lượt; toàn bộ 29 trang khớp văn bản và ảnh kết xuất mốc A4 tại 144 dpi. Chưa chuyển thành phần sang dùng màu mới; việc đó thuộc B2.

- [x] **A4 — 05/11/2026:** lập [bảng theo dõi chất lượng](tests/visual/README.md), lưu [mốc ảnh A4](baselines/2026-11-05-A4/README.md) cho 29 trang: ảnh màu/xám 144 dpi, ảnh cặp trang, PDF và nguồn gốc, nhật ký cuối, mã băm. Ghi nhận riêng kết quả kỹ thuật, điểm ngắt Example/Summary, đầu trang và 5 vấn đề Q01–Q05. Không chỉnh sửa thiết kế; kết thúc giai đoạn A.

- [x] **A3 — 05/11/2026:** tạo [bộ tài liệu thử](tests/visual/A3-NOTES.md), gồm `components.tex` với toàn bộ nội dung mẫu và `pagination.tex` bao phủ 9 tình huống bắt buộc; kèm trích đoạn có provenance và trình biên dịch tới tham chiếu ổn định. [Kết quả A3](validation/A3-2026-11-05/README.md): 9 và 20 trang; không có lỗi biên dịch/tràn hộp ở nhật ký cuối. Đã xác nhận các ca ngắt thực sự được kích hoạt, phát hiện hạn chế tiêu đề mục/chương dài để xử lý ở C1/D1. Nguồn gói và PDF mẫu giữ nguyên; A4 chưa thực hiện.

- [x] **A2 — 05/11/2026:** [nhật ký biên dịch nền](validation/A2-2026-11-05/README.md). Biên dịch sạch trong thư mục riêng, ổn định sau 3 lượt LuaLaTeX. PDF 9 trang khớp văn bản và ảnh kết xuất từng trang với A1 tại 100,8 dpi. Còn 2 cảnh báo nền `unicode-math`/`mathtools`; không có tràn hộp, ký tự thiếu hoặc tham chiếu chưa xác định ở lượt cuối. Nguồn và PDF hiện tại không bị thay đổi.

- [x] **A1 — 05/11/2026:** lưu bản mốc tại [baselines/2026-11-05-A1](baselines/2026-11-05-A1/README.md), gồm 12 tệp: gói, lớp tài liệu, 8 mô-đun, nguồn mẫu và PDF 9 trang. Đã xác nhận SHA-256 của toàn bộ bản sao khớp nguồn. Giữ các sửa ngắt Example/Summary; thay đổi C1 chưa được áp dụng. Chưa biên dịch lại trong bước này; việc đó thuộc A2.

Cơ sở: [DANH-GIA-THIET-KE.md](designs/pearson-editorial-review/project/DANH-GIA-THIET-KE.md). Hướng thực hiện: **B — Biên tập toán học hiện đại**.

## 1. Mục tiêu và phạm vi

Tạo mẫu sách có phân cấp nhẹ, công thức là trung tâm, chú giải rõ và trang mở chương có bản sắc toán học. Giữ khổ mặc định 195 × 265 mm, cách sử dụng các môi trường hiện có và những cải thiện ngắt Example/Summary đã thực hiện.

Kế hoạch này thay thế mục tiêu “phục dựng chính xác Pearson” trong tài liệu `pearson-cp1-implementation-plan.md` đối với đợt chỉnh sửa thẩm mỹ mới. Tài liệu cũ vẫn là tham khảo kỹ thuật; không dùng bảng màu và hình thức hộp cũ để bác bỏ hướng B.

Chưa thay đổi nội dung toán để làm bố cục đẹp hơn. Canvas chỉ là định hướng hình thức: bản thử LaTeX phải chứa nội dung đầy đủ, không dùng phần văn bản rút gọn trên canvas để chứng minh hiệu quả dàn trang.

## 2. Quy tắc thực hiện từng bước

- Thực hiện theo thứ tự. Mỗi bước chỉ thay một nhóm quyết định có thể đánh giá riêng.
- Mỗi bước đánh dấu hoàn thành khi đạt tiêu chí trong bảng; không đánh dấu chỉ vì mã đã biên dịch được.
- Ghi ngắn gọn: đã đổi gì, ảnh hưởng trang nào, kiểm tra nào đã qua, còn hạn chế gì.
- Giữ bản PDF mốc trước mỗi giai đoạn lớn để so sánh và có thể quay lại.
- Gói đơn tệp `pearson-cp1.sty` và phần tương ứng trong `modules/` phải luôn đồng bộ sau mỗi bước. Không đổi kiến trúc đóng gói trong cùng đợt sửa thẩm mỹ này.
- Giữ tên lệnh, tham số tùy chọn, bộ đếm và nhãn tham chiếu đang dùng. Nếu cần khả năng mới, thêm lựa chọn có giá trị mặc định rõ ràng.
- Không ép số trang phải giữ ở 9. Đo thay đổi mật độ và giải thích nguyên nhân; không thu nhỏ chữ hoặc rút nội dung chỉ để đạt số trang cũ.
- Không yêu cầu duyệt sau từng bước nhỏ. Báo cáo ở các mốc bên dưới; chỉ cần hỏi khi có ràng buộc thật sự chưa biết và không thể giải quyết bằng bản thử.

## 3. Giai đoạn A — Lưu mốc và chuẩn bị nội dung kiểm tra

Mục đích: tách được tác động của thiết kế khỏi thay đổi nội dung và lỗi có sẵn.

| Bước | Công việc nhỏ | Đầu ra | Hoàn thành khi |
|---|---|---|---|
| A1 | Lưu mã gói, các mô-đun, `sample.tex` và PDF hiện tại vào một thư mục mốc riêng, không ghi đè | Bản mốc trước thiết kế lại | Có đủ nguồn và PDF để đối chiếu; ghi nhận mẫu hiện tại 9 trang |
| A2 | Biên dịch lại nguồn hiện tại bằng LuaLaTeX đến khi tham chiếu ổn định | Nhật ký nền | Xác định được cảnh báo có sẵn, không gán chúng nhầm cho thay đổi mới |
| A3 | Tạo tài liệu thử đầy đủ trong `tests/visual/`, dùng lại nội dung thật từ mẫu | `components.tex`, `pagination.tex` | Có ví dụ ngắn/dài, chú giải dài, tiêu đề dài, bài nhiều cột, ma trận, Summary ngắn/dài |
| A4 | Lập bảng theo dõi chất lượng và ảnh trang mốc | `tests/visual/README.md`, PDF/ảnh mốc | Ghi được số trang, lỗi tràn, nhãn cô lập, đầu trang sai, điểm ngắt Example/Summary |

Các ca kiểm tra bắt buộc: (1) Example bắt đầu gần cuối trang; (2) Example kéo dài trên hai trang; (3) hàng giải thích đầu tiên nhiều dòng; (4) hai Method và Method ở gần điểm ngắt; (5) Summary vừa một trang nhưng không vừa chỗ còn lại; (6) Summary dài hơn một trang; (7) tiêu đề và Objectives dài; (8) phép toán/ma trận rộng trong bài tập; (9) hai chương liên tiếp để kiểm tra bộ đếm và đầu trang.

**Mốc A:** có bộ so sánh đáng tin cậy trước khi sửa màu hoặc chữ.

## 4. Giai đoạn B — Hệ màu, chữ và khoảng cách

Mục đích: chốt các thông số ảnh hưởng toàn bộ trang trước khi tinh chỉnh từng thành phần.

| Bước | Công việc nhỏ | Vùng mã | Hoàn thành khi |
|---|---|---|---|
| B1 | Khai báo màu theo vai trò: chữ chính, chữ phụ, cấu trúc, nền kiến thức, nền/chữ giải thích | `cp-core` | Có bảng tên màu và nơi sử dụng; giữ các tên màu cũ làm ánh xạ tương thích nếu cần |
| B2 | Áp dụng bảng màu mới vào đúng vai trò, chưa thay cấu trúc hộp | `cp-core`, các mô-đun dùng màu | Chữ nhỏ không còn trắng trên cam sáng; kiến thức và chú giải không bị hoán đổi màu vô thức |
| B3 | Chuẩn hóa các vai trò chữ: diễn giải, tiêu đề, nhãn, chú giải, toán | `cp-core` | Heros cho văn bản diễn giải/điều hướng; Termes Math cho toán; chữ đậm/nghiêng hoạt động đúng |
| B4 | Dựng ba bản thử cùng nội dung ở 10,5 / 11 / 12 pt; giữ cùng khổ và lề | Tài liệu thử và cấu hình chữ | Có bảng số trang, xuống dòng, công thức tràn và đánh giá khả năng đọc; không giả định 12 pt giữ mật độ cũ |
| B5 | Chọn 11 pt làm điểm xuất phát triển khai; điều chỉnh nếu bản thử cho thấy vấn đề cụ thể | `cp-core`, mặc định tài liệu | Ghi rõ lựa chọn và đánh đổi; cơ chế đặt cỡ chữ phù hợp cả khi dùng `.sty` trực tiếp lẫn `.cls`, không truyền tùy chọn cỡ chữ sai sang gói |
| B6 | Gom khoảng cách, độ dày nét và hình học vào một hệ thống tập trung | `cp-core`, từng mô-đun | Có các cấp khoảng cách cho hàng giải, đoạn và khối; loại được các giá trị trùng vai trò nhưng khác nhau không có lý do |

Bảng màu khởi điểm: nền `#FFFFFF`, chữ `#1B2C32`, chữ phụ `#34525C`, xanh `#006B80`, nền xanh `#EDF5F7`, nền vàng `#FFF4DC`, chữ trên vàng `#60430D`. Đo tương phản cho các cặp chữ/nền thực dùng; kiểm tra thêm bản xám. Không coi giá trị RGB là thông số mực in.

**Mốc B:** chốt hệ chữ và màu trên trang thật. Bản in ở tỷ lệ 100% là bằng chứng bổ sung của người dùng; nếu chưa có thì ghi rõ, không tuyên bố đã kiểm tra độ đọc bản in.

## 5. Giai đoạn C — Trang học và ví dụ

Mục đích: hoàn thiện phần người học đọc nhiều nhất.

| Bước | Công việc nhỏ | Vùng mã | Hoàn thành khi |
|---|---|---|---|
| C1 | Thiết kế lại tiêu đề mục: số mục, tên mục, khoảng cách trước/sau | `cp-chapter` | Tên dài xuống dòng có kiểm soát; số mục không tách khỏi tên; không có tiêu đề cô lập |
| C2 | Chia nhãn thành cấu trúc chính, thông tin phụ và huy hiệu câu hỏi | `cp-badges` | Độ nhấn tương ứng vai trò; nhãn phụ không cạnh tranh với tiêu đề |
| C3 | Làm nhẹ KeyPoint và Links; dùng nền xanh nhạt nhất quán | `cp-boxes` | Kiến thức cốt lõi rõ; không cần nhiều lớp viền để nhận ra khối |
| C4 | Phân biệt Notation, Watch out, Hint và Problem-solving bằng nhãn và hình thức phù hợp | `cp-boxes` | Cảnh báo nhận ra được khi in xám; không cần thêm một màu mới cho mỗi loại |
| C5 | Bỏ một lớp bao quanh WorkedExample, chuyển tên ví dụ sang phân cấp chữ nhẹ hơn | `cp-example` | Đề, lời giải và chú giải vẫn khác nhau rõ; nội dung toán trở thành phần nổi bật chính |
| C6 | Chuẩn hóa cột toán/chú giải; bổ sung biến thể cho chú giải hẹp hoặc đặt dưới | `cp-example` | Công thức dài không bị ép vào cột nhỏ; chú giải dài có phương án rõ; không tự suy đoán bố cục gây đổi nghĩa |
| C7 | Giảm đường nối và dấu chấm; cho phép bật đường nối khi thật sự cần | `cp-example` | Quan hệ bước giải–chú giải không mơ hồ; không có đường chạy qua chữ hoặc nhiều đường chồng nhau |
| C8 | Làm nhẹ Method và hoàn thiện nhãn tiếp tục | `cp-example` | Tên Method đi cùng bước đầu; trang tiếp tục có số ví dụ chính xác và không đè nội dung |
| C9 | Chạy lại toàn bộ ca ngắt Example và Summary sau thay đổi chữ/hộp | Bộ thử | Giữ được đề + nhãn + đầu lời giải; Summary ngắn nguyên khối; nội dung dài không tràn hoặc mất |

Không thay việc ngắt trang bằng `minipage` bao trọn ví dụ. Không quay lại hộp lời giải lồng không ngắt được. Khi giảm nền hộp, kiểm tra lại phần nền của từng mảnh tiếp tục và khoảng trống dành cho nhãn.

**Mốc C:** một chuỗi trang bài học có đầy đủ nội dung được hoàn thiện. So sánh trang đơn và cặp trang trước khi làm nghệ thuật mở chương.

## 6. Giai đoạn D — Mở chương và bản sắc nghệ thuật

| Bước | Công việc nhỏ | Vùng mã | Hoàn thành khi |
|---|---|---|---|
| D1 | Chia trang mở chương thành vùng tiêu đề, điểm nhấn, Objectives và kiến thức nền; đo nội dung | `cp-chapter` | Các khối không va nhau khi tiêu đề hoặc danh sách dài; nội dung không nằm ngoài trang |
| D2 | Thay nền dòng chảy mặc định bằng nghệ thuật chữ theo chủ đề | `cp-chapter` | Chương số phức dùng `z = a + bi` như điểm nhấn; các chương khác có lựa chọn nội dung riêng hoặc phương án dự phòng trung tính |
| D3 | Đưa đầy đủ Objectives, context và Prior knowledge vào bố cục mới | `cp-chapter`, mẫu thử | Không rút mục hoặc bỏ câu để ép vừa; liên kết trang và tham chiếu vẫn hoạt động |
| D4 | Giữ hỗ trợ ảnh chương; đổi từ ép hai chiều sang phủ vùng và cắt ảnh đúng tỷ lệ | `cp-chapter` | Ảnh ngang/dọc đều không méo; có thể điều chỉnh vị trí cắt; thiếu ảnh vẫn có bố cục hợp lý |
| D5 | Hoàn thiện cách xử lý nội dung vượt sức chứa trang mở chương | `cp-chapter` | Có cảnh báo dễ hiểu và phương án phân trang/biến thể rõ; không âm thầm thu chữ xuống mức khó đọc |

Trang mở chương chỉ có một điểm nhấn chính. Hình thức toán học phải liên quan chương; không tạo một nền trang trí dùng chung cho mọi chủ đề. Tránh mặc định áp dụng chữ số phức cho chương ma trận hoặc vector.

**Mốc D:** trang mở chương có bản sắc và chịu được nội dung thực dài hơn mẫu.

## 7. Giai đoạn E — Bài tập, tổng kết, ôn tập và điều hướng

| Bước | Công việc nhỏ | Vùng mã | Hoàn thành khi |
|---|---|---|---|
| E1 | Căn lại số câu, huy hiệu P/E/E-P, phần a/b và điểm số | `cp-exercise` | Trục căn chỉnh ổn định; huy hiệu không đụng mép giấy; điểm số không tách sai khỏi câu |
| E2 | Chuẩn hóa cách chọn 1/2/3 cột theo độ dài nội dung | `cp-exercise` | Ma trận và công thức rộng có bố cục đủ chỗ; giữ được cách tác giả chỉ định số cột |
| E3 | Làm gọn biểu tượng không dùng máy tính và Challenge theo cùng hệ hình học | `cp-exercise`, `cp-boxes` | Dễ hiểu, nét in rõ; Challenge vẫn có mức nhấn riêng bằng tên và cấu trúc |
| E4 | Làm nhẹ Summary và kiểm tra lại cách đo chiều cao | `cp-review` | Không tách Summary ngắn; Summary dài có tiêu đề tiếp tục và số mục liên tục; không phụ thuộc số đo cứng từ mẫu cũ |
| E5 | Bỏ bốn ô gradient trong Review, thiết kế phần đầu bằng chữ và khoảng trắng | `cp-review` | Tiêu đề và số Review rõ; phần đầu không chiếm diện tích mà không cung cấp giá trị |
| E6 | Kiểm soát việc ngắt câu giữa hai cột ở Review | `cp-review` | Ưu tiên giữ câu ngắn; câu dài vẫn được ngắt hợp lý, không ép nguyên khối gây tràn |
| E7 | Cập nhật đầu trang cho bài học, Mixed exercise, Summary và Review; thống nhất số trang | `cp-pagestyle`, `cp-review` | Đúng ngữ cảnh trên trang chẵn/lẻ; đầu trang dài không tràn; không còn tên mục cũ gây hiểu nhầm |

**Mốc E:** có đầy đủ hệ thành phần mới, không chỉ trang bài học minh họa.

## 8. Giai đoạn F — Kiểm tra tổng thể và bàn giao

| Bước | Công việc nhỏ | Đầu ra | Hoàn thành khi |
|---|---|---|---|
| F1 | Đồng bộ lần cuối gói đơn tệp và các mô-đun; kiểm tra tham số công khai | Mã nguồn nhất quán | Không có phần triển khai khác nhau giữa hai bản; nhãn và bộ đếm giữ đúng nghĩa |
| F2 | Biên dịch mẫu đầy đủ bằng LuaLaTeX và kiểm tra riêng đường dùng `.cls` | PDF cuối, nhật ký | Tham chiếu ổn định; không có lỗi biên dịch, ký tự thiếu hoặc tràn hộp mới chưa giải quyết |
| F3 | Kiểm tra A4, ảnh có/không, chế độ draft; kiểm tra XeLaTeX theo hỗ trợ đã công bố | Bảng tương thích | Kết quả từng chế độ được ghi rõ; giới hạn còn lại được nêu chính xác, không hứa hỗ trợ chưa thử |
| F4 | Kết xuất và xem toàn bộ trang, gồm cặp trang, màu và xám | Ảnh trang, danh sách vấn đề đã xử lý | Không chồng/cắt chữ, nhãn cô lập, chú giải sai vị trí hoặc đầu trang sai; số trang thay đổi được giải thích |
| F5 | Viết hướng dẫn dùng các biến thể mới và lưu bản cuối | Hướng dẫn, PDF mẫu, ghi chú thay đổi | Người dùng có thể chỉnh màu, chữ, ảnh chương và chú giải mà không sửa rải rác trong mã |

pdfLaTeX có nhánh phông thay thế trong mã hiện tại. Nếu tiếp tục công bố hỗ trợ nhánh đó, thêm một lượt kiểm tra tương thích với nội dung phù hợp; không coi kết quả LuaLaTeX là bằng chứng cho pdfLaTeX.

Kiểm tra lại sau khi sửa lỗi cuối cùng. Không dùng một lần render trước đó làm bằng chứng cho phiên bản mã mới hơn. Khi các kiểm tra liên quan đã đạt, dừng mở rộng kiểm tra nếu không còn rủi ro cụ thể.

## 9. Điều kiện nghiệm thu toàn bộ

- [ ] Nội dung và API đang sử dụng không bị rút gọn hoặc đổi nghĩa vì thẩm mỹ.
- [ ] Công thức là trung tâm; nền, viền và nhãn không lấn át mạch đọc.
- [ ] Màu có chức năng rõ; thông tin vẫn phân biệt được khi in xám.
- [ ] Chữ và khoảng cách nhất quán; mức độ tăng số trang được báo cáo.
- [ ] Example giữ nhãn, đề và phần đầu lời giải; các trang tiếp tục được nhận diện.
- [ ] Summary ngắn không bị cắt; Summary dài ngắt và đánh số chính xác.
- [ ] Mở chương có điểm nhấn liên quan chủ đề và chứa đủ nội dung thật.
- [ ] Bài tập rộng, ma trận và Review hai cột không bị ép hoặc ngắt gây khó hiểu.
- [ ] Đầu trang và số trang đúng trên các loại trang và khi đổi chương.
- [ ] Có PDF mẫu cuối và bản mốc để so sánh bằng cùng nội dung.
- [ ] Phân biệt rõ kiểm tra đã thực hiện trên PDF với bản in thật chưa có.

## 10. Nhịp bàn giao đề xuất

1. **Đợt 1 — A1–B6:** bản mốc, bộ thử, hệ màu/chữ/khoảng cách.
2. **Đợt 2 — C1–C9:** trang học và ví dụ hoàn chỉnh.
3. **Đợt 3 — D1–D5:** mở chương và nghệ thuật toán học.
4. **Đợt 4 — E1–E7:** bài tập, tổng kết, Review và điều hướng.
5. **Đợt 5 — F1–F5:** xác nhận tương thích, kiểm tra toàn bộ và tài liệu dùng.

Mỗi đợt báo cáo một PDF có thể xem được cùng danh sách thay đổi và hạn chế còn lại. Không cần hoàn thiện cả gói mới cho người dùng thấy kết quả, nhưng chỉ nghiệm thu toàn bộ sau đợt 5.
