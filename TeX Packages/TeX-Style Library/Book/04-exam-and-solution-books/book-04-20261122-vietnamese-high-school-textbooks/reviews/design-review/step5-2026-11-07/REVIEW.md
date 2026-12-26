# Bước 5 — Làm nhẹ Đúng/Sai, thống nhất hộp hỗ trợ

Hoàn thành ngày 07/11/2026. Giữ ngôn ngữ thiết kế hiện tại: phối chữ, cỡ chữ nội dung, bảng màu chủ đạo, bìa, lề trang, phiếu học tập và hệ thống tiêu đề. Thay đổi tập trung vào hình thức lời giải Đúng/Sai và họ thành phần hỗ trợ.

## 1. Kết quả chính

| Bản | Bước 4 → Bước 5 |
|---|---|
| Màn hình | 26 → 26 trang |
| In hai mặt | 34 → 34 trang |
| Đọc tuyến tính | 26 → 25 trang |

Dữ liệu đề, đáp án và tập đích liên kết không đổi. Số trang tham chiếu trong mục lục và điều hướng được cập nhật theo bản mới. Bản in giữ nguyên các trang trắng và chính sách mở bên phải. Không giảm cỡ chữ nội dung để lấy thêm chỗ.

[Đúng/Sai trước](evidence/before-main-17.png) · [Sau](evidence/after-main-17.png) · [Họ hỗ trợ trước](evidence/before-main-24.png) · [Sau](evidence/after-main-24.png).

## 2. Lời giải Đúng/Sai nhẹ hơn

Mặc định mới dùng nhãn chữ màu đậm, trầm trên nền rất nhạt:

- Bỏ mảng nền đặc ở nhãn; vẫn có ký hiệu a), b), c), d) và chữ ĐÚNG/SAI.
- Giữ xanh/đỏ như tín hiệu phụ với sắc độ trầm hơn; không dùng màu làm cách phân biệt duy nhất.
- Nền mỗi ý pha 2% màu trạng thái trên trắng, không có khung bao quanh.
- Nét bên dùng `rule`, mặc định 0,45 pt, thay cho nét nhấn 2 pt.
- Nhãn theo vai trò meta, mặc định 9 pt; nhãn dễ đọc hơn dù diện tích màu đậm giảm mạnh.
- Lề chữ 8 pt; đệm trên/dưới 4 pt; nhịp nhóm nhỏ vẫn được giữ riêng.
- Các nhãn tiếp nối “Câu … (tiếp)” và phần tiếp của một ý dài vẫn hoạt động, với màu chữ đậm hơn để đọc rõ trên các theme.

Đây là tinh chỉnh phần lời giải; hình thức câu hỏi và ô chọn Đúng/Sai của học sinh được giữ.

## 3. Hai kiểu nhãn đã kiểm tra

### plain — mặc định đã chọn

Nhãn chữ không nền đặc, phù hợp chuỗi nhiều ý liên tiếp và phong cách tiết chế của bộ sách.

```tex
\vnthptsetup{tf-label-style=plain}
```

[Trang mẫu plain](evidence/support-proof-1.png) · [PDF mẫu](after/support-proof.pdf).

### softbadge — giữ cảm giác nhãn, dùng nền nhẹ

Nhãn có nền pha 7% màu trạng thái và chữ đậm màu trầm; không dùng chữ trắng trên mảng màu đặc. Cùng cỡ chữ và cùng dữ liệu với plain.

```tex
\vnthptsetup{tf-label-style=softbadge}
```

[Trang mẫu softbadge](evidence/support-proof-softbadge-1.png) · [PDF demo đầy đủ với softbadge](after/main-softbadge.pdf).

Cả hai kiểu được kiểm tra ở bản màu và bản in. Bản chính giao ở thư mục gói dùng plain.

## 4. Một họ hỗ trợ, có phân cấp chức năng

Hướng dẫn, Nhận xét, Lưu ý và Mẹo máy tính dùng một bộ dựng chung:

| Thuộc tính | Quy tắc mặc định |
|---|---|
| Lề chữ trái/phải | 2 đơn vị = 8 pt |
| Đệm trên/dưới | 1,5 đơn vị = 6 pt |
| Tiêu đề → nội dung | 0,75 đơn vị = 3 pt |
| Trước/sau khối | 2 / 1 đơn vị = 8 / 4 pt |
| Chữ tiêu đề | Cùng vai trò meta, chữ không chân đậm |
| Hình học nền | Không có khung bao, góc vuông, nền nhẹ hoặc trắng |

Các vai trò vẫn có tín hiệu riêng:

- Hướng dẫn: nền trắng, mũi tên, nội dung nghiêng.
- Nhận xét: nền trắng, tiêu đề rõ, nội dung thường.
- Lưu ý: nền 3% màu cảnh báo trầm và nét bên 0,9 pt, đậm hơn các ghi chú thường.
- Mẹo máy tính: giữ biểu tượng máy tính, nền nhẹ theo theme và nét bên 0,45 pt.

Hướng dẫn/Nhận xét vẫn có hình thức mở, nhưng nội dung được đưa về cùng lề với hai khối còn lại. Trước thay đổi, chữ Nhận xét bắt đầu lệch khoảng 8 pt so với Lưu ý/Mẹo máy tính; sau thay đổi, điểm đặt chữ thường ở ba vai trò này khớp nhau. Chữ nghiêng của Hướng dẫn giữ độ nhô quang học nhỏ của font.

Khoảng cách tiêu đề–nội dung đã hoàn thiện ở Bước 4 được bảo toàn. Đoạn thứ hai trở đi giữ khoảng cách đoạn của ngữ cảnh gọi, kể cả khi người dùng đặt khoảng cách riêng. Khối lời giải giáo viên dùng cùng kiểu cơ sở nhưng giữ lề của cấp nội dung mẹ.

## 5. Bản màu, đơn sắc và độ rõ chữ

Màu trạng thái/cảnh báo được cập nhật khi chọn theme, kể cả khi đổi sau khi nạp gói bằng `vnthptsetup` hoặc `vnthptsettheme`. Bản in và theme monochrome dùng màu xám cho các vai trò hỗ trợ; chuyển lại theme màu khôi phục màu trạng thái tương ứng.

Đã kiểm tra các trang mẫu theo chuỗi theme màu → monochrome → forest, cùng ocean/crimson/forest và hai kiểu nhãn ở chế độ in. Chữ và nền phía sau từng nhãn/tiêu đề được đọc trực tiếp từ PDF để tính tương phản.

Tỷ lệ tương phản nhỏ nhất đo được trong các mẫu hỗ trợ là **6.71:1**. Đây là phép kiểm tra các thành phần mẫu, không phải chứng nhận toàn bộ sách đạt chuẩn tiếp cận.

[Bản in plain](evidence/support-proof-print-1.png) · [Bản in softbadge](evidence/support-proof-print-softbadge-1.png) · [Theme monochrome trên màn hình](evidence/support-proof-2.png).

## 6. Kiểm chứng

Đã biên dịch ba lượt cho 30 trường hợp mới, biên dịch bản gói một tệp để đối chiếu và hai mẫu đối chứng với nguồn Bước 4. [Kết quả chi tiết](validation.json):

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

Các kiểm tra đã qua:

- Không có cảnh báo, tràn hộp, thiếu ký tự hoặc thông báo cần chạy lại ở lượt ba của 30 trường hợp.
- Dữ liệu `.vndata` và tập đích câu hỏi/đáp án/lời giải của ba bản chính giống Bước 4. Liên kết có đích hợp lệ và vùng bấm nằm trong trang.
- Số lần xuất hiện của ĐÚNG/SAI trong bản chính và biến thể softbadge giống bản trước; không mất ý khi thay nhãn.
- Nội dung đề bài, bìa và phiếu học tập được bảo vệ. Trong bản đọc, các số trang điều hướng được cập nhật; phần thân trang đề có tham chiếu thay đổi vẫn giống ảnh trước.
- Lề các khối hỗ trợ, khoảng cách tiêu đề–nội dung và cỡ nhãn được đo trên PDF thực tế; giữ nhịp ba mật độ, unit=5pt và khoảng cách đoạn tùy chỉnh.
- Đo màu chữ và nền thực phía sau để kiểm tra tương phản. Trong bản in và trang monochrome, cả chữ và nền các vai trò hỗ trợ đều là xám; chuyển về theme màu khôi phục được màu.
- Các kiểm tra chuyển cột, ưu tiên phần/câu, bản đọc một cột, nhãn lời giải ngắn cùng cột, tham chiếu qua công thức rộng, bộ đếm thực thi một lần và chú thích chân trang một lần tiếp tục qua. Gợi ý thuộc cùng luồng cột; phần chữ bên trong dùng lề hộp chung.
- Các kiểm tra biên ngắt trang và lời giải dài tiếp tục qua, đủ 38 đoạn Đúng/Sai và 44 đoạn lời giải dài đánh dấu short. Nhãn tiếp nối được giữ khi ngắt giữa các ý hoặc trong một ý dài.
- Poppler ở chế độ thường và raw cho 12 marker câu hỏi/phương án/lời giải xuất hiện đúng một lần, đúng thứ tự; giữ văn bản thay thế Unicode của công thức và các từ trạng thái. [Kết quả thứ tự đọc](reading-order.json).
- Bản gói một tệp cho main.pdf giống bản mô-đun từng điểm ảnh và dữ liệu.
- Lượt bốn của 10 trường hợp trọng tâm có nhãn `.aux` và ảnh render giống lượt ba. [Bằng chứng hội tụ](convergence.json).
- Bộ chuẩn Bước 1 và bản chụp Bước 4 trong before giữ nguyên mã băm.

Đã xem ảnh cuối của các trang thay đổi, hai kiểu nhãn, bản đơn sắc và các hộp hỗ trợ. Chưa thử in vật lý hoặc kiểm định bằng trình đọc màn hình/PDF/UA. Các báo cáo validation cũ ở thư mục gói vẫn là hồ sơ trước đó; kết quả mới được lưu riêng tại đây.

## 7. Nguồn và đầu ra

Thay đổi tập trung ở `vnthptbook-support.code.tex` (bộ dựng và kiểu nhãn), `vnthptbook-config.code.tex` (lựa chọn kiểu nhãn), `vnthptbook-foundation.code.tex` (đồng bộ palette khi đổi theme) và README. Không đổi main.tex, nội dung toán, dữ liệu đề hoặc chính sách cột. Bản standalone được tạo lại tự động. [So sánh nguồn với Bước 4](source-changes.diff).

Ba PDF chính và nhật ký build tại thư mục gói đã được cập nhật. Các biến thể kiểm tra, gồm softbadge, được giữ riêng trong after; không giả định mọi PDF demo cấp gốc đều đã được tạo lại.

- before/: nguồn và ba PDF của Bước 4, theo before-manifest.json.
- control/: hai mẫu đối chứng dùng nguồn Bước 4.
- after/: 30 trường hợp mới và nguồn dùng để kiểm tra.
- standalone/: kiểm tra bản gói một tệp.
- evidence/: ảnh trước/sau, hai kiểu nhãn và các theme.
- build-cases.py, converge.py, validate.py: cách lặp lại các kiểm tra chính.

Bước 5 hoàn thiện độ nhấn của Đúng/Sai và tính nhất quán của họ hỗ trợ, giữ các tín hiệu chức năng và hình thức thiết kế của bộ sách.
