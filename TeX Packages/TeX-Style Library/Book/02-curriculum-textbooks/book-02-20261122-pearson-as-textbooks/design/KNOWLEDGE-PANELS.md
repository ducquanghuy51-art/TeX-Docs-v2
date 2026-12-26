# C3 — KeyPoint và Links

Hai thành phần kiến thức dùng chung kiểu `cp/knowledge-panel` trong `modules/cp-boxes.sty`:

- Nền `cpKnowledgeFill` (`#EDF5F7`), chữ `cpText`.
- Một nét bên trái dày `\cpRuleOutline` (0,6 pt), màu `cpStructure!55!cpPaper`.
- Không khung bao, không hai đường ngang trên/dưới, góc vuông.

Nền và khoảng trắng xác định vùng kiến thức; nét trái chỉ là điểm neo nhẹ. Không dựa riêng vào nét nhạt để truyền thông tin. KeyPoint vẫn dùng gạch đầu dòng vuông, chữ đậm và công thức do tác giả cung cấp. Links có chữ “Links” trong vùng nội dung thay cho một nhãn nổi có khung riêng.

## Cách dùng được giữ

```tex
\begin{KeyPoint}
  \begin{itemize}
    \item $\mathrm{i}^2=-1$.
  \end{itemize}
\end{KeyPoint}

\begin{Links}[i][0.6\linewidth]
  Compare with the discriminant of a quadratic equation.
\end{Links}
```

- `KeyPoint` tiếp tục nhận khóa tcolorbox tùy chọn và cho phép ngắt qua trang.
- `Links` giữ chế độ `i` (độc lập), `f` (thả nổi) và chiều rộng tùy chọn. Chế độ `f` đặt trước đoạn cần quấn, tránh bên trong danh sách/hộp như quy ước wrapfig hiện có.
- `\cpSideBySide{...}{Links}{...}` và `\cpCalloutBox{Links}` dùng cùng kiểu mới. Cách gọi `\cpCallout{Links}` cũng đi qua cùng bộ chọn kiểu.
- Links vẫn là hộp ngắn không ngắt trang. C3 không bổ sung cơ chế tiếp tục cho một Links dài hơn trang.

KeyPoint giữ đệm ngang 4 mm và dọc 3 mm. Links giữ đệm ngang 3 mm cho cột chú giải hẹp, đệm trên/dưới 3 mm; chữ “Links” dùng `\cpSecondaryLabelFont`, thân chú thích giữ small. Phần chừa nửa chiều cao pill được bỏ riêng cho Links ở cả ba cách bố trí, vì không còn nhãn nổi. Các callout khác tiếp tục giữ khoảng chừa đó cho tới C4.

`cpKnowledgeFill` không đổi để tránh đổi màu Summary/Objectives ngoài phạm vi C3. Bảng nhãn C2 vẫn áp dụng cho các thành phần khác; gọi trực tiếp `\cpSecondaryLabel{Links}` vẫn tạo một nhãn phụ theo API, còn môi trường Links dùng chữ nội tuyến theo thiết kế C3.

Nguồn mô-đun và gói đơn tệp đồng bộ qua `build-sty.ps1`. [Báo cáo kiểm chứng](validation/C3-2026-11-05/README.md).


## Sau C4

Bốn callout giải thích mặc định cũng bỏ nhãn nổi và phần chừa tương ứng. KeyPoint/Links tiếp tục dùng thiết kế C3. Nhãn tùy chọn ngoài các loại mặc định vẫn giữ kiểu C2; xem [CALLOUT-ROLES.md](CALLOUT-ROLES.md).
