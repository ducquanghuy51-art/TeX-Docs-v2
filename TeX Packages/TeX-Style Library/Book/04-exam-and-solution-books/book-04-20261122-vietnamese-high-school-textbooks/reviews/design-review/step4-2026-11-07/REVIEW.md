# Bước 4 — Đồng bộ khoảng cách

Hoàn thành ngày 07/11/2026. Tinh chỉnh nhịp dàn trang trên thiết kế hiện có; giữ font, cỡ chữ, màu, viền, biểu tượng, lề trang và quy tắc chuyển cột của Bước 3.

## 1. Kết quả

| Bản chính | Trước → sau | Trang PDF thay đổi |
|---|---|---|
| Màn hình | 26 → 26 | 5, 16, 20, 23–25 |
| In hai mặt | 34 → 34 | 6, 20, 26, 30–32 |
| Đọc tuyến tính | 26 → 26 | 5, 15, 20, 23–25 |

Những trang còn lại giống bản trước từng điểm ảnh trong phép render kiểm tra. Toàn bộ đề bài, bìa, các phiếu học tập và các trang mở phần được bảo vệ. Bản in giữ nguyên bảy trang trắng phục vụ mở trang bên phải và bố trí bìa sau. Số trang PDF đếm từ 1.

Cải thiện chính là làm quan hệ tiêu đề–nội dung nhất quán hơn và loại khoảng cách đoạn bị cộng dồn trong các khối chữ mở; không thu nhỏ chữ để giảm trang.

[Trang lời giải trước](evidence/before-main-20.png) · [Sau](evidence/after-main-20.png) · [Họ thành phần hỗ trợ trước](evidence/before-main-24.png) · [Sau](evidence/after-main-24.png).

## 2. Hệ khoảng cách chung

Các khoảng cách nội dung được quy về đơn vị đang có `unit`, mặc định 4 pt. Những giá trị chung được đặt theo vai trò, không chỉ thay các số rời rạc bằng tên:

| Quan hệ | Theo đơn vị | Giá trị tự nhiên ở unit=4pt |
|---|---:|---:|
| Nội dung câu → phương án; nhãn lời giải → thân | 0,5 | 2 pt |
| Tiêu đề hỗ trợ → nội dung | 0,75 | 3 pt |
| Nội dung liên quan; sau câu hỏi | 1 | 4 pt |
| Trước / sau khối hỗ trợ | 2 / 1 | 8 / 4 pt |
| Trước / sau cụm tiêu đề phần | 3 / 2 | 12 / 8 pt |

Các thông số vốn đã hợp lý ở chế độ mặc định được giữ giá trị tự nhiên. Khoảng cách riêng trong banner đề và nhóm đáp án cũng được đưa về bội số của đơn vị. Các ý Đúng/Sai giữ nhịp nhóm nhỏ riêng; không nới từng ý như một khối hỗ trợ độc lập.

Không đưa kích thước bìa, lề, khoảng viết tay và kích thước ô trả lời vào cùng một thang nội dung. Những kích thước vật lý đó có mục đích sử dụng riêng và không được chỉnh trong bước này.

## 3. Sửa khoảng cách bị cộng dồn

Trước thay đổi, Hướng dẫn và Nhận xét có khoảng cách tiêu đề–nội dung lớn hơn Lưu ý và Mẹo máy tính vì đoạn đầu của khối chữ mở nhận thêm `parskip`. Cùng một khoảng cách khai báo không tạo ra cùng kết quả nhìn thấy.

Quy tắc mới bắt đầu riêng đoạn đầu mà không cộng thêm `parskip` lên khoảng cách đã đặt. Những đoạn tiếp theo vẫn giữ khoảng cách đoạn theo cấu hình, thay vì xóa khoảng cách của cả khối.

Phép đo trên cùng một trang mẫu, cùng font và nội dung:

| Thành phần | Trước, khoảng cách nhìn thấy | Sau, khoảng cách nhìn thấy |
|---|---:|---:|
| Hướng dẫn | 11,01 | 7,02 |
| Nhận xét | 11,01 | 7,02 |
| Lưu ý | 8,02 | 7,02 |
| Mẹo máy tính | 8,02 | 7,02 |

Đơn vị của bảng là point PDF, đo từ biên chữ tiêu đề đến biên chữ nội dung; khác với khoảng chèn 3 pt của TeX vì còn có kích thước và vị trí chữ. Sai khác giữa bốn vai trò sau chỉnh nhỏ hơn 0,05 point PDF. Kết quả khớp ở cả ba mức mật độ và trường hợp unit=5pt.

[Trang đối chứng với nguồn Bước 3](evidence/control-spacing-proof-1.png) · [Trang mới](evidence/after-spacing-proof-1.png).

Nhịp trước/sau các hộp hỗ trợ được thống nhất ở mức tham số; khoảng đệm trong hộp và hình thức mở/đóng của từng vai trò vẫn được giữ. Không đồng nhất mọi khoảng trắng thành một giá trị.

## 4. Mật độ và công thức vận hành đồng bộ

Sửa việc khoảng cách đoạn lời giải bị đặt cố định thành 2 pt, bỏ qua cấu hình mật độ:

| Mật độ | Giữa đoạn văn | Giữa đoạn lời giải | Trước câu hỏi | Trước câu lời giải |
|---|---:|---:|---:|---:|
| compact | 2 pt | 1,5 pt | 6 pt | 3 pt |
| balanced | 3 pt | 2 pt | 8 pt | 4 pt |
| relaxed | 4 pt | 3 pt | 10 pt | 6 pt |

Đây là giá trị tự nhiên tại unit=4pt, không bao gồm giãn dòng hoặc phần co giãn. Giữ mức balanced làm mặc định. Thay `unit` cập nhật các khoảng cách theo đơn vị; thay mật độ không đổi font hay giãn dòng chữ.

Khoảng cách công thức ở cỡ chữ thường theo đơn vị: trước/sau 2/2; trường hợp ngắn 1/1,5; giữa các dòng biến đổi 1. Các giá trị mặc định tương ứng 8/8, 4/6 và 4 pt như trước. Chúng theo `unit`, không bị nén theo mật độ đoạn văn.

Đổi mật độ trong luồng lời giải dùng khoảng cách đoạn của lời giải. Khi kết thúc luồng, cấu hình bên ngoài được khôi phục. Đã kiểm chứng thêm trường hợp người dùng tự đặt `parskip` trước khi bắt đầu tài liệu: giá trị đó được giữ, các đoạn sau đoạn đầu trong Hướng dẫn cũng giữ giá trị này, và giá trị được khôi phục sau khi xuất lời giải.

```tex
\vnthptsetup{density=balanced,unit=4pt}
```

Thay unit hoặc mật độ có thể đổi vị trí ngắt trang. Trong các biến thể demo hiện tại, compact có 26 trang và relaxed có 27 trang; không dùng số trang làm mục tiêu duy nhất cho các mật độ khác nhau.

## 5. Kiểm chứng

Đã biên dịch ba lượt và kiểm tra 23 trường hợp mới; thêm bốn mẫu đối chứng dùng nguồn Bước 3 cho phép đo khoảng cách. [Kết quả chi tiết](validation.json):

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
| compact | 26 | 157 |
| relaxed | 27 | 160 |
| spacing-proof | 3 | 12 |
| spacing-proof-compact | 3 | 12 |
| spacing-proof-relaxed | 3 | 12 |
| spacing-proof-unit5 | 3 | 12 |
| spacing-proof-custom | 3 | 12 |

Các kiểm tra đã qua:

- Không có cảnh báo, tràn hộp, thiếu ký tự hoặc thông báo cần chạy lại ở lượt ba của 23 trường hợp.
- Dữ liệu `.vndata` và tập đích câu hỏi/đáp án/lời giải của ba bản chính giống Bước 3; liên kết có đích hợp lệ và vùng bấm nằm trong trang.
- Các trang được bảo vệ giống từng điểm ảnh; vị trí các trang trắng bản in không đổi.
- Đo khoảng cách tiêu đề–nội dung trực tiếp trên PDF, thay vì chỉ kiểm tra tên hoặc giá trị biến.
- Khoảng cách đoạn thực tế tăng đúng thứ tự compact → balanced → relaxed, trong cả thân bài và lời giải.
- Thử unit=5pt: các khoảng cách tăng theo đơn vị mà không đổi font. Thử đổi mật độ ngay trong lời giải: dùng đúng khoảng cách lời giải và không làm thay đổi phần ngoài luồng.
- Hướng dẫn nhiều đoạn vẫn có khoảng cách giữa các đoạn đúng cấu hình; chỉ bỏ phần cộng dồn ở đoạn đầu.
- Các kiểm tra chuyển 2 → 1 → 2, ưu tiên phần/câu, bản đọc tuyến tính, nhãn lời giải ngắn cùng cột, tham chiếu qua công thức rộng, thực thi nội dung một lần và chú thích chân trang một lần tiếp tục qua.
- Các kiểm tra biên ngắt trang và nội dung dài của Bước 2 tiếp tục qua, đủ 38 đoạn Đúng/Sai và 44 đoạn lời giải dài cố ý đánh dấu short.
- Bản gói một tệp cho main.pdf giống bản mô-đun từng điểm ảnh và dữ liệu.
- Chạy thêm lượt bốn ở tám trường hợp trọng tâm: nhãn `.aux` và ảnh render không đổi so với lượt ba. [Bằng chứng hội tụ](convergence.json).
- Bộ chuẩn Bước 1 và bản chụp Bước 3 trong before được kiểm tra lại mã băm và giữ nguyên.

Đã xem ảnh cuối của các trang thay đổi ở ba bản chính và trang mẫu đo khoảng cách. Chưa thử in vật lý hoặc thay thế kiểm định PDF/UA/trình đọc màn hình. Những báo cáo validation cũ ở thư mục gói vẫn là hồ sơ của các đợt trước; kết quả hiện tại được lưu riêng tại đây.

## 6. Nguồn và đầu ra

Thay đổi ở các mô-đun foundation, config, questions, solutions, support và phần đầu của editorial, cùng README. Không đổi main.tex, dữ liệu đề, nội dung toán hay lựa chọn cột của Bước 3. Bản standalone được tạo lại tự động. [So sánh nguồn](source-changes.diff).

Ba PDF chính và nhật ký build tại thư mục gói đã được cập nhật. Các biến thể kiểm tra khác giữ trong after, không giả định tất cả PDF demo cấp gốc đều đã được tạo lại.

- before/: nguồn và ba PDF của Bước 3, giữ nguyên theo before-manifest.json.
- control/: bốn trang mẫu dùng nguồn Bước 3 để đối chứng phép đo.
- after/: các trường hợp mới đã biên dịch kiểm tra.
- standalone/: kiểm chứng bản gói một tệp.
- evidence/: ảnh trước/sau và các trang mẫu đo.
- build-cases.py, converge.py, validate.py: cách lặp lại kiểm chứng.

Bước 4 hoàn thiện nhịp khoảng cách. Độ mạnh màu/nền của Đúng/Sai và việc tinh chỉnh họ hộp hỗ trợ thuộc bước tiếp theo; hình thức hiện có vẫn được giữ.
