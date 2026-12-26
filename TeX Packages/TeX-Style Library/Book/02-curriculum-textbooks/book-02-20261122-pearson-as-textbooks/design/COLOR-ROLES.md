# Hệ màu theo vai trò — B1/B2

Ngày: 05/11/2026. B1 khai báo màu; B2 đã áp dụng vào các thành phần. Gói đơn tệp và các mô-đun được đồng bộ.

## Bảng màu mới

| Tên màu | HEX | Vai trò | Vị trí sử dụng từ B2 |
|---|---|---|---|
| `cpPaper` | `#FFFFFF` | Nền trung tính | Nền trang, vùng lời giải và các vùng nội dung không cần tô màu |
| `cpText` | `#1B2C32` | Chữ chính và công thức | Thân bài, đề bài, phép tính, nội dung KeyPoint |
| `cpTextMuted` | `#34525C` | Chữ phụ | Mô tả phụ, thông tin điều hướng ít ưu tiên, chú thích phụ |
| `cpStructure` | `#006B80` | Cấu trúc và định hướng | Tiêu đề chương/mục, nhãn Example/Exercise/Summary, đầu trang, số trang và liên kết |
| `cpKnowledgeFill` | `#EDF5F7` | Nền kiến thức và liên hệ | KeyPoint, Links và Objectives; không tô toàn bộ ví dụ chỉ vì cùng màu xanh |
| `cpExplanationFill` | `#FFF4DC` | Nền giải thích | Hộp chú giải bước giải, Hint, Notation và hỗ trợ giải bài |
| `cpExplanationText` | `#60430D` | Chữ trên nền giải thích | Nội dung và nhãn chữ phù hợp trong vùng vàng nhạt; không dùng chữ trắng trên cam sáng |

Các vị trí trong cột cuối đã được áp dụng ở B2. Màu chỉ mô tả chức năng; không tự quy định cỡ chữ, viền, bo góc hoặc bố cục.

## Cách áp dụng B2

- KeyPoint, Links, Objectives và Summary dùng `cpKnowledgeFill`, chữ `cpText`, nhấn bằng `cpStructure`.
- Notation, Watch out, Hint, Problem-solving và chú giải bước giải dùng `cpExplanationFill`/`cpExplanationText`. Pill của nhóm giải thích dùng nền nâu đậm, chữ `cpPaper`; pill Links/Objectives dùng nền teal, chữ `cpPaper`.
- WorkedExample dùng nền trung tính `cpPaper`; vẫn giữ đầy đủ cấu trúc hộp, khoảng cách, viền và cơ chế ngắt. Thanh Method dùng chữ nâu đậm trên vàng nhạt thay cho trắng trên cam sáng. Đường nối giữ nguyên kích thước và vị trí, đổi sang màu giải thích.
- Tiêu đề, đầu trang, tab số trang, Exercise/Mixed exercise và huy hiệu mặc định dùng `cpStructure`. Điểm số phụ dùng `cpTextMuted`.
- Review mặc định chuyển sang `cpStructure`; tùy chọn `reviewcolor=<tên màu>` điều khiển tiêu đề, số Review và huy hiệu trong phần Review. Đã kiểm tra với `reviewcolor=cpPurple`. Tên màu cũ vẫn dùng được khi chỉ định tường minh.
- Challenge giữ họ tím hiện tại để xử lý riêng ở E3; chữ trắng trên tím vẫn đủ tương phản. Biểu tượng cấm máy tính giữ dấu cấm đỏ. Các gradient trang mở chương/Review chỉ đổi sắc màu, chưa bị loại bỏ; thay cấu trúc thuộc D2/E5.
- Các lựa chọn màu tùy chỉnh của người dùng vẫn được chấp nhận; kết quả tương phản mặc định không bảo đảm cho mọi màu tùy chỉnh.

## Tương phản đã kiểm tra ở B2

| Chữ / nền | Tỷ lệ RGB danh nghĩa |
|---|---|
| `cpText` / `cpPaper` | 14,45:1 |
| `cpTextMuted` / `cpPaper` | 8,37:1 |
| `cpPaper` / `cpStructure` | 6,15:1 |
| `cpText` / `cpKnowledgeFill` | 13,08:1 |
| `cpStructure` / `cpKnowledgeFill` | 5,57:1 |
| `cpExplanationText` / `cpExplanationFill` | 8,34:1 |
| `cpPaper` / `cpExplanationText` | 9,11:1 |
| `cpStructure` / `cpExplanationFill` | 5,63:1 |
| `cpPaper` / `cpPurple` | 8,02:1 |

Đã xem lại bộ ảnh màu và xám. Đây là tính toán cho màu RGB và kiểm tra PDF, không phải đo bản in hoặc chứng nhận cho mọi cách phối màu. Toàn bộ các cặp chữ/nền mặc định được kiểm tra đạt ít nhất 4,5:1.

## Tương thích các tên cũ

| Tên đang có | Giá trị được giữ trong B1 | Hướng xử lý khi chuyển thành phần ở B2 |
|---|---|---|
| `cpBlue` | `#0072BC` | Chuyển các sử dụng cấu trúc phù hợp sang `cpStructure` |
| `cpLightBlue` | `#EDF6FC` | Phân biệt vùng kiến thức và nền trang; không thay tất cả bằng một phép ánh xạ |
| `cpOrange` | `#F39200` | Tách nền nhãn, đường nối và tín hiệu nhấn; không ánh xạ tất cả thành màu chữ |
| `cpCream` | `#FFF7D6` | KeyPoint sang nền kiến thức; chú giải sang nền giải thích |
| `cpPurple` | `#7030A0` | Giữ tương thích; quyết định riêng cách nhấn Challenge ở bước liên quan |
| `cpPurpleFill` | `#F4EEF8` | Giữ tương thích; không đổi ngầm thành nền kiến thức |
| `cpReviewOrange` | `#E35205` | Giữ tương thích với tên màu công khai và tùy chọn hiện có |

B1 thêm tên màu, không đổi giá trị các tên cũ, không thay màu mặc định của thành phần và không đổi tùy chọn `reviewcolor`. Chưa tạo alias cũ → mới vì các tên như `cpOrange`/`cpCream` đang phục vụ nhiều vai trò khác nhau; alias toàn cục lúc này sẽ áp dụng giao diện B2 ngoài phạm vi B1.

## Cách sử dụng

Sau khi nạp gói, các màu mới có thể dùng với `\color{cpText}`, `\textcolor{cpStructure}{...}` hoặc các khóa màu của tcolorbox. Chỉ định theo vai trò của phần nội dung, không theo tên màu nhìn thấy ở phiên bản cũ.

Thay đổi HEX của tên vai trò ảnh hưởng thành phần đang dùng tên đó. xcolor không tự coi các tên cũ là liên kết động đến tên mới. Khi đổi màu, cần kiểm tra lại từng cặp chữ/nền thực tế.

Các giá trị này dành cho thiết kế RGB; chưa phải thông số CMYK, màu mực in hoặc chứng nhận tương phản cho mọi cách phối.
