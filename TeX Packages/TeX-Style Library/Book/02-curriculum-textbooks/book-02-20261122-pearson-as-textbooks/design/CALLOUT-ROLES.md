# C4 — Bốn vai trò chú thích

Thiết kế tại `modules/cp-boxes.sty` dùng chung họ màu giải thích đã có, phân biệt bằng chữ và hình thức:

| Loại | Dấu hiệu | Nền / nét |
|---|---|---|
| Notation | Nhãn đứng, đậm, yên tĩnh | Nền giấy; một nét trái 0,5 pt pha 35% nâu |
| Watch out | Tam giác chấm than và nhãn đậm | Nền vàng nhạt; nét trái nâu 1 pt |
| Hint | Mũi tên hướng tới bước tiếp, nhãn nghiêng | Nền vàng nhạt; không viền |
| Problem-solving | Nhãn đậm chỉ chiến lược | Nền giấy; nét trái nâu 0,6 pt đứt |

Nhãn chữ luôn được giữ. Ký hiệu và kiểu nét bổ sung phân biệt khi in xám; không dùng một màu mới cho mỗi loại. Không vẽ khung bao hoặc nhãn nổi cho bốn loại mặc định.

## Chữ, khoảng cách và thông số

- Thân chú thích giữ `small`, chữ `cpExplanationText`; tiêu đề giữ cấp nhãn phụ `\cpSecondaryLabelFont`. Riêng Hint đổi tiêu đề sang nghiêng thường, không đổi phần nội dung.
- Phần đệm trên/dưới 3 mm; ngang 3 mm. Khe sau nhãn dùng `\cpRowSep`, ngoài khoảng đoạn theo cơ chế hộp hiện có.
- Các độ dày lấy từ hệ B6: `\cpRuleFine`, `\cpRuleOutline`, `\cpRuleThick`.
- Kích thước tam giác `\cpCalloutIconSize=3.2mm` nằm ở core. Hình vẽ dùng TikZ, không cần font biểu tượng ngoài.
- Năm nhãn mặc định (gồm Links của C3) không còn phần chừa nửa pill trong cách đặt độc lập/cạnh nội dung/thả nổi. Nhãn tùy chọn ngoài danh sách vẫn giữ kiểu chung cũ và phần chừa nhãn nổi.

## API được giữ

```tex
\begin{WatchOut}[i][0.6\linewidth]
  Remember both roots.
\end{WatchOut}

\begin{Hint}[f][0.4\textwidth]
  Multiply by the conjugate.
\end{Hint}

\cpSideBySide{Solve the equation.}{Problem-solving}{Compare real and imaginary parts.}
```

`Notation`, `WatchOut`, `Hint`, `ProblemSolving` giữ chế độ `i`/`f` và chiều rộng tùy chọn. `cpCallout`, `cpCalloutBox` và `cpSideBySide` chọn cùng kiểu khi nhãn là `Notation`, `Watch out`, `Hint`, `Problem-solving`. Chuỗi nhãn có phân biệt hoa/thường như bộ chọn Links trước đây.

Nhãn khác, ví dụ `Custom note`, tiếp tục là callout khung bo tròn với nhãn phụ nổi của C2. Challenge, chú giải hàng giải và KeyPoint/Links không đổi thiết kế trong C4.

Các callout vẫn là hộp ngắn không ngắt qua trang; chế độ thả nổi phải đặt trước đoạn, ngoài danh sách/hộp như quy ước wrapfig. C4 chưa giải quyết việc giữ một cảnh báo với đoạn nguồn tại điểm ngắt trang hoặc một callout dài hơn trang.

Xem [báo cáo và ảnh kiểm chứng](validation/C4-2026-11-07/README.md). Sửa mô-đun rồi dựng lại gói đơn tệp bằng `build-sty.ps1`.
