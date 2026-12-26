# PHẦN 7/N: Glossary, Acknowledgements, Index · Delta trên SCL v6 → SCL v7 (chế độ DELTA)

**Cơ sở đo**
- 21 trang. Ảnh 1569×2032 px; `bp = px × 0.39006` (CAL-A, vẫn là giả thuyết). Ảnh trùng từng byte với trang tương ứng của sách đầy đủ.

| File | Trang sách | Ghi chú |
|---|---|---|
| 8. Glossary | 565–580 | Đủ A–Z cho cả hai cấp độ |
| 9. Acknowledgements | 581–582 | |
| 10. Index | 583–585 | **Chỉ tới mục "farad (F)"** (đầu vần F), nên file là một phần của Index |

- Ba trang mở (565, 581, 583) đều là recto. L₀ = 132 (recto) hoặc 165.5 (verso).

---

## A. Giải mã Watchlist

| WL | Trạng thái | Kết quả |
|---|---|---|
| WL-19 Backmatter | **[RESOLVED]** | CMP-49..56. Vần G–Z của Index chưa thấy, nhưng không dự kiến có thành phần mới `[HYPOTHESIS]`. |
| WL-02 Font, tracking | [OPEN] (thu hẹp) | Tracking co giãn theo đoạn đã có bằng chứng đo (CF-30). Tên font vẫn chưa rõ. |
| WL-29 Dấu hiệu AHL | [OPEN] | Glossary chia *Standard level* (Ch 1–8) và *Higher level* (Ch 9–12). Điều này xác nhận cấu trúc, không cho biết dấu hiệu trong thân chương. |
| WL-01, 05, 20, 27, 28, 30, 32, 34, 35, 36, 37, 38 | [OPEN] | Phần này không có dữ liệu mới. |

---

## B. Nhật ký Delta

## §1. Geometry và nhịp dọc

### [PROMOTED] PAGE-07 (2 cột) dùng cho Glossary
Gốc cột 0 và 651–653 px, khớp lưới đáp án thi: EXACT (px).

### [PROMOTED] PAGE-06 (3 cột) dùng cho Index
Gốc cột: verso 166 / 600–601 / 1034; recto 133 / 567 / 1001. Bước 434–435 px: EXACT (px).

### [PROMOTED] PAGE-02 (cột chữ 394.5 bp) dùng cho Acknowledgements
Chữ bắt đầu ở 389–391 (recto) và 423–425 (verso), dài nhất tới 1436. **Một cột, cột lề để trống.**

### [PROMOTED] PAGE-04: chiều cao cột đầy
- Glossary: baseline đầu **198**, baseline cuối của cột đầy **1912**, nét thấp nhất **1917** (lặp lại ở nhiều trang).
- Khoảng 1714 px ứng với 60 bước 28.57 px, tức **61 dòng mỗi cột** ở leading 11.12 bp.
- `\textheight ≈ 679 bp` giữ nguyên `[ESTIMATED]`.
- **LaTeX:** `multicols*` cùng `\raggedcolumns`. Dùng `multicols` thường sẽ **cân cột** ở trang cuối, khác bản gốc.

### [NEW] Nhịp dọc (px)
| ID | Chuyển tiếp | px | bp | Trạng thái |
|---|---|---|---|---|
| VR-47 | Leading Glossary và Index, **không có khoảng giữa mục** | 28–29 | **11.12** | EXACT |
| VR-48a | Tiêu đề mở → tiêu đề cấp độ (Glossary) | 80 | 31 | EXACT |
| VR-48b | Tiêu đề cấp độ → baseline đầu trong hộp ghi chú | 75 | 29 | EXACT (2 mẫu) |
| VR-48c | Đáy hộp → chữ cái đầu | 54 (565) và 44 (577) | 21 / 17 | ESTIMATED |
| VR-49a | Index: dòng trước → chữ cái đầu vần | 45–49 (một mẫu 40) | ≈18.5 | ESTIMATED |
| VR-49b | Index: chữ cái → mục đầu | 35–39 (một mẫu 45) | ≈14.5 | ESTIMATED |
| VR-50a | Ack: tiêu đề mở → tiêu đề phụ | 82 | 32 | EXACT |
| VR-50b | Ack: tiêu đề phụ → dòng đầu | 45–46 | 17.7 | EXACT |
| VR-50c | Ack: leading; giữa hai đoạn | 31–32; 60–61 | 12.1; **+11.5** (xấp xỉ một dòng trống) | EXACT |
| VR-50d | Ack: dòng cuối → tiêu đề phụ kế | 81 | 31.6 | EXACT |

Khác với Answers (VR-45: +1 bp giữa mục), Glossary và Index **không cộng thêm** giữa mục.

## §2.1 Màu
- **[REFINED] COL-19** #FFFBC1: ngoài ToK Link còn dùng làm nền hộp ghi chú của Glossary (CMP-52). Đo được đúng #FFFBC1.
- **[PROMOTED] COL-02:** tiêu đề mở, tiêu đề cấp độ (#6E6F73), chữ cái Index, rule và folio (#6D6E73). GR-23 (backmatter không dùng màu chương) nay đúng cho cả 4 phần backmatter. Hộp vàng là màu chức năng, không phải màu chương.

## §2.2 Chữ (cỡ của font thay thế)

| Thẻ | ID | Thông số | Mốc | Trạng thái |
|---|---|---|---|---|
| [PROMOTED] | TYP-ANS-BODY, đổi tên khái niệm thành **TYP-REF-BODY** (giữ ID cũ) | EBG 9.75 / 11.12. Dùng cho đáp án và Glossary | Dòng ghi chú khớp 9.76 | ESTIMATED, 2 phần |
| [NEW] | TYP-GL-TERM | Serif đậm cỡ REF-BODY (thử EBG SemiBold). Ký hiệu đại lượng đậm nghiêng | | HYPOTHESIS (độ đậm) |
| [NEW] | TYP-GL-LEVEL | SSP Bold ≈20.1, COL-02 | "Standard level" 20.03; "Higher level" 20.22 | ESTIMATED |
| [NEW] | TYP-GL-LETTER | Sans Bold ≈10, đen | cap 17 px | ESTIMATED |
| [NEW] | TYP-IDX | SSP Regular **8.2** / 11.12 | 4 mục khớp 8.18–8.22; một mục 7.97 | ESTIMATED, dựng thử |
| [NEW] | TYP-IDX-LETTER | Sans Regular ≈11.8, COL-02 | cap 20 px | ESTIMATED |
| [NEW] | TYP-BM-SUB | Sans Bold ≈14, đen. Cùng cỡ H-FM nhưng **đậm** | "Photo credits" 14.07 | ESTIMATED |
| [PROMOTED] | TYP-BODY | Acknowledgements dùng đúng thân bài: đo 10.74 / 12 | | ESTIMATED, thêm phần |

### [CONFLICT] CF-29 · Cỡ khớp rộng của TYP-BM-TITLE không cố định
| Tiêu đề | Cỡ khớp rộng (bp) |
|---|---|
| Answers (4 dòng) | 25.32–25.60 |
| Acknowledgements | 25.15 |
| Glossary | 24.37 |
| Index | 24.05 |

- **Nguyên nhân:** từ ngắn (Index, Glossary) cho cỡ nhỏ hơn. Có thể do tracking, hoặc do chênh advance width giữa font thay thế và font gốc `[HYPOTHESIS]`.
- **Quy tắc:** token giữ một cỡ mặc định 25 bp, có tham số `scale` cho từng tiêu đề.

## §3.12 Trang mở backmatter

### [CONFLICT] CF-28 (thay quy tắc của CF-24) · Vị trí ngang của tiêu đề mở
- **Quan sát:** Acknowledgements đặt tiêu đề ở **cột chữ** (mực x = 391, recto), không sát mép khối như Answers, Glossary, Index. Không trang nào có khối xám CMP-01.
- **Nguyên nhân:** tiêu đề đi theo gốc của lưới thân ngay dưới nó `[ESTIMATED]`.
- **Quy tắc thống nhất, đúng cho mọi trang mở không phải chương đã thấy:**

| Trang mở | Lưới thân | Gốc tiêu đề | Khối CMP-01 |
|---|---|---|---|
| Contents, Introduction | cột chữ | cột chữ | có |
| Acknowledgements | cột chữ | cột chữ | không |
| Answers, Glossary, Index | nhiều cột toàn khối | mép khối | không |

- **[REFINED] CMP-42:** thêm tham số `origin=block|text`. Baseline 227 trùng ở cả ba phần mới. Header, folio, footer đều ẩn (3/3).

## §3.2 Header

### [REFINED] CMP-11
| Phần | Verso | Recto |
|---|---|---|
| Glossary | `Glossary` | `Glossary` |
| Index | `Index` | `Index` |
| Acknowledgements | `Acknowledgements` (582) | chưa có mẫu |

- Phần chỉ có một cấp tên thì hai mặt giống nhau. Phù hợp GR-25.
- Tiêu đề cấp độ trong Glossary **không** đổi chữ chạy.

## §3.12 Glossary

### [NEW] CMP-49 · Mục từ Glossary
- **Cấu tạo:** thuật ngữ đậm **chạy liền** định nghĩa, chỉ cách một khoảng trắng thường, không dấu hai chấm. Thụt treo **22 px = 8.6 bp**. Ragged-right, không gạch nối.
- **Đánh số:** không. Sắp theo chữ cái trong từng cấp độ.
- **Hành vi `[EXACT]`:**
  - Dòng đầu sát mép cột.
  - Công thức có thể nằm trong dòng hoặc trên dòng riêng, vẫn ở mức thụt 8.6 bp.
  - Mục **ngắt được qua cột và trang**, không lặp thuật ngữ (577 → 578).
  - Mục có mục con (ví dụ *Conservation laws*, *Newton's laws of motion*): mục con thụt 8.6 bp, nhãn đậm kèm dấu `:`.
- **LaTeX (đã dựng thử khoảng cách và bề rộng):**
```latex
\newcommand\gl[2]{\par\hangindent=8.6bp\hangafter=1\noindent\textbf{#1} #2\par}
```
  Trong class nên dùng `\DeclareDocumentEnvironment{ibglossary}` hoặc `glossaries` với style tự viết.

### [NEW] CMP-50 · Chữ cái đầu vần (Glossary)
- **Cấu tạo:** một chữ in hoa, TYP-GL-LETTER, thụt 0.
- **Hành vi `[EXACT]`:** **chiếm đúng một dòng lưới 11.12 bp**, không thêm khoảng trước hay sau. Ngoại lệ là chữ cái ngay sau hộp ghi chú (VR-48c).

### [NEW] CMP-51 · Tiêu đề cấp độ
- **Cấu tạo:** `Standard level`, `Higher level`; TYP-GL-LEVEL; tại mép khối.
- **Đánh số:** không.
- **Hành vi `[EXACT]`:**
  - `Standard level` nằm trên trang mở, dưới tiêu đề "Glossary".
  - `Higher level` **sang trang mới** (577, recto), baseline 219, trang **vẫn có header**.
  - Vần chữ cái bắt đầu lại từ A.

### [CONFLICT] CF-31 · Hai kiểu mở cấp độ
- **Nguyên nhân:** cấp thứ hai là phần con, không phải trang mở `[ESTIMATED]`.
- **Quy tắc:** `\ibgllevel` luôn `\clearpage` (trừ lần đầu) và không đặt `\thispagestyle{empty}`.
- Chưa rõ trang trước có cố ý bỏ trống phần dưới không (trang 576: nét thấp nhất 1847, dưới mức cột đầy 1917).

### [NEW] CMP-52 · Hộp ghi chú phạm vi
- **Cấu tạo:** nền COL-19, không viền, góc vuông. x = L₀ → L₀ + 620 px (**241.8 bp, bằng một cột**). Chữ TYP-REF-BODY, đệm trái 15 px (5.9 bp). Baseline đầu cách đỉnh 33 px (12.9 bp); đáy cách baseline cuối 15 px (5.9 bp). Mẫu 3 dòng cao 105 px (41 bp).
- **Đánh số:** không.
- **Hành vi:** ngay dưới CMP-51, nằm trong **cột 1**; cột 2 bắt đầu cao hơn (baseline 365 trên trang mở). Nội dung nêu phạm vi chương.
- **LaTeX:** `tcolorbox` (`blanker, colback=ibTokBg, interior engine=standard`) đặt đầu `multicols*`.

### [REFINED] MIC cho Glossary
| ID | Chi tiết `[EXACT]` |
|---|---|
| MIC-28 | Tham chiếu chéo: `See` hoặc `See also` chữ đứng, **đích in nghiêng**. Thuật ngữ khác nhắc trong định nghĩa cũng in nghiêng |
| MIC-29 | Đầu mục kèm ký hiệu: `Acceleration, a`; `Ampere, A`. Phần tên đại lượng trong ngoặc: `Alternating current (ac)` |
| MIC-10 | Mở rộng: định luật con và công thức gốc cũng dùng italic |

## §3.12 Index

### [NEW] CMP-53 · Mục Index
- **Cấu tạo:** thuật ngữ, một **khoảng cố định ≈19.5 px (7.6 bp)**, rồi danh sách trang. **Không dot leader, không canh phải số trang.** Không đậm.

| Cấp | Thụt (từ gốc cột) |
|---|---|
| Mục chính | 0 |
| Mục con | **22 px = 8.6 bp** (bằng thụt treo CMP-49) |
| Dòng nối của cả hai cấp | **≈51.5 px = 20 bp** |

- **Đánh số:** trang ngăn bằng `, `. Khoảng trang **rút gọn số cuối**: `171–2`, `264–6`, `512–13`, `517–18`.
- **Hành vi `[EXACT]`:**
  - Chỉ 2 cấp.
  - Thuật ngữ viết thường, trừ tên riêng và ký hiệu.
  - `see`, `see also` in nghiêng.
  - Mục cha không có số trang vẫn hợp lệ (`conduction`, `components`).
  - Danh sách mục con ngắt được qua cột và trang, **không** in "(continued)".
  - Mục không thuộc vần chữ cái (`3-D cinema`) đứng trước vần A, không có chữ cái đầu vần.
- **LaTeX:** `makeindex` hoặc `xindy` với style `.ist` đặt `delim_0 "\\ibidxgap "` (7.6 bp), `suffix_2p`, nén khoảng trang kiểu rút gọn. `imakeidx[columns=3]`. Việc rút gọn số cuối cần `xindy` hoặc xử lý sau; `makeindex` mặc định không làm.

### [NEW] CMP-54 · Chữ cái đầu vần (Index)
- **Cấu tạo:** TYP-IDX-LETTER, **xám, không đậm**, thụt 0.
- **Hành vi:** VR-49.

### [CONFLICT] CF-32 · Chữ cái đầu vần khác nhau giữa Glossary và Index
| | CMP-50 Glossary | CMP-54 Index |
|---|---|---|
| Kiểu | Sans đậm, đen, ≈10 | Sans thường, xám, ≈11.8 |
| Khoảng cách | không | ≈18.5 / 14.5 bp |

- **Nguyên nhân:** Index dùng hệ sans toàn bộ; Glossary dùng thân serif nên chữ cái cần tương phản bằng độ đậm `[HYPOTHESIS]`.
- **Quy tắc:** hai style riêng.

## §3.12 Acknowledgements

### [NEW] CMP-55 · Danh sách ghi nguồn chạy liền
- **Cấu tạo:** một đoạn dài TYP-BODY, ragged-right, không thụt. Mỗi mục: **`p.N` đậm**, mã vị trí *nghiêng* (*l, r, t, b, c, tl, tr…*), rồi nguồn. Các trang ngăn bằng `;`; các ảnh cùng trang ngăn bằng `,`.
- **Đánh số:** theo số trang tăng dần.
- **Hành vi:** chảy qua trang. URL nằm trong ngoặc, chữ đen, **không** dùng style CMP-14. Sau danh sách có dòng chú giải mã (`t = top, …`).
- **LaTeX:** macro `\ibcreditentry{page}{pos}{source}`; nên dùng `\pageref` nếu hình do chính tài liệu dựng. `xurl` để ngắt URL.

### [NEW] CMP-56 · Tiêu đề phụ backmatter
- **Mẫu:** `Photo credits`, `Artwork credits`, `Examination questions`.
- **Cấu tạo:** TYP-BM-SUB, thụt 0, không ô vuông.
- **Hành vi:** VR-50b/d; đoạn sau không thụt.

## §4. Vi chi tiết

| Thẻ | ID | Chi tiết |
|---|---|---|
| [NEW] | MIC-30 | Trong Index, nét nối khoảng trang trông không đồng đều: có chỗ giống en dash (`282–3`), có chỗ giống dấu trừ (`264−6`) `[HYPOTHESIS]`. Đề xuất chuẩn hoá thành en dash |
| [NEW] | CF-16 (thêm) | Lỗi nguồn thấy ở độ phân giải khi đọc: "Metholodology"; "Coulomb' law" (Index). Ack có chỗ `p.377`, `p.403` **không đậm** và `br` không nghiêng `[ESTIMATED]` |

## §2.2 và §6. Tracking

### [CONFLICT] CF-30 · Tracking thay đổi theo đoạn `[PROMOTED từ HYPOTHESIS của Phần 6: nay có số đo]`
- **Phép đo:** dựng 19 dòng Glossary (trang 565), **ép đúng điểm ngắt dòng gốc** ở 9.75 bp, rồi so mép phải.

| Đoạn | Chênh dựng − gốc (px) | Diễn giải |
|---|---|---|
| Accuracy | −9 đến −14 (dòng cuối +3) | Gốc giãn rộng hơn |
| Albedo | +10 đến +20 | Gốc bóp chặt hơn |
| Các đoạn còn lại | −8 đến +6 | Gần khớp |

- **Nguyên nhân:** chỉnh tracking riêng từng đoạn để lấp cột `[ESTIMATED]`. Không loại trừ một phần do kerning khác của font thay thế, nhưng kerning không giải thích được việc hai đoạn lệch **ngược dấu**.
- **Quy tắc:** `.cls` không tự mô phỏng. Cung cấp `\ibtrack{<phần nghìn em>}` (`fontspec` `LetterSpace`) cho từng đoạn.

---

## §6. Kết quả dựng thử (LuaLaTeX)

### Glossary: 19 dòng, trang 565
| Phép thử | Kết quả |
|---|---|
| Nhịp dòng | 28.5 px; gốc 28–29 px |
| Ngắt dòng tự động | **Tối đa 9/19 dòng đúng** trên lưới 5 cỡ (9.7–10 bp) × 7 bề rộng (232–241 bp). Ở 9.75 bp và 241 bp chỉ đúng 5/19 |
| Ép ngắt dòng gốc: sai lệch mép phải | trung vị **7 px**, tối đa **20 px**; 8/19 dòng trong 6 px |

**Kết luận:** muốn giống bản gốc phải ngắt dòng tay và chỉnh tracking. Đổi cỡ hay bề rộng không đủ.

### Index: 12 dòng, cột 1 trang 583, TYP-IDX 8.2 bp
| Phép thử | Kết quả |
|---|---|
| Nhịp dòng | 28.5 px; gốc 28–29 px |
| Mép trái (mục chính và mục con) | lệch ≤ 1 px |
| Mép phải | trung vị **3.2 px**, tối đa **19 px** (2 dòng: *absorption spectra*, *centripetal*, đều ngắn hơn gốc). Nguyên nhân của 2 dòng này chưa xác định |

**Chưa dựng thử:** hộp ghi chú, tiêu đề mở, tiêu đề cấp độ, chữ cái đầu vần, Acknowledgements, header, lưới cột đầy trang, dòng nối 20 bp, rút gọn khoảng trang.

---

## C. SCL v7 (DELTA)

### C1. Registry
| ID | Tên | Thông số chốt | Trạng thái | Thao tác |
|---|---|---|---|---|
| PAGE-02 | Cột chữ | dùng cả cho Ack | EXACT (px) | PROMOTED |
| PAGE-04 | Cột đầy | 198 → 1912; 61 dòng ở 11.12 | EXACT (px) | PROMOTED |
| PAGE-06 / 07 | 3 cột / 2 cột | Index / Glossary | EXACT (gốc cột) | PROMOTED |
| VR-47..50 | Nhịp backmatter | xem §1 | EXACT trừ 48c, 49 | NEW |
| COL-02, 19 | Xám, vàng ghi chú | | ESTIMATED | PROMOTED / REFINED |
| TYP-ANS-BODY (khái niệm REF-BODY) | Đáp án và Glossary | 9.75/11.12 | ESTIMATED | PROMOTED |
| TYP-BODY | Thêm Ack | 10.7/12 | ESTIMATED | PROMOTED |
| TYP-BM-TITLE | Mặc định 25, có scale | | HYPOTHESIS (nguyên nhân) | CONFLICT |
| TYP-GL-TERM, GL-LEVEL, GL-LETTER | Glossary | SemiBold; 20.1; 10 | ESTIMATED (độ đậm HYPOTHESIS) | NEW |
| TYP-IDX, IDX-LETTER | Index | 8.2; 11.8 | ESTIMATED | NEW |
| TYP-BM-SUB | Tiêu đề phụ | B 14 | ESTIMATED | NEW |
| CMP-11 | Header | một tên cho cả hai mặt | EXACT | REFINED |
| CMP-42 | Tiêu đề mở | `origin=block\|text` | EXACT | REFINED |
| CMP-49 | Mục Glossary | treo 8.6; ngắt được | EXACT | NEW |
| CMP-50 | Chữ cái GL | một dòng lưới | EXACT | NEW |
| CMP-51 | Cấp độ | cấp 2 sang trang, có header | EXACT | NEW |
| CMP-52 | Hộp ghi chú | 241.8 bp, COL-19 | EXACT (px) | NEW |
| CMP-53 | Mục Index | gap 7.6; thụt 0/8.6; nối 20 | EXACT (px) | NEW |
| CMP-54 | Chữ cái Index | xám thường | EXACT | NEW |
| CMP-55 | Ghi nguồn chạy liền | `p.N` đậm | EXACT | NEW |
| CMP-56 | Tiêu đề phụ BM | VR-50 | EXACT | NEW |
| MIC-10, 28..30 | Vi chi tiết | | EXACT; MIC-30 HYPOTHESIS | REFINED / NEW |
| CF-16 | Lỗi nguồn | bổ sung | ESTIMATED | REFINED |
| CF-24 | Quy tắc mở BM | **bị thay bởi CF-28** | ESTIMATED | REFINED |
| CF-28 | Gốc tiêu đề theo lưới thân | | ESTIMATED | CONFLICT |
| CF-29 | Cỡ tiêu đề mở | | HYPOTHESIS | CONFLICT |
| CF-30 | Tracking theo đoạn | `\ibtrack` | ESTIMATED | CONFLICT |
| CF-31 | Mở cấp độ | | ESTIMATED | CONFLICT |
| CF-32 | Chữ cái đầu vần | hai style | HYPOTHESIS | CONFLICT |

### C1b. Global Rules
| ID | Quy tắc | Trạng thái | Thao tác |
|---|---|---|---|
| GR-13 | Trang mở ẩn header, folio, footer (thêm 3/3) | EXACT (FM, BM); chương xem Phần 3 | PROMOTED |
| GR-19 | Không footer (thêm 21 trang) | EXACT | PROMOTED |
| GR-23 | Backmatter dùng xám; vàng COL-19 là màu chức năng | EXACT | PROMOTED |
| GR-24 | Phần nhiều cột: toàn khối, đổ tuần tự, không cân đáy, không gạch nối | EXACT (quan sát) | PROMOTED |
| GR-26 | Tiêu đề mở (trừ chương) canh theo gốc lưới thân; khối CMP-01 chỉ ở Contents và Introduction | ESTIMATED | NEW |
| GR-27 | Muốn trùng ngắt dòng ở nội dung dày cột: ngắt tay và tracking theo đoạn, lưu trong dữ liệu | Quy ước | NEW |

### C2. Watchlist (cho lượt sau, nếu có)
| ID | Cần kiểm chứng |
|---|---|
| WL-01 | Khổ in thật |
| WL-02 | Tên font; ligature; số tabular; độ đậm serif |
| WL-05 | Bleed |
| WL-20 | Appendix "Answering examination questions" |
| WL-27 | Essential Ideas ở chương khác Ch 1 |
| WL-28 | Trang mở chương verso, số chương 2 chữ số, tiêu đề chương 2 dòng |
| WL-29 | Dấu hiệu AHL trong thân chương 9–12 |
| WL-30 | Bảng ngắt trang |
| WL-32 | Hộp và thanh móc ngắt trang |
| WL-34 | Quy tắc màu ô H2 |
| WL-35 | Quy tắc thụt trong dải nhấn |
| WL-36 | Icon tay và icon khác |
| WL-37 | Bố cục đề Paper 2 |
| WL-38 | Màu tiêu đề phần thi ở chương khác |

**Nguồn có thể giải một số mục:** file sách đầy đủ trong `raw/` (khổ ảnh giống hệt các phần đã cắt) có thể chứa trang mở chương 2–16, đề Paper 2 và chương AHL. Các trang đó **chưa được phân tích**.
