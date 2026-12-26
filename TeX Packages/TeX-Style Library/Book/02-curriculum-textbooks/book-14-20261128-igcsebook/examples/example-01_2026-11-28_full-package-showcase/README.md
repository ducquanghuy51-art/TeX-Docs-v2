# example_01: sách toán minh hoạ toàn bộ gói `igcsebook`

Một cuốn sách toán nhỏ (26 trang) với **nội dung viết mới**, không lấy chữ, ảnh hay font từ sách mẫu.

| File | Nội dung |
|---|---|
| `showcase.pdf` | Bản đã biên dịch |
| `showcase.tex` | Mã nguồn sách |
| `make_assets.py` | Vẽ toàn bộ hình trong `art/` (cần Pillow, PyMuPDF, `kpsewhich`) |
| `art/` | 3 ảnh nền trang đôi, 3 hình biểu trưng, 13 hình vẽ |

## Biên dịch lại

Chạy trong thư mục này (PowerShell):

```powershell
python make_assets.py
```

```powershell
latexmk -r ../../latex/latexmkrc showcase.tex
```

Kết quả nằm ở `build/showcase.pdf`. Chỉ cần chạy lại `make_assets.py` khi muốn đổi hình.

## Gói được thể hiện ở đâu

Số trang là số in trên trang.

| Phần của gói | Trang | Lệnh |
|---|---|---|
| Mục lục, trang đầu sách | i – iv | `\tableofcontents`, `\tocfront`, `\chapter*` |
| Trang đôi mở Topic (3 kiểu: Syllabus chia hai mảnh; Syllabus trọn; thẻ ở các vị trí khác nhau) | 2–3, 10–11, 16–17 | `topicopener`, `\panelchapter`, `syllabus`, `\sylentry`, `historycard`, `\portrait`, `\histvar`, `\histop` |
| Mở chương, tiêu đề mục, đầu trang, đường lề Core / Extended | 4–20 | `\chapter`, `\section`, `extended` |
| Chữ thân, gạch đầu dòng, dòng dẫn, thuật ngữ | 4 trở đi | `itemize`, `\IgmLeadIn`, `\keyterm` |
| Phân số, số tuần hoàn, tập số, hàng đẳng thức, đẳng thức căn `=` | 7–8 | `\bookfrac`, `\recur`, `\Nset`, `eqrow`, `aligned` |
| Bài tập, lưới ý, hình trong câu | 4–19 | `exercise`, `\question`, `parts`, `questionfigure`, `\figitem` |
| Worked example, Student assessment | 4–20 | `workedexample`, `\example`, `assessment` |
| Bảng: thang thừa số, bảng độ rộng tự đặt, bảng kiểu sao kê | 5, 7, 9, 13, 18 | `factorladder`, `dottedtable` |
| Hình lề, hình trong thân | 4–18 | `\marginfig`, `\IgmImage` |
| Callouts | 4, 7, 12, 19 | `\calloutanchor`, `\callout` |
| Investigation | 9, 15, 21 | `\investigation`, `\investigationstep`, `invquestions` |
| Index: mục con, khoảng trang, "see also", khoá sắp xếp, ký hiệu toán | 22 | `\idx`, `\idxsee`, `\printbookindex` |
| Liên kết và bookmark | cả sách | option `links=true` |

**Không thể hiện trong ví dụ:** option `mode=print`, `draft`, `pagegroup`, `showframe`, profile font `licensed`; bảng `xy`; nhãn "(cont)" chỉ xuất hiện khi một Exercise tự tràn sang trang chẵn.

## Chỉnh tay trong ví dụ (ADR-04)

- **Callout:** đích được đặt ở đầu dòng và dùng `shift` để đường dẫn không cắt qua chữ. Đây là cách soạn thường dùng, vì vị trí lời Callout do người soạn chọn.

Hai lỗi của gói phát hiện khi làm ví dụ này (dòng đầu bị cụt trong thẻ lịch sử có chân dung; `\calloutanchor` ở đầu đoạn đánh dấu sai chỗ) **đã được sửa trong gói** (FIX-01, kiểm bằng `latex/tests/run_fix01.py`). Ví dụ không còn chỉnh tay để né chúng.

## Cảnh báo khi biên dịch

Một cảnh báo chủ đích: trang tiêu đề đầu sách là bố cục chưa đo từ sách mẫu (`unverified layout`).

## Về nội dung

Ba thẻ lịch sử (Eratosthenes, Al-Biruni, Kolmogorov) được viết từ kiến thức phổ thông, **chưa đối chiếu với nguồn**. Hãy kiểm lại trước khi dùng để dạy. Các hình cạnh thẻ là biểu trưng, **không phải chân dung**. Sách không in đáp án.
