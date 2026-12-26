# Demo 01 — toàn bộ tính năng của lớp `calcet` (2026-11-27)

Nội dung do bản demo tự viết, không chép từ sách gốc. Tên người phản biện, tài liệu bổ trợ và các dòng mục lục
"sample entry" là **hư cấu**. Ảnh do `figures/make_figures.py` sinh ra; ảnh chân dung chỉ là bóng người trung tính.

## Tệp

| Tệp | Nội dung |
|---|---|
| `main.pdf` (23 trang) | Sách thu nhỏ bằng tiếng Anh: phần đầu sách, 2 chương, phụ lục |
| `demo-vietnamese.pdf` (6 trang) | `lang=vietnamese`: để soát các nhãn do lớp tự in |
| `main-screen.pdf` | Tùy chọn `screen` (màu RGB) |
| `main-crop.pdf` | Tùy chọn `trim=crop` (dấu cắt) |
| `main-nosolutions.pdf` | Tùy chọn `solutions=off`: ẩn đáp án Quick Check; phần `\solution` trong ví dụ vẫn in |
| `main.tex`, `parts/`, `demo-vietnamese.tex` | Mã nguồn |
| `build.ps1` | Biên dịch lại |

## Biên dịch

```powershell
powershell -ExecutionPolicy Bypass -File build.ps1 -Variants
```

Thêm `-Engine xelatex` để dùng XeLaTeX (ghi đè các PDF). Đã dựng: `main` và `demo-vietnamese` trên cả hai engine,
ba biến thể trên LuaLaTeX. Không bản nào có `Overfull`, tham chiếu `??` hay ký tự thiếu trong log. Log còn các dòng
`Underfull`; bản `solutions=off` có 1 cảnh báo "margin item pushed above the page bottom".

## Bản đồ tính năng (số trang PDF của `main.pdf`)

| Trang | Nên kiểm |
|---|---|
| 1 | Mở phần đầu sách, `\runin`, `\calcetsubhead`, `reviewers` 3 cột, `calcetwidepar` |
| 3 | `supplements`, địa chỉ web tự ngắt, `\isbnline` |
| 5 | Mục lục tự động và dòng nhập tay (`\calcettocitem`, `\calcettocappendix`, `\calcettocweb`) |
| 7 | Mở chương: ảnh, ghi chú lề, hộp tóm tắt, `\sectionintro`, `\subsection`, `\marginbox` |
| 8 | `graphpanel`, `\marginfigure`, `definition`, `example`, `calcettable` |
| 9 | `calcetopentable`, `\calcetvdots`, `warning`, `remark`, `\exampledisplayend`, `\calcetbulletrow` |
| 10 | Quick Check và đáp án, `theorem`, `proof`, `\techmastery`, chú thích chân trang, `align`, `\solution[...]` |
| 11 | `\calcetsubheading`, `proof*`, `\calcetann`, `itemize`, `note` |
| 12 | `\marginphoto`, `\subfig`, bảng đặt `width=`, hình `dir=l` |
| 13 | Hình `dir=r`, `\widefigure`, `biography`, bắt đầu bộ bài tập |
| 14 | `\exgroup`, biểu tượng graph/CAS, `exparts`, `\exroman`, `\exfigure`, bảng bài tập, Focus on Concepts, ôn chương |
| 15 | Making Connections với dải nền |
| 17 | Chương 2: đoạn văn đứng trước mục đầu |
| 18–20 | `align*`, màu nhấn riêng cho một hộp (`accent=orange`), bảng tràn khối, `\calcetann` |
| 21 | Bộ bài tập đổi tên (`title=`), `\exercise*` được cắt giữa hai cột |
| 23 | Phụ lục (`\appendix`) |

**Chưa có trong demo:** `\calcetoverlay`, `\calcetrule`, `\calcetsetup`, `\calcetsetlabel`, `\calcetmeasure`, các lệnh
vẽ cấp thấp (`\calcetsquare`, `\calcettri`, `\calcetlayer`), tùy chọn `draft`, `grid=on`, `oneside`,
`exset=newpage`, `fonts=licensed`, `math=stix`. Vì vậy demo phủ các lệnh viết sách, **không phải mọi lệnh công khai**.

## Lỗi của gói mà demo làm lộ ra (ĐÃ SỬA, 2026-11-27)

Lần dựng đầu làm lộ 5 lỗi mà bộ hồi quy khi đó không bắt được. Cả 5 đã sửa trong gói, mỗi lỗi có check hồi quy
(`LEAD-02` đến `LEAD-05`; chi tiết ở mục S của `docs/adr/ADR-register-addendum.md`). Demo không còn dùng cách né nào.

| # | Lỗi | Xem lại ở |
|---|---|---|
| 1 | `\label` đặt sau bảng trỏ sai mà không cảnh báo | Mọi tham chiếu tới bảng, ví dụ "Table 1.1.1" ở trang 8 |
| 2 | Nhãn `\subfig` nằm ở mép trái | Trang 12 |
| 3 | `\calcetbulletrow` dính hai cột; dấu ◀ rơi vào ô | Trang 9 |
| 4 | Tiêu đề "Quick Check Answers" nằm lẻ cuối trang | Trang 21 |
| 5 | Tiêu đề (mọi cấp, kể cả `\section`) có thể nằm lẻ cuối trang | `main-nosolutions.pdf`, "Limits involving radicals" |

## Nhận xét dàn trang (không tính là lỗi mã)

- Ở trang 10–11, khoảng trống giữa các hộp bị kéo giãn không đều để đáy các trang bằng nhau.
- Sau mỗi phần đầu sách và trước mỗi chương có trang trắng mang tiêu đề chạy (chương luôn mở ở trang lẻ).
- Bộ đếm ví dụ bắt đầu lại ở mỗi mục (ADR-11), nên "Example 1" xuất hiện nhiều lần trong một chương.

## Nên soát bằng mắt

Demo chỉ cho thấy gói chạy ra sao trên nội dung này. Nó **không** chứng minh PDF khớp sách gốc: việc đó cần chồng
trang mẫu và so màu, chưa làm. Nhãn tiếng Việt trong `demo-vietnamese.pdf` là bản dịch chưa được duyệt.
