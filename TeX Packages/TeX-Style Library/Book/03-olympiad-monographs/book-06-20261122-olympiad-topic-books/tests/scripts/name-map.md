# Bảng ánh xạ tên v2.0 → v3.0 (Phase 1.B.1)

Quy ước: nội bộ `\__olymp_…`/`\l__olymp_…`/`\g__olymp_…` (expl3) hoặc `\ol@…` (cầu nối LaTeX2e); công khai `\olymp…`.
"Giữ" = không đổi; "Alias" = tên cũ vẫn dùng được.

## 1. Tuỳ chọn gói

| v2.0 | v3.0 | Ghi chú |
|---|---|---|
| `nopagecolor` | `nopagecolor` ≡ `pagecolor=false` | giữ |
| `theme=…`, `mode=…` | `theme=…`, `mode=…` | nay qua `l3keys`; trim khoảng trắng |
| — | `pagecolor=true|false` (mặc định false từ v3.0-beta), `shortnames=true|false`, `thmbody=italic|upright`, `palette={...}` | mới |
| — | `geo=tikz|fastgeo|auto`, `geo-degenerate=error|warn` (v3.1.0-alpha) | mới; xem plan-002 |
| — | `\olympsetup{…}` | mới; `theme`/`pagecolor`/`shortnames` khoá sau khi nạp |

## 2. Macro ký hiệu Toán (tên dài mới; tên ngắn do `shortnames`)

| Tên ngắn v2.0 | Tên dài v3.0 | Ghi chú |
|---|---|---|
| `\ord` | `\olympord` | alias nếu chưa bị định nghĩa |
| `\lcm` | `\olymplcm` | idem |
| `\vp[p]` | `\olympvp[p]` | idem |
| `\legendre` | `\olymplegendre` | idem |
| `\pow` | `\olymppow` | idem |
| `\radaxis` | `\olympradaxis` | idem |
| `\crossratio` | `\olympcrossratio` | idem |
| `\directedangle` | `\olympdirectedangle` | idem |
| `\cyc`, `\sym` | `\olympcyc`, `\olympsym` | idem |
| `\listoftheorems` | `\olymplistoftheorems` | xung đột `thmtools`: nạp `thmtools` trước, hoặc `shortnames=false` |

Nếu tên ngắn đã được định nghĩa trước: giữ nghĩa của người dùng và `\PackageWarning` (trước đây `\providecommand` im lặng).

## 3. Cờ, biến, hàm nội bộ

| v2.0 | v3.0 |
|---|---|
| `\ifol@pagecolor`, `\ifol@showhint`, `\ifol@showsol`, `\ifol@inline`, `\ifol@bw`, `\ifol@gchess`, `\ifol@gswap` | `\l__olymp_pagecolor_bool`, `…_showhint_bool`, `…_showsol_bool`, `…_inline_bool`, `…_bw_bool`, `…_grid_chess_bool`, `…_grid_swap_bool`; cầu nối `\ol@ifbw{đúng}{sai}`… |
| `\ol@theme`, `\ol@mode` | `\l__olymp_theme_str`, `\l__olymp_mode_str`; `\ol@iftheme{x}{đúng}{sai}` |
| `\ol@keyoptx` | xoá (thay bằng `\keys_define:nn { vnolympiad }`) |
| `\ol@allhints`, `\ol@allsols`, `\ol@inlbuf` (macro nối bằng `\xappto`) | `\g__olymp_hints_seq`, `\g__olymp_sols_seq`, `\g__olymp_inline_seq` |
| `\ol@hashint`, `\ol@hassol`, `\ol@hassol@<khoá>` | `\g__olymp_cur_hashint_bool`, `\g__olymp_cur_hassol_bool`, `\g__olymp_hassol_prop` |
| `\ifPDFTeX` (iftex) | `\ol@ifpdftex`/`\ol@ifxetex`/`\ol@ifluatex` (module `sys`) |
| `\ifblank`, `\ifdefempty`, `\ifstrequal` (etoolbox) | `\ol@ifblank`, `\ol@ifdefempty`, `\ol@ifstreq` |
| `\olI`, `\olR`, `\olr`, `\olc`, `\olfill`, `\olE`, `\olidx`, `\olPi` | `\ol@angi`, `\ol@angr`, `\ol@gr`, `\ol@gc`, `\ol@gfillc`, `\ol@ge`, `\ol@gidx`, `\ol@pi` |
| `\olCx`, `\olCy` (v2.0, toàn cục) | `\ol@cobx`, `\ol@coby` (cục bộ, từ v2.1) |
| `\pgfkeys` `/olymp/grid`, `/olymp/prob`, `/olymp/ex` | `l3keys` module `vnolympiad / grid`, `/ prob`, `/ ex` (cú pháp `[chess,cell=7mm]` giữ nguyên) |
| `\ol@hintitem`(4), `\ol@solitem`(4) | `\ol@hintitem`(5: số, khoá, mức, nguồn, nội dung), `\ol@solitem`(6: + số mục) — từ v2.1 |

## 4. Style TikZ

| v2.0 | v3.0 |
|---|---|
| `olympangle` | `olymp angle` (alias `olympangle`) |
| `olymptangent` | `olymp tangent` (alias `olymptangent`) |
| `olympbrick` | `olymp brick` (alias `olympbrick`) |
| `gvertex`, `gvertex A/B`, `gedge`, `garc`, `ghighlight`, `gweak` | giữ (đổi sang `olymp graph/…` hoãn tới Phase 3) |

## 5. Lệnh công khai (đổi cách định nghĩa, không đổi cú pháp)

`\NewDocumentCommand` với đối số bắt buộc `+m` (cho phép dòng trống như `\newcommand`): `\olympsection`, `\olympsubsection`,
`\olympmonograph`, `\olymptitlepage`, `\olympexercises`, `\olymphint`, `\olympsol`, `\exhint`, `\walkstep`, `\conbound`,
`\conattain`, `\conconclude`, `\olymppoint`, `\olympright`, `\olympangle`, `\olympcircumcenter`, `\olymporthocenter`,
`\olympfoot`, `\olympcircumcircle`, `\olympimmini`, `\olympcaption`, `\olymptangent`, `\olympcobweb`, `\olympgrid`,
`\olympgridmod`, `\olympbrick`, `\olympngon(at)`, `\olympbibitem`, `\olympshorttitle`, `\resetclaim`, `\olympfrontmatter`,
`\olympmainmatter`, `\olymptableofcontents`.
**Lưu ý:** lệnh `\NewDocumentCommand` là *protected* — không khai triển trong `\edef`.
Các macro mở đầu một ô/hàng bảng (`\notation`, `\notationgroup`, `\atlasrow`, `\feqsub`) giữ `\newcommand` vì TeX cần khai triển chúng để thấy `\omit`/`\multicolumn`/`\cellcolor` đầu ô.

## 6. Thay đổi hành vi có chủ ý (so với v2.0)

| Mục | Thay đổi |
|---|---|
| Danh mục định lý | chỉ các kiểu `olcrimson/olteal/olnavy/olslate/oldefn` (dinhly, bode, menhde, hequa, dinhnghia); định lý tự khai báo bằng kiểu khác không tự vào `\listoftheorems` |
| `\bm` (xelatex/lualatex) | chữ đậm nghiêng (`\mathbfit`) thay vì `\mathbf` |
| `\olTrack` (lualatex) | dãn chữ thật (`microtype tracking`) |
| Tên ngắn trùng | cảnh báo thay vì im lặng |
| `\tableofcontents` chuẩn | không còn bị ghi đè `\l@section`; kiểu riêng chỉ trong `\olymptableofcontents` |
| `olympbib` | chạy với `book`/`report` (`\chapter*`); `\refname` được cấp nếu lớp thiếu |

## 7. Lệnh hình học: nguồn tính toán (plan-002)

| Lệnh | `geo=tikz` (mặc định) | `geo=fastgeo` |
|---|---|---|
| `\olympcircumcenter`, `\olymporthocenter`, `\olympfoot`, `\olympcircumcircle` | TikZ `calc` | `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoSolve{project}`, `\GeoCircle` |
| `\olympangle`, `\olympright` | `angles`/TikZ (góc có thể phản xạ) | `\GeoMarkAngle`, `\GeoMarkRightAngle` (góc nhỏ) |
| `\olymppoint` | TikZ (tự xuất đối tượng `fastgeo` nếu cần) | như bên trái |
| `\olympimport` | — | nhập `\coordinate` thành điểm `fastgeo` |
| `\olympmidpoint`, `\olympcentroid`, `\olympincenter`, `\olympexcenter` | không có | `\GeoMidpoint`, `centroid`, barycenter |
| `\olympreflect`, `\olymppointreflect`, `\olympinvert` | không có | `reflection`, `\GeoPointReflect`, `inversion` |
| `\olympintersect`, `\olympintersectlc`, `\olympintersectcc`, `\olymptangentpoints` | không có | `type=intersection`, `tangent-points` |
| `\olympperp`, `\olympparallel`, `\olympbisector`, `\olympradicalaxis` | không có | `\GeoPerpendicularLineFromPoints`, `parallel-to`, `\GeoAngleBisector`, `\GeoRadicalAxis` |
| `\olympsimson`, `\olympsteiner` | không có | `\GeoSimsonLine`, `\GeoSteinerLine` (qua `\GeoTriangle` nội bộ) |
| `\olympstraight`, `\olympsegment`, `\olympextline`, `\olympequal`, `\olympparallelmark`, `\olymplabelauto` | không có | `\GeoDrawSegment`, `\GeoDrawLine`, `\GeoMarkEqualSegments`, `\GeoAutoLabel` |

Lưu ý tên: trục đẳng phương dùng `\olympradicalaxis` (`\olympradaxis` là ký hiệu toán sẵn có).
