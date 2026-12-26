# `TeX-Compute Library` — Sổ tay Cốt lõi

- **Dùng độc lập:** `\usepackage{fastfunc}` (hoặc bất kỳ `fast*.sty`).
- **Dùng trong `tsbook`:** `\documentclass[compute={func,geo}]{tsbook}` (nạp lười, tự đồng bộ bảng màu theme).
- **Chỉ mở đúng 1 thẻ gói** trong `compute/<pkg>.md` khi cần tra danh sách Object & Field.

## Quy luật tên lệnh duy nhất (áp dụng cho cả 9 gói)
Mỗi gói có tiền tố `<P>` (xem bảng dưới) và tập đối tượng `<O>`:

1. **Định nghĩa / Giải / Vẽ đối tượng:**
   - `\<P>Define<O>{id=ten, <input>...}` — khai báo, chưa giải.
   - `\<P>Solve<O>{id=ten, [<input>...], [<solve-keys>...]}` — giải và lưu vào kho `ten.<field>`.
   - `\<P>Draw<O>{id=ten, [<draw-keys>...]}` — vẽ TikZ từ đối tượng đã giải.
2. **Đọc & In kết quả:**
   - `\<P>Print{from=ten.<field>, [decimals=2]}` — in trực tiếp ra tài liệu.
   - `\<P>Get{from=ten.<field>, into=\bien}` — gán vào macro `\bien`.
   - `\<P>Val{ten.<field>}` — phiên bản mở rộng được (dùng bên trong biểu thức/bảng).
3. **Quản trị & Cấu hình cục bộ:**
   - `\<P>Setup{decimals=..., locale=vi|en, on-error=error|warning|silent}`
   - `\begin{<P>Scope}[decimals=2] ... \end{<P>Scope}`
   - `\<P>Clear{id=ten}` hoặc `\<P>Clear{all=true}`, `\<P>Show{id=ten}`, `\<P>Export{id=ten}`

<!-- AUTO:BEGIN -->
## Bảng 9 gói tính toán (`TeX-Compute Library`)

| Gói (`\usepackage`) | Prefix | `compute=` trong `tsbook` | Đối tượng (`Object`) | Mô tả |
| :--- | :--- | :--- | :--- | :--- |
| `fastfunc` | `Calc` | `func` | `Function`, `Calculus`, `Curve`, `ODE` | Hàm số, giải tích, đường cong và phương trình vi phân thường |
| `fastgeo` | `Geo` | `geo` | `Point`, `Line`, `Circle`, `Triangle`, `Polygon`, `Conic`, `Transform`, `Solid` | Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối) |
| `fastgraph` | `Graph` | `graph` | `Graph`, `Path`, `Tree`, `Lattice` | Đồ thị, đường đi ngắn nhất, cây khung và đồ thị lưới |
| `fastlinalg` | `LP` | `linalg` | `System`, `Matrix`, `Region`, `Objective`, `Reaction` | Đại số tuyến tính và quy hoạch tuyến tính chính xác |
| `fastprob` | `Prob` | `prob` | `Count`, `Newton`, `Classical`, `Urn`, `IncExc`, `Events`, `Tree`, `Table`, `Distribution`, `RV` | Tổ hợp, xác suất và phân phối rời rạc |
| `fastseq` | `Seq` | `seq` | `Progression`, `Formula`, `Sum`, `Finance` | Cấp số, dãy số tổng quát, tổng riêng và toán tài chính |
| `fastset` | `Set` | `set` | `Finite`, `RealSet`, `Venn`, `Logic`, `Karnaugh` | Tập hợp hữu hạn, tập con của R, biểu đồ Venn, logic mệnh đề và bìa Karnaugh |
| `faststat` | `Stat` | `stat` | `Dataset`, `Grouped`, `Contingency`, `RV` | Thống kê mô tả, dữ liệu ghép nhóm, bảng chéo, hồi quy và biến ngẫu nhiên |
| `fasttrig` | `Trig` | `trig` | `Angle`, `Equation`, `Transform`, `Wave`, `Triangle` | Góc, phương trình, đồng nhất thức, hàm sóng và giải tam giác lượng giác |
<!-- AUTO:END -->

## Ví dụ 4 dòng chuẩn (giải → in → vẽ)
```latex
\CalcSolveFunction{id=f1, expr=x^2 - 2*x, range-spec={[-2,4]}}
Nghiệm: $\CalcPrint{from=f1.roots}$, cực trị: $\CalcPrint{from=f1.extrema}$.
\CalcDrawFunction{id=f1}
```

## Bẫy hay gặp
- Biểu thức có dấu `,` hoặc `=` hoặc `'` **bắt buộc bọc `{...}`**: `eq={y' = y}`, `range-spec={[-2,4]}`.
- **Không** gọi `\<P>Draw<O>` hoặc `\<P>Print` trước khi `id` đã được `Solve`.
- Giá trị `from=` luôn có dạng `id.field` (không có dấu `\`).
- Đặt `decimals` trong `Setup`/`Print` khi muốn làm tròn; bỏ qua để in chính xác.
- Muốn xem cú pháp từng Object: mở đúng `compute/<pkg>.md` (mỗi tệp < 950 token).
