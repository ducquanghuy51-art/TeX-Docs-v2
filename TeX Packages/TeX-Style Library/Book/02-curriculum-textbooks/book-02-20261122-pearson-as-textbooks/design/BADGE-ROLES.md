# C2 — Phân cấp nhãn

Ba vai trò nhãn trong `cp-badges`:

| Vai trò | Lệnh | Cách thể hiện | Nơi dùng |
|---|---|---|---|
| Cấu trúc | `\cpStructureLabel[<màu>]{<chữ>}` | Nền đặc, chữ trắng đậm, cỡ thân bài, góc vuông | Số mục, Example, Exercise, Mixed exercise, Summary và nhãn tiếp tục |
| Thông tin phụ | `\cpSecondaryLabel[<màu>]{<chữ>}` | Nền pha 6% màu với giấy, chữ màu đậm, viền pha 35%, góc nhỏ; chữ footnotesize | Links, Notation, Watch out, Hint, Problem-solving, Objectives, Prior knowledge, Challenge và tên phụ của ví dụ |
| Phân loại câu hỏi | `\cpQuestionBadge[<màu>]{<chữ>}` | Nền giấy, viền mảnh, chữ footnotesize; nằm ngoài lề số câu | P, E, E/P |

Nhấn mạnh vẫn thuộc về tên mục và nội dung toán. Nhãn phụ có chữ nhỏ hơn và bỏ mảng màu đặc, không chỉ đổi màu sắc. Huy hiệu câu hỏi giữ chữ P/E/E/P nên vẫn phân biệt khi in xám.

## Tương thích và cấu hình

- Các tên cũ `\cpRectBadge`, `\cpPill`, `\cpMarginBadge` nhận cùng đối số và lần lượt gọi ba vai trò mới. Màu tùy chọn và màu Review vẫn được chuyển tiếp.
- `\cpPill` hiện theo kiểu nhãn phụ mới; đây là thay đổi hình thức có chủ đích, không cam kết khớp hình cũ. `\cpPillRad` vẫn được khai báo cho nguồn cũ nhưng nhãn phụ mới dùng `\cpRadiusSmall`.
- Vai trò chữ: `\cpStructureLabelFont`, `\cpSecondaryLabelFont`, `\cpQuestionBadgeFont`. Nhãn phụ và huy hiệu dùng 8,8 TeX pt khi thân bài là 11 pt.
- Nhãn phụ giữ chiều cao tối thiểu `\cpPillH=5.5mm` để bảo toàn phần chừa phía trên hộp; phần đệm ngang dùng `\cpSecondaryLabelPad=2mm`, viền `\cpRuleFine=0.5pt`, góc `\cpRadiusSmall=1.2mm`.
- Huy hiệu dùng `\cpMarginBadgeH=4.2mm`, chiều rộng tối thiểu `\cpQuestionLabelW=5.5mm`, góc `\cpQuestionBadgeRadius=0.7mm`, viền `\cpRuleFine`. E/P được phép rộng hơn tối thiểu theo chữ thực tế. Khe tới số câu và số thứ tự câu không đổi.
- Tab số trang vẫn là thành phần điều hướng riêng, không thu nhỏ theo huy hiệu câu hỏi.

Màu mặc định của chữ nhãn phụ có tương phản sRGB danh nghĩa 5,63:1 (xanh), 8,27:1 (nâu), 7,28:1 (tím) với nền nhãn mới. Không coi đường viền nhạt là dấu hiệu duy nhất để truyền thông tin. Màu tùy chọn do tài liệu cung cấp cần kiểm tra riêng; tỷ lệ màn hình không thay thế bản in thử.

Chỉnh nguồn mô-đun rồi chạy `build-sty.ps1` để đồng bộ gói đơn tệp. Bản thử một trang: `tests/visual/labels.tex`. Bằng chứng: `validation/C2-2026-11-05/README.md`.


## Điều chỉnh Links ở C3

Môi trường Links chuyển sang chữ nội tuyến trong panel kiến thức, bỏ nhãn nổi. API \cpSecondaryLabel{Links} vẫn tạo nhãn phụ như trước; các thành phần khác trong bảng giữ vai trò C2. Xem [KNOWLEDGE-PANELS.md](KNOWLEDGE-PANELS.md).


## Điều chỉnh chú thích ở C4

Notation, Watch out, Hint và Problem-solving chuyển sang nhãn nội tuyến và hình thức riêng. Các lệnh nhãn phụ của C2 vẫn được giữ cho cách gọi trực tiếp, Challenge và nhãn tùy chọn. Xem [CALLOUT-ROLES.md](CALLOUT-ROLES.md).
