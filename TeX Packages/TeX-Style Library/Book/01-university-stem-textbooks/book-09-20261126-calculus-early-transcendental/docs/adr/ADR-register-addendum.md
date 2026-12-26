# Sổ ADR — Phụ lục sau kiểm toán (BUG-52)

Phụ lục này bổ sung cho sổ ADR-01…25 ở `plans/blueprint_cls_calculus_et.md` mục I.2. Blueprint không bị sửa. Khi hai nơi khác nhau, phụ lục này có hiệu lực **trong đúng phạm vi ghi ở từng mục**.

- **Người duyệt:** chủ dự án, trả lời `1A 2A 9A` cho các điểm D1, D2, D9 của `docs/REMEDIATION-PLAN-2026-11-26.md`.
- **Ngày:** 2026-11-26.
- **Giới hạn chung:** phê duyệt không đóng bất kỳ `BUG-XX` nào ngoài phần quản trị (BUG-52), và không hợp thức hóa sai khác nào không được liệt kê ở đây. Riêng khác biệt về tên và chữ ký API vẫn thuộc BUG-49.

## A. ADR "cần duyệt" của Blueprint (D1 = A)

| ADR | Bối cảnh | Quyết định | Trạng thái | Hệ quả |
|---|---|---|---|---|
| ADR-03 | Formata là phông thương mại | Dùng Fira Sans, hiệu chỉnh theo 6 mẫu độ rộng, dung sai ±3% | **APPROVED** | Không đóng BUG-33 (mặt đậm chưa được gán tường minh) |
| ADR-04 | MathTime không dùng được | TeX Gyre Termes Math qua `unicode-math`; cỡ sub 6,6, sub-sub 6,0, ± 4,8 | **APPROVED**, kèm ADR-04a | Phê duyệt không miễn mệnh đề cỡ ± 4,8 (chưa thấy hiện thực) |
| ADR-04a | ADR-04 ghi `\epsilon`; trong `unicode-math` lệnh đó là U+03F5 | Dùng `\varepsilon` / `\calcetepsilon` (U+03B5) | **APPROVED** | Thay mệnh đề glyph của ADR-04 |
| ADR-12 | Chưa có mẫu theorem, warning, proof; ◀ khi ví dụ kết bằng display | Suy ra các môi trường (gồm `proof`) từ Definition, `breakable`; ◀ liền sau chữ cuối 6,0 bp, nếu dòng cuối là display thì đặt ở đoạn kế | **APPROVED** | BUG-50 **không còn điều kiện**: `proof` là bắt buộc. BUG-26 giữ nguyên |
| ADR-18 | Icon STR-06 và icon công nghệ | Vẽ lại bằng TikZ gần đúng, đúng kích thước, không nhúng raster | **APPROVED** | U-07 đóng theo ADR: không cần vector gốc |
| ADR-23 | Neo hộp bên lề | Neo thủ công, chồng thì đẩy xuống; tiểu sử theo dòng chảy | **APPROVED** | Không đóng BUG-53 |

## B. Sai khác đã thi công (D2 = A)

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-26 | `frozen-api-M3` mục 5: một số khoảng cách Spec không có số chính xác | Chấp nhận `SEC/before` 39, `SUBSEC/before` 30, `CMP-09/before` 12, `CMP-10/before` 27,5, `CH/summ-pad-right` 12 ở trạng thái `estimated`; kẻ theo dòng được phép vượt khổ cắt (kiểm lại khi có `trim=crop`); tiêu đề chương dài được gạch nối. Hai dòng "chưa soi ảnh" và "chưa thử LuaLaTeX" trong bảng đó là ghi chú, không phải quyết định. Mệnh đề gạch nối **không** áp cho tiêu đề tiền phần ở BUG-23 | **APPROVED** |
| ADR-27 | Tiêu đề TOC cần viết hoa, thụt theo bề rộng số | Dùng `\l@<level>` tự viết thay `titletoc` | **APPROVED** |
| ADR-28 | `frozen-api-M4` mục 3: bỏ hyperlink dòng chương và phụ lục vì `\MakeUppercase` | Không chấp nhận mất link | **REJECTED** (BUG-48 phải sửa) |
| ADR-29 | ADR-08 khóa `\textheight` 639 bp; 639 là hộp gồm cả chiều sâu dòng | `\textheight` = 637 bp; baseline cuối trang đầy giữ 694,0. Sửa riêng mệnh đề này của ADR-08 | **APPROVED** |
| ADR-30 | ADR-14 khóa `\needspace{55bp}` trước khối APPENDICES | Dùng 150 bp để khối sang trang như bản gốc. Chỉ sửa mệnh đề này; các mệnh đề khác của ADR-14 (gồm `exset`) giữ nguyên | **APPROVED** |
| ADR-31 | Khối header 502,2 rộng hơn `\textwidth` 358,7 | Page style `\ps@calcet-*` tự viết thay `fancyhdr` | **APPROVED** |
| ADR-32 | Cần đặt baseline heading chính xác | Mã heading tự viết thay `titlesec`. Không miễn các yêu cầu hành vi (BUG-06, 08, 40) | **APPROVED** |
| ADR-33 | Protrusion làm mép phải lệch tới 1,7 bp | `microtype` với `protrusion=false`, `expansion=false` | **APPROVED** |
| ADR-34 | `unicode-math` cần `amsmath` trước; `babel` cần trước `fontspec` | Giữ thứ tự hiện tại: `amsmath`, `mathtools`, `babel`, `fontspec`, `unicode-math` trong `calcet-fonts` | **APPROVED** |
| ADR-35 | BP II.3 ghi namespace expl3 `\g__calcet_*` | Giữ kho token `\calcet@tok@<key>` đã đóng băng | **APPROVED** |

## C. Quản lý phiên bản (D9 = A)

Git cục bộ, một commit cho mỗi batch, không remote, không push. Bản chụp gốc: tag `b0-pristine`.

## D. Còn chờ quyết định

D6 = **B** (người dùng: "D6=B", 2026-11-26): tọa độ **bên trong hình vẽ vector** được phép nằm trong module, kèm danh sách khai báo theo file và macro. Không còn quyết định nào chờ.

D7 = **A** và D8 = **A** (người dùng: "D7=A, D8=A", 2026-11-26): giao diện lệch Blueprint chỉ được **cộng thêm**, giữ chữ ký đã đóng băng, chỗ xung đột ghi ADR; `lang=vietnamese` bản địa hóa **mọi nhãn**.

## E. Batch 1

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-36 | D3: cột bài tập ở trang cuối của khối (BUG-02) | `multicols` không dấu sao với `
aggedcolumns`: đổ tuần tự, chỉ cân ở trang cuối, nội dung sau chảy tiếp. Making Connections tự ngắt trang ở cuối khối để nội dung sau không đè dải nền | **ÁP DỤNG MẶC ĐỊNH A** của kế hoạch: người dùng yêu cầu thi công Batch 1 mà không chọn phương án khác. Chưa có câu trả lời D3 tường minh |

**Giới hạn đã chấp nhận ở Batch 1 (E-5):** khi cân cột, khung Focus on Concepts không được chia sang cột 2. Xử lý theo D4 ở Batch 2.

## F. Batch 2

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-37 | D4: `tcolorbox` không chia được khi cột cân (E-5); STR-21/22 và trang 79 cần khung hở qua cột | Focus on Concepts không còn là hộp. Nội dung chảy như chữ thường; khung và thanh nhãn được vẽ lúc xuất trang từ bốn mốc vị trí (`zref-savepos`, `zref-abspage`). Thay cơ chế `tcolorbox enhanced jigsaw` mà BP I.1 ghi cho STR-21/CMP-39 | **APPROVED** (người dùng chọn `4B`, 2026-11-26) |

Hệ quả của ADR-37: cần **hai lượt biên dịch** (lượt đầu cảnh báo "Rerun to get the Focus on Concepts frames"); dùng ngoài khối bài tập là **lỗi** có thông báo; hai khung không được lồng nhau; style `calcetfocus` không còn tồn tại (là chi tiết nội bộ, không nằm trong API đã đóng băng).

Giả thuyết còn mở (token `estimated`): `FOC/col-bottom` 696,0 (đáy cạnh bên khi rời một trang đầy; trang 79 chỉ cho mẫu trang cân cột) và `FOC/pad-right` 7.

**Cảnh báo hộp lộ ra khi gỡ che (BUG-28):** `Underfull \vbox` trên trang chữ thân của 11 test, do `\flushbottom` chỉ có khoảng cách cứng (có từ M2); một `Overfull` 6,4 pt ở bảng trong bài tập (BUG-20). Danh sách và số tối đa nằm ở `tests/regress/golden.json` khóa `box_warnings`. Lỗi `Underfull` **chưa được xếp vào batch nào**.

## G. Batch 3

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-02a | Tiền đề của ADR-02 ("Termes không có small caps thật") sai: TeX Gyre Termes Regular và Bold đều có `smcp`. Đoạn giả small caps làm hỏng biên dịch với tiêu đề có công thức (BUG-09) và phá chữ ghép `--` | Dùng `smcp` thật, đúng mệnh đề dự phòng của ADR-02. Nếu phông không có small caps: cảnh báo một lần và dùng chữ thường đậm. Không duyệt tiêu đề theo từng ký tự | **ÁP DỤNG** mệnh đề đã duyệt của ADR-02 (`AUTO-LOCKED`). Nhánh dự phòng thiếu phông **chưa được test** |

**Ghi chú thi công Batch 3:** tiêu đề mục được dàn thành **một** hộp TeX, đo và in cùng hộp đó. Bản đầu đo bằng hộp riêng rồi in bằng nút TikZ; hai cơ chế ngắt dòng khác nhau (3 so với 4 dòng) và kẻ cắt chữ.

**Giới hạn đã ghi nhận của ADR-02a:** với **XeLaTeX**, glyph small caps thật được ghi vào lớp chữ của PDF dưới dạng CHỮ HOA, nên sao chép nhãn từ PDF ra chữ hoa (`THE RULE OF CALCULUS`). Hiển thị đúng. **LuaLaTeX** (engine chính, ADR-01) giữ nguyên hoa/thường. Phép kiểm `BUG-09-labels` vì vậy so không phân biệt hoa/thường.

**Thay đổi tọa độ có chủ ý:** ở tiêu đề mục, khoảng trắng đầu tiên rộng thêm khoảng 0,26 bp so với Batch 2. Giá trị mới trùng với khoảng cách tự nhiên của phông đo trong một hộp TeX trần (50,07 và 45,56 bp cho hai mẫu); nút TikZ cũ đặt hẹp hơn. Baseline, ô vuông và đường kẻ của tiêu đề một dòng không đổi.

## H. Batch 4

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-38 | D5: ADR-15 cấm cắt bài giữa hai cột, còn trang 79 và 128 của sách có cắt (E-3) | Giữ ADR-15. Ngoài Quick Check, mỗi bài được dàn thành một hộp `\vtop` không cắt được; **`\exercise*`** cho phép cắt riêng một bài (cộng thêm, chữ ký cũ giữ nguyên). Bài cao hơn một cột được thả ra kèm cảnh báo | **APPROVED** (người dùng chọn `5A`, 2026-11-26) |
| ADR-39 | WL-49: chưa có mẫu dải Making Connections nhiều trang | Dải cao theo nội dung (ADR-17): đáy = baseline thấp nhất trên trang + 12,2. Trang tiếp nối bắt đầu ở `MC/next-top` 52; trang bị để đầy kết thúc ở `MC/full-bottom` 706,2. Cần hai lượt biên dịch | Quy tắc nhiều trang là **HYPOTHESIS** |

**Giới hạn của cơ chế ADR-38:** `\exercise` không được nằm trong một cặp ngoặc nhóm do tác giả tự mở (hộp đóng ở bài kế, nhãn dải, mép khung Focus hoặc cuối khối). Chú thích chân trang trong bài được xếp hàng và đặt sau hộp (có test). Môi trường chèn khác (float, `\marginpar`) bên trong một bài **chưa được test**.

**Lỗi có sẵn, phát hiện ở Batch 4, chưa xếp batch:** một đoạn văn rất dài trong một `\exercise` làm biên dịch chậm bùng nổ (XeLaTeX: 90 lần lặp câu mẫu 3 s; 150 lần 59 s; 300 lần quá 90 s). Mã Batch 3 cũng treo với mẫu 300 lần, nên không do ADR-38. Nguyên nhân nghi là `\hangafter=-100000` trong `\exercise`; **chưa chứng minh**. Bài tập thật ngắn hơn nhiều.

**Sửa phép kiểm:** `BUG-47` từ Batch 0 đến Batch 3 lọc bỏ dòng đầu cột (baseline 67,0) và đo dòng thứ hai. Nó đã được sửa và đã fail đúng trên mã Batch 3.


## I. Batch 5

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-40 | BUG-53: hộp lề được đặt lúc xử lý, trước khi TeX chọn điểm ngắt trang. Kế hoạch ghi cơ chế `\checkoddpage`/nhãn và coi đoạn văn tiếp theo là điểm neo. Bản thi công theo cách đó **đã hỏng**: trong `t-all`, hình lề rời bảng ở trang 1 sang trang 2 và đè lên khối bài tập | Quyết định lúc đóng trang chứa lời gọi, dựa trên chiều cao tự nhiên của thân trang. Hộp **ở lại** khi sau lời gọi còn nội dung trên trang đó (ít nhất `MB/follow-tol` = 2 bp) hoặc trang ngắt cưỡng bức. Hộp **sang trang sau** khi trang ngắt tự nhiên ngay tại lời gọi hoặc trước nó; khi đó lề, độ cao và xếp chồng tính theo trang mới. Một lượt biên dịch, không dùng `.aux` | **APPROVED** (người dùng: "Duyệt ADR-40", 2026-11-26). Thay cơ chế `\checkoddpage`/nhãn ghi trong kế hoạch. Ngưỡng `MB/follow-tol` vẫn gắn `hypothesis` |

**U-08: đóng.** Test quét `p50_margin_sweep` (76 ca) trên mã trước Batch 5: **26/76 ca sai trang (28 hộp lề)**, gồm `\marginbox`, `\marginfigure`, `\marginphoto` và ca hai hộp. Sau sửa: 0. Hộp tiểu sử nằm trong dòng chảy và luôn đúng lề của trang chứa nó; không phải sửa.

**Giới hạn của ADR-40:** lời gọi bên trong `multicols` (kể cả khối bài tập) giữ cách đặt cũ, ở trang đang dựng. Class vá `\@makecol` bằng `\pretocmd`; nếu vá thất bại sẽ có cảnh báo.

**Lỗi có sẵn, chưa xếp batch:** hai hộp lề gọi sát đáy trang đều bị đẩy lên bằng `MB/bottom` nên **chồng lên nhau** (ca `SEa`, `SOa` của `p50`). Mã trước Batch 5 cũng vậy.

**BUG-43:** `\calcettyp` đọc lead theo pt, nên token lưu 11,493 pt và 10,991 pt (= 11,45 bp và 10,95 bp). `BIO/pad-bottom` chỉnh 7,4 → 6,8 bp để hộp tiểu sử giữ cao 188,4. Việc giãn dòng làm đổi điểm ngắt cột ở trang 2–3 của `t7-hard`, `t7-hard-off` và `p45`. **Phép đo:** `column_pitch` nay lấy baseline chưa làm tròn; khóa dòng làm tròn 0,1 làm trung bình lệch thành 11,42. Dung sai 0,025 giữ nguyên.

**BUG-33:** `env.json` được cập nhật có chủ ý (`--update-env`): vào `FiraSans-Bold` và `TeXGyreHeros-Bold`; ra `FiraSans-ExtraBold` và `LMSans10-Bold`. Chữ đậm sans lệch ngang tối đa 0,3 bp.

**BUG-25:** `trim=crop` nạp gói `crop`. Để đúng gốc tọa độ khi có dấu cắt, `\calcet@zy` trong `calcet-exercises.sty` (thêm bởi ADR-37, **ngoài danh sách file được sửa** của batch) đổi `\paperheight` thành `\calcet@yorigin`. Slug CMP-01 không tái dựng.

**Sửa probe:** `p15_screen.tex` từ Batch 0 viết nhầm `\~ref` (dấu ngã trên chữ r) thay vì `~\ref`, nên không có tham chiếu nào và phép kiểm `BUG-25` không thể đạt. Đã sửa.

## J. Batch 6

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-41 | BUG-51: mục đầu cố định ở 436,5 nên hộp tóm tắt dài đè lên nó | Baseline mục đầu = max(436,5; đáy hộp tóm tắt hoặc tên chương + 14 + `CH/summ-clear`). Nếu thấp hơn `CH/first-section-max` thì cảnh báo và mục đầu sang trang sau | Quy tắc theo kế hoạch. `CH/summ-clear` 12, `CH/first-section-max` 640 và `HEAD/num-pad` 2 là **hypothesis** |
| ADR-42 | U-11: GR-16 ghi thứ tự vẽ "hộp vàng → kẻ mục + ô số → ảnh" | Dòng lệnh vẽ của `t3-opener` (cả hai engine): thanh đỏ → kẻ chương → khối đỏ → hộp vàng → **ảnh → kẻ mục + ô số**. Bốn vị trí đầu đúng; hai vị trí cuối **ngược**, vì kẻ mục được vẽ trong dòng chảy còn ảnh vẽ ở lớp nền. Hai phần không chồng nhau (ảnh kết thúc ở y 230, ô mục bắt đầu từ 422) nên bản in không đổi | **APPROVED**, chấp nhận giới hạn (người dùng: "Duyệt ADR-42", 2026-11-26). Không đổi mã |

**U-11: đã có kết luận** (không đạt thứ tự chặt ở vị trí 5–6, xem ADR-42). **U-07: đóng** theo ADR-18 (đã duyệt ở D1): hai icon STR-06 là bản vẽ TikZ gần đúng, chưa đối chiếu với vector gốc.

**API cộng thêm:** môi trường `supplements` (không thụt đầu dòng, `parskip` 6 bp; ngay sau phần mở mục, dòng đầu ở 185,0).

**BUG-23:** pitch 32,4 được hiểu là 32,4 **pt** (= 27 × 1,2, bằng lead của `TYP-OPEN`, tức 32,28 bp). Tiêu đề được dàn thành **một** hộp TeX, đo và in cùng hộp. Bản đầu của Batch 6 đo bằng hộp rồi in bằng nút TikZ có bề rộng cố định: khoảng cách chữ của tiêu đề một dòng bị đổi (+5,8 và −12,7 bp ở `t1-fonts`, `t1-tokens`). Đã bỏ cách đó.

**BUG-42:** dùng `xurl` theo gợi ý của spec. `xurl` cho ngắt **cả giữa chữ**, không chỉ sau "/". Dấu "/" lấy từ phông toán, `URL/slash-mu` 1,5mu là `estimated`. Phông `FiraSans-Italic` được thêm vào `env.json` có chủ đích (chữ *WileyPLUS*). Dữ liệu `t4-data.tex` được ngắt mô tả web thành 2 dòng và dùng `\url`; chỗ ngắt dòng của bản gốc chưa được đối chiếu (dòng URL gốc dài tới x 583,9).

**BUG-14:** header theo quy tắc mark đầu tiên của LaTeX: trang có một `\section` mới ở giữa trang hiện tên mục mới. Tên "Making Connections" giữ cho tới `\section` hoặc `\chapter` kế tiếp. **Sửa phép kiểm:** `BUG-14` cũ đo trang 5 của `t7-exercises`, từ Batch 4 đó là trang Making Connections.

**BUG-48:** mỗi dòng TOC có đích được bọc một liên kết quanh tiêu đề; số trang không nằm trong liên kết. Dòng nhập tay bằng `\calcettocitem` không có liên kết.

**Lỗi có sẵn, chưa xếp batch:** (a) viết chữ ngay sau `\chapter` khi chưa có `\section` thì chữ **đè lên phần mở chương** (`t2-grid` trang 3; mã trước Batch 6 giống hệt). (b) Hộp tóm tắt dài hơn trang (mẫu 45 dòng) tràn khỏi đáy giấy; chỉ có cảnh báo về mục đầu. (c) Tên chương vẫn được in bằng nút TikZ có bề rộng cố định; khoảng hở của ADR-41 đo bằng hộp TeX, mới kiểm trên một mẫu tên rất dài.

## K. Batch 7

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-43 | BUG-30: khoảng thanh → dòng đầu dựa trên hằng chỉnh tay (`XS/head-corr` 13,5, `MC/first` 16,4) và thanh lệch theo chiều sâu nội dung tiêu đề | Hộp tiêu đề có chiều cao và sâu bằng 0. Khoảng chèn được tính: khoảng cách spec − nửa nét thanh − một lead đang áp dụng. **Bỏ** token `XS/head-first`, `XS/head-first-top`, `XS/head-corr`; thêm `XS/first-qc` 19,0, `XS/first-set` 18,2, `XS/first-review` 18,9. `MC/first` giữ tên, nghĩa mới: đỉnh dải → dòng đầu = 15,0. `XS/grp-after` đổi 15,8 (calibrated) → 15,0 (baseline → baseline) | Áp dụng theo đặc tả B7. Ai đã ghi đè ba token bị bỏ bằng `\calcetsetup` sẽ không còn tác dụng |

**BUG-11:** thêm hai alias màu `calcet-figmark` (mặc định teal) và `calcet-endmark` (mặc định COL-19); mỗi khối đặt lại trong phạm vi nhóm của nó. Các khối **không còn** gọi `\blockaccent{red}` khi kết thúc: màu trở lại theo nhóm, nên accent tác giả đặt trước khối được giữ. Màu ■ của Making Connections và Quick Check lấy theo accent: **hypothesis** (không có mẫu).

**BUG-15:** tiêu đề Quick Check mang số mục. Chú dẫn dùng nhãn `calcet.qcans.<mục>` do khối Answers tự đặt; không hiện khi `solutions=off` hoặc không có Answers; lượt đầu chưa có nhãn thì để trống (không in "??"). Cách dàn "ngoặc đứng, chữ nghiêng" là **hypothesis**. Mỗi mục được giả định có **một** cặp Quick Check/Answers; hai cặp trong cùng mục sẽ trùng nhãn. Chuỗi tiếng Anh chưa bản địa hóa (BUG-39).

**BUG-24:** danh sách trong khối: nhãn bắt đầu tại +16,7; `topsep`, `itemsep`, `parsep` bằng 0; danh sách lồng không thụt thêm lần hai; chữ nối tiếp sau danh sách không cộng khoảng cách giữa hai bài (qua móc `para/before`). Bề rộng nhãn và khe (`XS/list-label` 6, `XS/enum-label` 13, `XS/list-sep` 4) là **hypothesis**. Danh sách trong thân sách không đổi. `description` trong bài tập **chưa được xử lý và chưa test**.

**Lỗi có sẵn, chưa xếp batch:** tam giác chú thích hình nằm cao hơn baseline dòng chú thích (đáy tam giác trên baseline 5,0 bp ở hình thân sách, 7,0 bp ở hình bài tập); mã trước Batch 7 giống hệt. Chưa đối chiếu với spec.

## L. Batch 8

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-44 | BUG-20: `dir` của `\calcetfigure` chỉ đổi tam giác, caption vẫn nằm dưới, nên ◀/▶ không chỉ vào hình (trái GR-21). `\exfigure` luôn canh giữa, ▲ | `dir=u` caption dưới (mặc định); `dir=l` caption bên **phải** hình, ◀; `dir=r` caption bên **trái**, ▶; khe 14. `\exfigure[dx=,dir=]` mặc định: mép panel cách mép cột 19,4, caption bên phải đáy; không đủ chỗ (`FIG/side-min`) thì caption xuống dưới và ghi vào log. Trong Focus on Concepts giữ canh giữa, ▲ | Áp dụng theo đặc tả B8. **Đổi hành vi** của khóa `dir` đã đóng băng ở M6 (ghi thêm vào `frozen-api-M6`) |

**BUG-19:** mỗi lần gọi đặt lại mọi khóa theo mặc định của ngữ cảnh. Mặc định `align`: bảng thân `right`, `\calcetfigure` `left` (giữ kết quả nhìn thấy trước đây). Khối hình có bề rộng thật nên `align` có tác dụng.

**BUG-18:** `width=` được chia vào đệm trong cột. Bảng được dàn thử hai lần để tìm số đệm, rồi dàn lần ba. Bộ đếm `equation` và `footnote` được trả lại sau hai lần thử; **bộ đếm khác tăng trong ô bảng sẽ bị đếm ba lần** (chưa có trường hợp thực tế, chưa test).

**BUG-20, bảng bài tập (ADR-16):** nhãn `Table Ex-k`, không dùng bộ đếm `table`. Khóa mới `caption=true|false`, `first=<độ dài>|auto`. Cột đầu của bảng lưới được ép đúng 26,8 bằng cột kiểu `w` khi cột đầu là `l`, `c` hoặc `r`: **chữ rộng hơn sẽ tràn mà không có cảnh báo** (dùng `first=auto`). `TBL/ex-colsep` 3pt, `TBL/ex-before` 24, `TBL/ex-after` 18, `FIG/side-min` 36 là **hypothesis**. Quick Check và Making Connections dùng quy tắc của Exercise Set: **hypothesis**. Bảng mở (`calcetopentable`) trong bài tập chỉ nhận nhãn và quy tắc canh/caption. Chưa test: bảng bài tập trong khung Focus.

**BUG-21:** thêm `\marginphotoimage{file}` cho ảnh lề kế tiếp; thiếu file thì giữ khung 131,9×109,8 và cảnh báo.

**BUG-46:** style mới `calcet area`, `calcet arrow`, `calcet figtext`, `calcet figtext rotated`, `calcet axisname`; TYP `FIGSANS`. Phông `TeXGyreSchola-Italic` vào `env.json` có chủ đích.

**U-12: đóng, PASS.** Dấu ⋮ không chạm kẻ đáy bảng mở: đo vector, chấm thấp nhất của `\calcetvdots` cách kẻ 1,84 bp (ảnh 600 dpi: 1,92); `$\vdots$` cách 4,56 bp (600 dpi). Có phép canh `GUARD-vdots-clear-of-rule`.

**Cảnh báo hộp:** `Overfull` của bảng trong bài tập (`h6`, ghi nợ từ Batch 2) đã hết; mục cho phép bị gỡ khỏi `golden.json`.

**Lỗi có sẵn, chưa xếp batch:** bảng **thân** hẹp hơn dòng "Table n" phía trên thì dòng đó tràn (`Overfull` 7,92 pt ở `p58`; mã trước Batch 8 giống hệt).

## M. Batch 9

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-45 | BUG-50/26 (thi công ADR-12): spec không có mẫu `proof` | `proof` thuộc họ Definition: cùng khung, nhãn, ngắt trang và **dùng chung số `defn`** (nên `\cref` được); thêm `proof*` không số. Không tự chế dấu kết (WL-12): `\calcetproofend` rỗng, định nghĩa lại được | Việc đánh số `proof` là **hypothesis** (ADR-12 chỉ nói "suy ra từ Definition") |
| ADR-46 | U-10: biến thể hộp tiểu sử | Trang recto: đúng mép (63,3 → 565,4). Hộp không vừa phần còn lại của trang thì chuyển **cả hộp** sang trang sau. **Hộp cao hơn một trang chạy khỏi đáy giấy, không cảnh báo** (mẫu 24 đoạn lipsum: đáy hộp 1351 trên trang cao 738). Batch 9 cấm sửa hình học tiểu sử | **APPROVED**, chấp nhận giới hạn (người dùng: "Duyệt ADR-46", 2026-11-26). Không thêm cảnh báo, không đổi mã |

**U-10: đã có kết luận** (recto và chuyển trang đạt; hộp quá dài theo ADR-46). Chưa có mẫu recto trong spec.

**BUG-26:** dấu ◀ chờ đoạn văn kế tiếp. Được nhận: đoạn ở mức ngoài, trong môi trường thường, trong hộp definition/theorem/…/proof và `remark`. Bỏ qua: chú thích chân trang, hộp lề, caption và hộp dựng thử, nội dung vẽ lúc xuất trang. Gặp `\chapter`, `\section`, `\subsection`, một ví dụ mới, khối bài tập hoặc hết tài liệu: dấu đứng riêng kèm cảnh báo. **Hệ quả của quy tắc "đoạn kế nằm trong môi trường":** nếu ngay sau ví dụ là `remark` hay một hộp định nghĩa thì dấu nằm ở cuối hộp đó (`t5-boxes` trang 2). Đoạn trong `minipage` bị bỏ qua. Chưa test: đoạn kế là ô bảng.

**BUG-35:** nét kẻ trên nhãn "Example" có chiều cao làm TeX chèn `\lineskip`, nên token không điều khiển được khoảng cách: trước Batch 9 văn bản → nhãn đo được **39,6** (token ghi 36). Nét kẻ nay không chiếm chiều cao; văn bản → nhãn đúng 34,2. `EX/after-box` 37,53 giữ nguyên khoảng nhìn thấy khung → nhãn (25,55). **Chưa xử lý:** ví dụ đứng ngay sau ví dụ khác vẫn cộng `EX/after` (24, estimated) với khoảng trước ví dụ: baseline cuối → nhãn 46,2 (trước 51,7); spec không có mẫu.

**BUG-45:** khi hộp kết bằng công thức, khoảng dưới công thức bị bỏ và đáy khung cách baseline cuối `DEF/last-baseline` (8,4), hoặc chiều sâu công thức + `DEF/disp-clear` (2, hypothesis) nếu công thức sâu hơn. Phân số cao: đáy khung cách baseline mẫu số 2,1.

**BUG-22:** mỗi môi trường đặt loại tham chiếu riêng bằng `\crefalias`; tên tiếng Anh, chưa bản địa hóa (BUG-39). `p26_proof` không còn là probe được phép lỗi.

## N. Batch 10

Không có ADR mới cần duyệt: các thay đổi theo đúng đặc tả B10.

**BUG-32:** `\calcetann` dựng ngoặc và nhãn thành một hộp có chiều cao thật; baseline nhãn cách baseline công thức 15,2 (display, `align`, trong dòng). Để dòng sau cách nhãn 17,9 cần **hai** giá trị đệm hiệu chỉnh, vì TeX chèn keo khác nhau: `ANN/below` 2,5 (hàng kế trong `align`) và `ANN/below-text` 1,2 (dòng chữ sau display). Ca chữ đo trên dòng có nét cao; dòng không có nét cao có thể lệch. Nhãn trong dòng văn nay **đẩy giãn dòng** (trước đây bị ép chiều cao 0 và đè lên dòng dưới).

**BUG-41:** trong `remark`: toán 8,5 bp, số công thức Times 8, khoảng trên/dưới công thức 15,6/15,7 (`RM/disp-*`, calibrated). Cỡ toán gắn với cỡ chữ 8,001pt chỉ dùng trong `remark`. Cỡ chỉ số `MATH/rm-sub` 6 và `MATH/rm-subsub` 5 là **hypothesis**. Không đổi `\calcet@dispskips` và `DISP/*`.

**BUG-37:** khối `\calcetbulletrow` tự nhận điểm kết: đoạn văn kế cách 23,9 và không thụt; tiêu đề, danh sách, hộp theo sau tự mang khoảng của chúng. **Sửa kèm trong cùng đoạn mã:** hai hàng trước đây cách nhau 12,0, nay 14,9 như danh sách một cột (spec phần 3, CMP-07 biến thể).

**BUG-17:** `TYP-LIST` 8,5/11 **bp**; `\reviewer{tên}[đơn vị]`, đơn vị in nghiêng; cách gọi một tham số vẫn chạy. Cột đo được x = 63,3 / 234,5 / 405,7 (đích 63,3 / 234,4 / 406,0).

**U-06: đã đo, chỉ ghi nhận** (probe `p68`, XeLaTeX, bp, tính từ baseline dòng chính của công thức):

| Ca | termes | stix | Spec |
|---|---|---|---|
| Dòng ngắn → phân số | 9,0 | 9,1 | 8,0 (P4); 7,0–7,4 (P6, công thức 1 dòng) |
| Phân số → chữ | 21,3 | 21,7 | 21–24 |
| Dòng đầy → công thức rất cao | 24,8 | 28,1 | 26,0 |
| Công thức rất cao → chữ | 37,2 | 38,7 | 21–24 (mẫu spec thấp hơn nhiều) |

Phát hiện mới **BUG-55** (mở, chưa xếp batch): khoảng quanh công thức cao lệch số spec ở ba ca (ca 1, 3, 4). Ca 4 so không cùng loại công thức. `DISP/*` không được chỉnh trong batch này.

**U-09: đã có kết luận.** CMP-11 (dòng ISBN ngắt cứng): **PASS** (`GUARD-isbn-lines`). CMP-09 và `TYP-BI12`: **không có lệnh nào hiện thực**; token `TYP-BI12` không được dùng. Phát hiện mới **BUG-56** (mở, chưa xếp batch): thiếu tiểu mục BoldItalic 12 pt của CMP-09.

**Lỗi có sẵn, chưa xếp batch:** (a) hộp tóm tắt mở chương có thể ngắn hơn chữ in bên trong (`t3-hierarchy` trang 1: đáy hộp 293,6, baseline dòng cuối 293,5; mã trước Batch 10 giống hệt); chữ in bằng nút TikZ còn chiều cao đo bằng hộp TeX. (b) Trong `reviewers`, một mục có thể bị cắt giữa hai cột.

**Phông:** `STIXTwoMath-Regular` vào `env.json` do probe U-06.

## O. Batch 11

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-47 | D7: bốn chỗ Blueprint trùng tên nhưng khác chữ ký với giao diện đã đóng băng. Trong LaTeX, `\begin{x}` gọi chính lệnh `\x` | Giữ chữ ký đã đóng băng, không đè: (a) `\chaptersummary{text}` là lệnh; **không có** môi trường `chaptersummary`. (b) `\marginbox[dy]{text}` và (c) `\techmastery[dy]{text}` là lệnh; **không có** môi trường cùng tên. (d) `\calcetfigcap[dir]{text}`, không phải `{dir}{id}{text}`. `\exparts` của Blueprint chính là môi trường `exparts` | **APPROVED** theo D7 = A |
| ADR-48 | Blueprint M4 liệt kê "style `calcet-toc`" nhưng không định nghĩa nó là page style, style TikZ hay kiểu mục lục (bản thi công không dùng `titletoc`, ADR-27) | **Không tạo** đối tượng tên này. Mục lục được điều khiển bằng các macro `\l@...` và token `TOC/*` | **APPROVED** (người dùng: "Duyệt ADR-48", 2026-11-26) |

**BUG-49, tên cộng thêm:** `\calcetcol` (mép trái cột chính của trang đang dựng, số bp), `\calcetrule[full|toc]{y}`, `\calcetoverlay[lớp]{tikz}` (tọa độ trang, rơi vào **trang đang dựng lúc gọi**), `\frontmattertitle{…}` (= `\chapter*`), `\calcetfig` (= `\calcetfigure`), `\widefigure` (= `\calcetfigure[align=block]`, nên mang theo khoảng lệch `TBL/block-dx` 1,6), anchor `calcet.chapter.<n>`, khóa `title=`/`accent=` cho họ definition (và `proof`, `proof*`) và cho bốn khối bài tập. Hai điều kiện để không đổi nghĩa cách gọi cũ: tham số `[...]` của hộp chỉ được đọc là khóa khi **bắt đầu** bằng `title=` hoặc `accent=`; dấu `[` của khối bài tập phải viết **liền sau** `\begin{...}`. `title=` của khối bài tập thay cả tiêu đề (kể cả số mục) và tên trên header. `quickcheckanswers` không có khóa.

**BUG-39 (D8 = A):** bảng nhãn trong `calcet-helpers.sty`; `\calcetlabel`, `\calcetsetlabel{key}{text}`, `\calcetsetlabelf{key}{text có #1}`. Tên trên header chương và tên `\cref` được đặt lại từ bảng này, không sửa `calcet-pagestyles.sty` và `calcet-compat.sty`. Thanh nhãn Focus rộng hơn 99,6 chỉ khi nhãn cần (tiếng Việt: 104,2; tiếng Anh giữ 99,6). **Chuỗi tiếng Việt do bản thi công tự dịch, chưa được người dùng soát.** `\contentsname` lấy từ `babel`. Khung giữ chỗ ảnh cũng được dịch. Chưa bản địa hóa: thông báo cảnh báo trong log.

**Cổng ra:** bản tiếng Anh so từng điểm ảnh với mã trước Batch 11: 96 tài liệu, 373 trang, **không khác điểm nào** (không tính hai tài liệu tiếng Việt). Mọi tên của Blueprint II.3 và các Interface Snapshot được dò: 76 tên, chỉ ba môi trường ở ADR-47 không tồn tại.

## P. Batch 12

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-49 | DoD #5 của Blueprint đòi "0 số cứng ngoài tệp token" | **Sửa DoD #5:** 0 độ dài viết cứng ngoài `calcet-tokens.sty`, **trừ** (a) tọa độ bên trong 10 macro vẽ vector: `calcet@icon@mouse`, `calcet@icon@sunrise`, `techicon`, `calcet@techicon@graph`, `calcet@techicon@cas`, `calcet@tri`, `calcet@check`, `calcet@captri`, `calcetvdots`; (b) ba chỗ do TeX/LaTeX ấn định: `\LoadClass[10pt,…]`, và `1in` ở `calcet-layout.sty`, `calcet-toc.sty`. Danh sách nằm trong `tests/check_hardcode.py` | **APPROVED** theo D6 = B |

**Phạm vi được đếm:** số có đơn vị `bp pt mm cm in em ex mu`, bỏ chú thích và tham chiếu tham số (`#4bp`). **Số không có đơn vị không được đếm** (ví dụ tọa độ `612`, `738` của lưới gỡ lỗi, mặc định `width=120,height=90` của `graphpanel`, hệ số trong `\fpeval`). Quy tắc cũ bỏ sót số đứng ngay sau chữ (`\vskip4bp`): đếm theo quy tắc mới, đầu batch có **69** dòng (bộ đếm cũ báo 60).

**Cổng:** `tests/check-hardcode.sh` gọi `tests/check_hardcode.py`, thoát mã 1 khi có vi phạm, ghi `tests/_build/hardcode.txt`. Chạy trên mã trước Batch 12: 51 dòng ngoài danh sách.

**Bằng chứng không đổi đầu ra:** thay từng module một (9 module); sau mỗi module dựng lại hai engine và so mọi trang ở 150 dpi với ảnh chuẩn: 0 tài liệu khác (788 ảnh trang mỗi lần). Lần so cuối sau khi đánh dấu token: chỉ hai probe mới `p72`, `p73` là không có trong ảnh chuẩn.

**Token công bố mà không module nào đọc:** 48 khóa và 10 TYP ID được giữ nguyên tên, trạng thái thêm `reference-only` qua `\calcetreferenceonly`, lý do ghi theo nhóm ở cuối `calcet-tokens.sty` (hiện trong bảng token khi bật `draft`). Đổi chúng **không có tác dụng**. `STR-23/step-ex` được nối vào mặc định của `graphpanel`; `FIG/tri`, `EX/rule-w`, `FIG/cap-slack` được nối vào mã. Phép canh: `GUARD-unread-tokens-marked`. Giá trị các token mới mang trạng thái `estimated` (chúng là các số trước đây viết cứng), trừ `GR-02/bp` (`exact`).

## Q. Trạng thái cuối đợt khắc phục

Trong 54 lỗi của hồ sơ kiểm toán, **51 lỗi** (và ADD-01) có phép kiểm tự động đang đạt trên cả hai engine; ba lỗi quy trình BUG-29, BUG-52, BUG-54 được đóng bằng chính sản phẩm (bộ hồi quy, sổ ADR này, 10 file ca khó) và không có phép kiểm riêng. Bộ kiểm không còn `XFAIL`. **Điều này không thay cho một lượt tái kiểm toán độc lập.** Còn mở, chưa xếp batch: BUG-55 (khoảng quanh công thức cao), BUG-56 (thiếu tiểu mục BoldItalic 12 pt, CMP-09), và các lỗi có sẵn ghi ở các mục F–O của sổ này. Các giá trị gắn `hypothesis` chưa được đối chiếu với trang mẫu gốc. Bản dịch nhãn tiếng Việt chưa được người dùng soát.

## R. Sau đợt khắc phục: chữ đè lên phần mở chương (LEAD-01)

Lỗi có sẵn, không thuộc 54 lỗi của hồ sơ kiểm toán; sửa theo yêu cầu "Sửa lỗi đè chữ".

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-50 | Phần mở chương được vẽ theo tọa độ trang, không chiếm chỗ trong dòng chảy. Chỉ `\section` tự né; mọi thứ khác đặt ngay sau `\chapter` (đoạn văn, `\subsection`, khối, danh sách, công thức, hình, bộ bài tập) bị in đè lên nó, và `\section` đứng sau lại bị đẩy thêm một khoảng bằng cả vùng mở chương | Phần mở chương **tự giữ chỗ**: một hộp rỗng có baseline tại baseline của mục đầu (ADR-41). Nội dung bắt đầu từ đó (đoạn văn: dòng đầu thấp hơn một dòng). `\section` đứng đầu nằm đúng trên baseline ấy như trước; nếu đã có nội dung (hộp hoặc đường kẻ) thì dùng khoảng thường `SEC/before`. `\label`, `\vspace` không tính là nội dung. Hết chỗ thì **mọi thứ** sang trang sau, không chỉ mục đầu | **APPROVED** (người dùng: "Duyệt ADR-50", 2026-11-27); vị trí bắt đầu của nội dung do đợt này chọn, spec không quy định |

**Hệ quả:** khối cao hơn phần còn lại của trang mở chương sang trang sau. Ở trường hợp hết chỗ, ô số mục trên trang chẵn dời ngang 0,1 bp: trước đây lề được tính trước khi ngắt trang nên lấy theo trang lẻ. Trang đổi so với cuối Batch 12: `t2-grid`, `t2-pagestyles`, `p51_margin_stays` p7 (cả ba vốn có chữ bị đè) và `p54_opener_clearance` p10 (0,1 bp nói trên).

**Đính chính ADR-49:** danh sách macro vẽ vector có **9** macro, không phải 10 (đúng như tên liệt kê trong dòng đó và trong `tests/check_hardcode.py`).

## S. Năm lỗi do bản demo đầy đủ làm lộ ra (LEAD-02 đến LEAD-05)

Lỗi có sẵn, không thuộc hồ sơ kiểm toán; sửa theo yêu cầu "Sửa cả 5 lỗi". Bộ hồi quy trước đó đạt hết mà không bắt được lỗi nào.

| Mã | Nguyên nhân | Cách sửa |
|---|---|---|
| LEAD-02 | `calcettable`, `calcetopentable`: số được tăng trong nhóm của môi trường, nên `\label` đặt sau bảng lấy số của thứ đứng trước, không cảnh báo | Dữ liệu mà `\label` đọc được đưa ra ngoài nhóm. Hành vi nay giống `\calcetfigure`: **trong bài tập, `\label` đặt sau bảng trỏ vào bảng (`Ex-k`)** |
| LEAD-03 | `\subfig` đọc bề rộng hộp sau khi đã dùng hộp (bằng 0) | Đọc bề rộng trước |
| LEAD-04 | `\calcetbulletrow`: ô trái rộng đúng bằng bước cột; ô và dòng chứa hàng nhận được dấu ◀ | Thêm khoảng hở `CMP-07/col-gap`; trong hàng không nhận dấu |
| LEAD-05 | Sau tiêu đề không cấm ngắt trang. Phạm vi **rộng hơn hai lỗi thấy trong demo**: `\section`, `\subsection`, `\calcetsubheading`, `\calcetsubhead` và đáp án Quick Check đều có thể nằm lẻ cuối trang (quét 34 độ cao mỗi loại: 1–8 vị trí lỗi) | `\nobreak` sau tiêu đề, sau lời dẫn mục và vạch của nó. Quét lại: 0 trên 374 vị trí, hai engine. Tiêu đề khối bài tập vốn không lỗi |

| ADR | Bối cảnh | Quyết định | Trạng thái |
|---|---|---|---|
| ADR-51 | Spec cho bước cột `+153.7` nhưng không cho khoảng hở giữa hai cột gạch đầu dòng | Token mới `CMP-07/col-gap` = 12 bp; vị trí cột thứ hai giữ nguyên, ô trái hẹp đi | **APPROVED** (người dùng: "Duyệt ADR-51", 2026-11-27); giá trị vẫn là `hypothesis`, chưa đối chiếu trang mẫu |

**Trang đổi so với bản trước:** `p66_bullets_two_columns` p1 (ô trái hẹp đi) và `t5-counters` p1–2. Trước khi sửa, `t5-counters` có tiêu đề "0.2 TWO" nằm lẻ cuối trang 1.
