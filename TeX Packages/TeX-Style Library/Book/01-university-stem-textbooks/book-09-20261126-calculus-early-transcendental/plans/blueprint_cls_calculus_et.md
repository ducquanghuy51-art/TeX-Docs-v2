# MASTER IMPLEMENTATION BLUEPRINT & EXECUTION PLAN
**Dự án:** LaTeX `.cls` + `.sty` tái tạo *Calculus: Early Transcendentals, 10e* (engine **LuaLaTeX**, tương thích XeLaTeX)
**Nguồn:** `master_spec_scl_tong_hop.md` (SCL v1–v7, 237 ID) · **Phạm vi lượt này:** chỉ thiết kế & kế hoạch, **không có mã triển khai**
**Quy ước:** `[EXACT]` · `[ESTIMATED]` · `[HYPOTHESIS]`; "STT" = số thứ tự dòng mỗi bảng; đơn vị `bp`; ADR = quyết định kiến trúc.

---

# PHẦN I — TRUY VẾT & QUYẾT ĐỊNH

## I.1 — Ma trận phủ 100 % ID (237/237)

Cột "Trạng thái" lấy từ SCL (trạng thái xấu nhất của ID). Cột "Milestone": M1 Khung/token/phông · M2 Hình học/header-footer/primitive · M3 Phân cấp/mở chương · M4 TOC/icon · M5 Hộp/bộ đếm · M6 Bảng/hình/toán/đồ họa · M7 Bài tập/tích hợp · `—` = không dựng (đã quyết định).

| STT | ID (SCL) | Mô tả ngắn | Trạng thái | Module/tệp | Cơ chế/gói | Milestone |
|---|---|---|---|---|---|---|
| 1 | `COL-01` | Đỏ nhấn CMYK 0/.9/.9/.3 ≈#B1221F: ô vuông, khối chương, số mục, Example/Solution, Chapter Review | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk (+RGB cho screen) | M1 |
| 2 | `COL-02` | Xanh dương 1/.4/0/0 ≈#127BCA: tiêu đề, nhãn định nghĩa, Quick Check, thanh hộp lề | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 3 | `COL-03` | Xanh ngọc 1/0/.3/0 ≈#00ABBF: run-in, Exercise Set, Focus, tam giác ▲◀ | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 4 | `COL-04` | Đen thân K100 ≈#231F20: mực duy nhất (ADR-06) | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk; alias COL-05 | M1 |
| 5 | `COL-05` | Đen gray 0: gộp vào COL-04 (ADR-06) | [EXACT] | `tokens` | alias \colorlet | M1 |
| 6 | `COL-06` | Trắng: số trong ô đỏ, nhãn Focus | [EXACT] | `tokens` | \definecolor gray 1 | M1 |
| 7 | `COL-07` | Xanh ngọc-lục .7/0/.3/0 ≈#4DC3BB: ô vuông tiểu mục | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 8 | `COL-08` | Vàng nhạt 0/.02/.15/0 =#FFF8D7: hộp tóm tắt chương, tiểu sử, dải Making Connections | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 9 | `COL-09` | Xám K30 ≈#BDBCBC: viền hộp định nghĩa, hộp chú thích hình | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 10 | `COL-10` | Xanh đường cong .7/.2/0/0 (1,12 bp) | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 11 | `COL-11` | Tím cát tuyến .3/.7/0/0 (0,75 bp) | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 12 | `COL-12` | Cam-đỏ gióng 0/.8/.6/0 (biến thể .05/.8/.6/0) | [EXACT] | `tokens` | \definecolor cmyk (2 tên) | M1 |
| 13 | `COL-13` | Xanh nhạt vùng diện tích .1/0/0/.1 ≈#CFE8F2 | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 14 | `COL-14` | Xanh nhạt ô tiêu đề bảng .2/.08/0/0 | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 15 | `COL-15` | Vàng Technology Mastery 0/0/.2/0 ≈#FFFCCC | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 16 | `COL-16` | Xanh lá nhạt hộp ghi chú, nền panel đồ thị .1/0/.1/0 ≈#E6F6E5 | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 17 | `COL-17` | Xám K40: lưới/viền hình 1.1.18 | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 18 | `COL-18` | Xám K50: lưới hình bài tập | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 19 | `COL-19` | Xanh ngọc nhạt .5/0/.15/0: ■ Exercise Set | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 20 | `COL-20` | Vàng icon Graphing 0/.1/.3/0 | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 21 | `COL-21` | Xanh nhạt icon CAS .2/0/.1/0 | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 22 | `COL-22` | Cam .1/.5/1/0 ≈#E08417: khung ảnh, Making Connections | [EXACT]/[ESTIMATED] | `tokens` | \definecolor cmyk | M1 |
| 23 | `COL-23` | Đỏ nhạt 0/.45/.45/.15: ■ Chapter Review | [EXACT] | `tokens` | \definecolor cmyk | M1 |
| 24 | `TYP-BODY` | Times 10/12 canh đều, hyphenation | [EXACT] | `fonts` | \setmainfont + \normalsize | M1 |
| 25 | `TYP-IT` | Times-Italic 10: tên sách, nhấn nhẹ (\emph) | [EXACT] | `fonts` | \itshape | M1 |
| 26 | `TYP-BF` | Times-Bold 10: từ khóa dẫn | [EXACT] | `fonts` | \bfseries | M1 |
| 27 | `TYP-BI` | BoldItalic: 10 pt thuật ngữ chính; 12 pt sub-heading (CMP-09) | [EXACT] (10 pt) / [HYPOTHESIS] (12 pt giữa trang) | `fonts` | \NewDocumentCommand \term + tham số size | M1 |
| 28 | `TYP-OPEN` | Formata-Regular 27 HOA COL-02 (tên chương/mục mở) | [EXACT] | `fonts` | \newfontfamily sans-regular | M1 |
| 29 | `TYP-SEC` | Formata-Medium 13,5 HOA COL-02 | [EXACT] | `fonts` | sans-medium | M1 |
| 30 | `TYP-RUNIN` | Formata-Medium 11 COL-03 | [EXACT] | `fonts` | sans-medium | M1 |
| 31 | `TYP-SUBH` | Formata-Medium 10,5 ≈COL-02 (Ack) | [EXACT]/[ESTIMATED] | `fonts` | sans-medium | M1 |
| 32 | `TYP-LIST` | Times 8,5/11 danh sách tên ragged-right | [EXACT] | `fonts` | \fontsize | M1 |
| 33 | `TYP-HEAD` | Header tiền phần: Formata-Bold + Medium 9 | [EXACT] | `fonts` | sans-bold/medium | M1 |
| 34 | `TYP-FOLIO` | Folio chân Formata 9 (Medium tiền phần; Bold chính văn) | [EXACT] | `fonts` | sans-medium/bold | M1 |
| 35 | `TYP-BUL` | Bullet • 12 pt | [EXACT] | `fonts` | \textbullet cỡ 12 | M1 |
| 36 | `TYP-MATH` | MTMI 10 pt; sub 6,6/7; ± 4,8; ε=\epsilon | [EXACT] | `fonts+math` | unicode-math (ADR-04) | M1 |
| 37 | `TYP-TOCCH` | Formata-Medium 12 HOA COL-02; số chương 14 trắng; số trang 11 | [EXACT] | `fonts` | sans-medium | M1 |
| 38 | `TYP-TOCSEC` | Số mục Medium 10 COL-01; tiêu đề Regular 10; số trang Medium 9; pitch 13,95 | [EXACT] | `fonts` | sans | M1 |
| 39 | `TYP-TOCAPP` | Phụ lục: chữ cái Medium 12 COL-01; tiêu đề HOA COL-02 x=224,7 | [EXACT] | `fonts` | sans-medium | M1 |
| 40 | `TYP-TOCLT` | Formata-Light 12 HOA COL-01 (Answers/Index) | [EXACT] | `fonts` | sans-light | M1 |
| 41 | `TYP-TOCBLK` | Formata-Medium 12 đen (APPENDICES, WEB…) | [EXACT] | `fonts` | sans-medium | M1 |
| 42 | `TYP-TOCDESC` | Formata-Regular 10/12 + Italic; "/" từ math | [EXACT] | `fonts` | sans-regular/italic | M1 |
| 43 | `TYP-CHNUM` | Formata-Light 60 trắng baseline 78,0 | [EXACT] | `fonts` | sans-light | M1 |
| 44 | `TYP-SUMM` | Formata-Regular 8/12 hộp tóm tắt | [EXACT] | `fonts` | sans-regular | M1 |
| 45 | `TYP-MNOTE` | Times-Italic 9/12 ghi chú vùng trái | [EXACT] | `fonts` | \itshape | M1 |
| 46 | `TYP-CAPT` | Times 6 pt credit ảnh | [EXACT] | `fonts` | \fontsize | M1 |
| 47 | `TYP-SECNUM` | Formata-Medium 11 trắng trong ô đỏ | [EXACT] | `fonts` | sans-medium | M1 |
| 48 | `TYP-INTRO` | Times-Italic 10/12 đoạn dẫn mục | [EXACT] | `fonts` | \itshape | M1 |
| 49 | `TYP-SUBSEC` | Formata-Medium 9,5 HOA COL-02 | [EXACT] | `fonts` | sans-medium | M1 |
| 50 | `TYP-DEFLBL` | Số Bold 10 COL-02 + nhãn BoldSC 10 (small caps đậm thật) | [EXACT] | `fonts` | \scshape\bfseries hoặc fallback (ADR-02) | M1 |
| 51 | `TYP-FIGCAP` | Times-Bold 8 "Figure 1.1.n" / "Figure Ex-n" / "Table Ex-n" | [EXACT] | `fonts` | \bfseries \fontsize{8} | M1 |
| 52 | `TYP-FIGLBL` | Nhãn hình: Times-Italic 7,5/8; Times 9; TradeGothic 7,5/8 | [EXACT] | `fonts` | ADR-05 | M1 |
| 53 | `TYP-EXLBL` | Formata-Medium 10 COL-01 "Example n" | [EXACT] | `fonts` | sans-medium | M1 |
| 54 | `TYP-SOL` | Times-BoldItalic 11 COL-01 "Solution." | [EXACT] | `fonts` | \bfseries\itshape | M1 |
| 55 | `TYP-TBLCAP` | Times-Bold 9 canh giữa tiêu đề bảng | [EXACT] | `fonts` | \bfseries | M1 |
| 56 | `TYP-TBL` | Ô bảng Times 9 (8 cho bảng rộng); RomanSC 9 | [EXACT] | `fonts` | \fontsize | M1 |
| 57 | `TYP-MBOX` | Formata-Regular 7/10 hộp lề, MTMI 8 | [EXACT] | `fonts` | sans-regular | M1 |
| 58 | `TYP-TMHEAD` | Formata-Bold 7,5 HOA COL-02 "TECHNOLOGY MASTERY" | [EXACT] | `fonts` | sans-bold | M1 |
| 59 | `TYP-MCAPT` | Times-Italic 8 pitch 9,5 chú thích ảnh lề | [EXACT]/[ESTIMATED] | `fonts` | \itshape | M1 |
| 60 | `TYP-EQN` | Công thức hiển thị 10 pt căn giữa; số "(n)" canh phải | [EXACT] | `math` | amsmath + \tag | M1 |
| 61 | `TYP-RUNHEAD` | Header chính văn Formata-Medium 9 + Bold 9, baseline 42,9 | [EXACT] | `fonts+pagestyles` | sans | M1 |
| 62 | `TYP-QCHEAD` | ✔ Zapf 19 + Formata-Medium 10 HOA + chú dẫn Formata 8 | [EXACT] | `fonts` | pifont \ding{52} | M1 |
| 63 | `TYP-EXSETHEAD` | Formata-Medium 10 HOA tiêu đề khối bài tập (accent) | [EXACT] | `fonts` | sans-medium | M1 |
| 64 | `TYP-EXRANGE` | Nhãn dải bài Formata-Medium 9 (accent) | [EXACT] | `fonts` | sans-medium | M1 |
| 65 | `TYP-EXBODY` | Times 9,5/11,5 thân bài tập | [EXACT] | `fonts` | \fontsize{9.5}{11.5} | M1 |
| 66 | `TYP-EXNUM` | Số bài Times-Bold 9,5 canh phải tại +11,8 | [EXACT] | `fonts` | \bfseries | M1 |
| 67 | `TYP-EXPART` | Phần con (a)(b) Times 9,5 lưới | [EXACT] | `fonts` | \fontsize | M1 |
| 68 | `TYP-WRITING` | "Writing" Formata-Medium 9 accent | [EXACT] | `fonts` | sans-medium | M1 |
| 69 | `TYP-FOCUSLBL` | Formata-Bold 7,5 trắng giãn chữ | [EXACT]/[ESTIMATED] | `fonts` | sans-bold + \addfontfeature{LetterSpace} | M1 |
| 70 | `TYP-ANS` | Đáp án Times 9,5, số COL-02 Bold, gap 11,8 | [EXACT] | `fonts` | \fontsize | M1 |
| 71 | `TYP-ENDMARK` | ■ Zapf 8 accent tint | [EXACT] | `fonts` | pifont \ding{110} | M1 |
| 72 | `TYP-SIDEBAR` | Formata-Regular 8/10 hộp nhận xét | [EXACT] | `fonts` | sans-regular | M1 |
| 73 | `TYP-BIO` | Times 9/11 (pitch 10,95) hộp tiểu sử | [EXACT] | `fonts` | \fontsize{9}{11} | M1 |
| 74 | `TYP-BIOCRED` | Times 6 + Italic 6 credit tiểu sử | [EXACT] | `fonts` | \fontsize{6} | M1 |
| 75 | `TYP-ANNOT` | Nhãn underbrace MTMI 7 | [EXACT] | `math` | \underbrace + \scriptsize | M1 |
| 76 | `STR-01` | Kẻ heading 1,0 bp, tràn mép (ADR-07) | [EXACT] | `graphics` | TikZ overlay full-width | M2 |
| 77 | `STR-02` | Khối đỏ 71,7×107,6 bp; x 206,7 (tiền phần) / 266,5 (chương) | [EXACT] | `graphics` | TikZ \fill | M2 |
| 78 | `STR-03` | Ô vuông 23,9×23,9 COL-01, đè lên kẻ | [EXACT] | `graphics` | TikZ node | M2 |
| 79 | `STR-04` | Dấu cắt (không thuộc thiết kế) | [EXACT] | `—` | bỏ qua (GR-09); tùy chọn grid debug | M2 |
| 80 | `STR-05` | Kẻ TOC 1,0 bp dài 484,2 neo cột − 47,8 | [EXACT] | `graphics` | TikZ | M2 |
| 81 | `STR-06` | Icon chuột (nền đỏ) & mặt trời mọc (raster) | [EXACT] kích thước | `icons` | TikZ vẽ gần đúng/placeholder (ADR-18) | M4 |
| 82 | `STR-07` | Kẻ đỏ mảnh đóng đoạn dẫn 1,0 COL-01 | [EXACT] | `graphics` | \rule hoặc TikZ | M3 |
| 83 | `STR-08` | Viền hộp định nghĩa 1,0 COL-09 | [EXACT] | `boxes` | tcolorbox boxrule=1bp | M5 |
| 84 | `STR-09` | Ô vuông tiểu mục 7×7 COL-07 treo 11,9 | [EXACT] | `graphics` | TikZ node (\llap) | M3 |
| 85 | `STR-10` | Thanh đỏ dọc 47,82 mép phải | [EXACT] | `graphics` | TikZ overlay page-edge | M3 |
| 86 | `STR-11` | Chữ nhật vàng đè thanh đỏ | [EXACT] | `graphics` | TikZ \fill (z-order GR-16) | M3 |
| 87 | `STR-12` | Trục toạ độ 0,5 bp K100 + đầu mũi tên | [EXACT] | `icons` | TikZ style | M6 |
| 88 | `STR-13` | Đường cong 1,12 COL-10; chấm ø≈3 | [EXACT]/[ESTIMATED] | `icons` | TikZ style | M6 |
| 89 | `STR-14` | Lưới bảng 0,5 COL-02 | [EXACT] | `floats` | \arrayrulecolor + \arrayrulewidth | M6 |
| 90 | `STR-15` | Gióng đứt 0,6 COL-12; mũi tên Left/Right side | [EXACT] | `icons` | TikZ style | M6 |
| 91 | `STR-16` | Thanh trên hộp lề 1,99 COL-02 | [EXACT] | `boxes` | tcolorbox overlay | M5 |
| 92 | `STR-17` | Tam giác nhãn 5,8×5,8 (▲▶◀), màu theo accent | [EXACT] | `graphics` | TikZ \node isosceles triangle | M2 |
| 93 | `STR-18` | Hộp chú thích trong hình 0,75 COL-09 | [EXACT] | `icons` | TikZ style | M6 |
| 94 | `STR-19` | Kẻ mảnh trên nhãn Example 0,5 COL-01 | [EXACT] | `boxes` | \rule | M5 |
| 95 | `STR-20` | Thanh khối 1,99 trọn khối, baseline+7,0, 4 màu accent | [EXACT] | `graphics` | \rule/TikZ | M7 |
| 96 | `STR-21` | Viền Focus 0,5 COL-03 hở ở chỗ ngắt | [EXACT] | `exercises` | tcolorbox enhanced jigsaw | M7 |
| 97 | `STR-22` | Thanh nhãn Focus 12,95 COL-03 | [EXACT] | `exercises` | TikZ overlay | M7 |
| 98 | `STR-23` | Panel đồ thị: nền COL-16, lưới 0,5, bước 6,78/14,84 | [EXACT] | `icons` | TikZ grid | M6 |
| 99 | `STR-24` | Icon Graphing/CAS 8,8×9,0 | [EXACT] | `icons` | TikZ | M6 |
| 100 | `STR-25` | Blank 35,9 bp 0,5 bp | [EXACT] | `exercises` | \rule | M7 |
| 101 | `STR-26` | Thanh dọc remark 1,99 COL-02 | [EXACT] | `boxes` | tcolorbox borderline west | M5 |
| 102 | `STR-27` | Khung ảnh chân dung 1,0 COL-22 ngoài ảnh | [EXACT] | `boxes` | \fcolorbox boxrule 1bp | M5 |
| 103 | `STR-28` | Nền hộp tiểu sử COL-08 502,2×188,4 | [EXACT] | `boxes` | tcolorbox colback | M5 |
| 104 | `STR-29` | Dải nền bleed Making Connections | [EXACT] | `exercises` | TikZ overlay (ADR-17) | M7 |
| 105 | `STR-30` | Thanh phân số 0,43 bp | [EXACT] | `math` | \frac rule thickness (mathtools) | M6 |
| 106 | `GEO-01` | Khổ 612×738 bp, 2 mặt, openright | [EXACT] | `layout` | geometry paper + book twoside,openright | M2 |
| 107 | `GEO-02` | Khối chữ 502,2 bp; recto 63,3→565,4; verso 47,1→549,3; dịch 16,1 | [EXACT]/[ESTIMATED] | `layout` | \oddsidemargin/\evensidemargin độc lập | M2 |
| 108 | `GEO-03` | Cột chính 358,7; vùng trái 143,5; luôn bên trái | [EXACT] | `layout` | \textwidth=358,7bp + adjustwidth | M2 |
| 109 | `GEO-04` | Lưới dọc: header 42,9; dòng đầu 67,0; folio 719,0/709,8 | [EXACT] | `layout+pagestyles` | \topskip, absolute header | M2 |
| 110 | `GEO-05` | ID dùng 2 nghĩa: (a) P2 độ rộng dòng TOC ≈ x₁ khối chữ [HYPOTHESIS]; (b) P6 hằng treo 11,9 [EXACT] → tách GEO-05a/05b (ADR-24) | [HYPOTHESIS] (a) / [EXACT] (b) | `toc + tokens` | token dim hang=11.9bp; TOC \contentsmargin | M2 |
| 111 | `GEO-06` | Hai cột bài tập 239,1–239,4, khe 23,9 | [EXACT] | `exercises` | multicols \columnsep=23.9bp | M7 |
| 112 | `GEO-07` | Hộp tiểu sử 502,2×188,4, đệm 6,0, khe 12,0 | [EXACT] | `boxes` | tcolorbox + multicols | M5 |
| 113 | `CMP-01` | Slug in ấn (bỏ qua) | [EXACT] | `—` | không dựng (GR-09) | M2 |
| 114 | `CMP-02` | Running head tiền phần chẵn/lẻ | [EXACT] | `pagestyles` | fancyhdr style front | M2 |
| 115 | `CMP-03` | Folio chân trang mở mục (tách 03a/03b) | [EXACT] | `pagestyles` | fancyhdr plain variants | M2 |
| 116 | `CMP-03a` | Folio tiền phần Medium 9, baseline 719,0 | [EXACT] | `pagestyles` | \fancypagestyle{calcet-open-front} | M2 |
| 117 | `CMP-03b` | Folio mở chương chính văn Bold 9, baseline 709,8 | [EXACT]/[HYPOTHESIS] (nguyên nhân) | `pagestyles` | \fancypagestyle{calcet-open-chapter} | M2 |
| 118 | `CMP-04` | Mở mục tiền phần: khối đỏ + tiêu đề 27 pt | [EXACT] | `hierarchy` | \frontmattertitle overlay | M3 |
| 119 | `CMP-05` | Section heading: ô vuông + kẻ tràn lề (biến thể số trong ô) | [EXACT] | `hierarchy` | titlesec + TikZ | M3 |
| 120 | `CMP-06` | Run-in + quy tắc thụt đầu dòng (không thụt sau heading/display/hộp) | [EXACT] | `hierarchy` | \runin + \@afterindentfalse | M3 |
| 121 | `CMP-07` | Bullet 12 bp/3 pt/12 pt; biến thể 2 cột x=360,4 | [EXACT] | `hierarchy` | enumitem + multicols | M3 |
| 122 | `CMP-08` | Khối 3 cột reviewer | [EXACT]/[ESTIMATED] | `frontmatter` | multicols 3, \hangindent | M3 |
| 123 | `CMP-09` | Sub-heading BoldItalic 12 pt | [EXACT] | `hierarchy` | \subsection* tùy biến | M3 |
| 124 | `CMP-10` | Đoạn cảm ơn toàn khối không thụt | [EXACT] | `frontmatter` | adjustwidth | M3 |
| 125 | `CMP-11` | Dòng ISBN ngắt cứng | [EXACT] | `frontmatter` | \raggedright \\ | M3 |
| 126 | `CMP-12` | Hàng chương TOC | [EXACT] | `toc` | titletoc \titlecontents + TikZ | M4 |
| 127 | `CMP-13` | Mục TOC chương.mục (không leader) | [EXACT] | `toc` | \titlecontents{section} | M4 |
| 128 | `CMP-14` | Mục phụ lục A–D | [EXACT] | `toc` | \titlecontents + tham số | M4 |
| 129 | `CMP-15` | Answers/Index (Light đỏ) | [EXACT] | `toc` | \titlecontents | M4 |
| 130 | `CMP-16` | Khối web (Web Appendices/Projects) | [EXACT] | `toc` | macro \tocwebblock | M4 |
| 131 | `CMP-17` | Mở chương (thanh đỏ, kẻ, khối đỏ+số, tên, ảnh, credit, ghi chú, tóm tắt) | [EXACT] | `hierarchy` | \chapter + overlay + hook | M3 |
| 132 | `CMP-18` | Ghi chú nghiêng vùng trái | [EXACT]/[ESTIMATED] | `hierarchy` | TikZ overlay anchored | M3 |
| 133 | `CMP-19` | Hộp tóm tắt chương (COL-08, tràn mép phải) | [EXACT] | `hierarchy` | TikZ overlay | M3 |
| 134 | `CMP-21` | Đoạn dẫn đầu mục + kẻ đỏ mảnh | [EXACT] | `hierarchy` | \sectionintro | M3 |
| 135 | `CMP-22` | Heading tiểu mục: ô vuông COL-07 + chữ xanh HOA 9,5 | [EXACT] | `hierarchy` | titlesec \subsection | M3 |
| 136 | `CMP-23` | Hộp định nghĩa (viền K30, nhãn 0.1.1 DEFINITION, đệm 7,0) | [EXACT]/[ESTIMATED] | `boxes` | tcolorbox breakable | M5 |
| 137 | `CMP-24` | Running head chính văn (verso folio+Chapter; recto mục+folio) | [EXACT] | `pagestyles` | fancyhdr + \markright theo khối | M2 |
| 138 | `CMP-25` | Hình bên lề ≤131,9 + ▲ | [EXACT] | `floats` | \calcetmarginfig (overlay, non-float) | M6 |
| 139 | `CMP-26` | Hình rộng, nhãn (a)(b), ▶/▲ góc dưới | [EXACT]/[HYPOTHESIS] | `floats` | adjustwidth + minipage | M6 |
| 140 | `CMP-27` | Khối Example + Solution + ◀ (gap 6,0) | [EXACT] | `boxes` | \newenvironment{example} | M5 |
| 141 | `CMP-28` | Công thức hiển thị có số, bảng khoảng cách | [EXACT]/[ESTIMATED] (tham số TeX) | `math` | amsmath + \abovedisplay*skip | M6 |
| 142 | `CMP-29` | Bảng rộng 2 hàng (Table 1.1.1/Ex/Review) | [EXACT] | `floats` | array + colortbl | M6 |
| 143 | `CMP-30` | Bảng 3 đường kẻ ngang | [EXACT] | `floats` | booktabs | M6 |
| 144 | `CMP-31` | Hộp ghi chú bên lề xanh lá + thanh trên | [EXACT] | `boxes` | tcolorbox + overlay | M5 |
| 145 | `CMP-32` | Technology Mastery | [EXACT] | `boxes` | tcolorbox | M5 |
| 146 | `CMP-33` | Ảnh bên lề + credit + chú thích | [EXACT] | `floats` | placeholder box + captions | M6 |
| 147 | `CMP-34` | Quick Check Exercises | [EXACT] | `exercises` | env quickcheck | M7 |
| 148 | `CMP-35` | Quick Check Answers (theo dòng chảy) | [EXACT] | `exercises` | env quickcheckanswers | M7 |
| 149 | `CMP-36` | Exercise Set heading + legend icon | [EXACT] | `exercises` | env exerciseset | M7 |
| 150 | `CMP-37` | Đoạn mô tả nhóm bài (nhãn dải + ■) | [EXACT] | `exercises` | \exgroup | M7 |
| 151 | `CMP-38` | Bài tập (số treo, lưới phần con) | [EXACT] | `exercises` | \exercise + exparts | M7 |
| 152 | `CMP-39` | Focus on Concepts | [EXACT] | `exercises` | tcolorbox enhanced jigsaw | M7 |
| 153 | `CMP-40` | Icon công nghệ treo (Graphing, CAS); treo −3,9/−4,3 | [EXACT]/[ESTIMATED] | `exercises` | \techicon (graph/cas) + hung left | M7 |
| 154 | `CMP-41` | Panel đồ thị trên lưới | [EXACT] | `icons` | tikz style graphpanel | M6 |
| 155 | `CMP-42` | Hộp tiểu sử | [EXACT] | `boxes` | env biography | M5 |
| 156 | `CMP-43` | Hộp nhận xét thanh dọc | [EXACT] | `boxes` | env remark | M5 |
| 157 | `CMP-44` | Chapter Review Exercises | [EXACT] | `exercises` | env chapterreview | M7 |
| 158 | `CMP-45` | Chapter Making Connections (dải bleed) | [EXACT] | `exercises` | env makingconnections | M7 |
| 159 | `GR-01` | Ngôn ngữ nguồn tiếng Anh, canh đều, hyphenation | [EXACT] | `fonts` | babel/polyglossia english | M1 |
| 160 | `GR-02` | Đơn vị gốc bp; cỡ chữ pt (1 bp=1,00375 pt) | [EXACT] | `tokens` | quy ước tokens | M1 |
| 161 | `GR-03` | 2 mặt, mục mới trang lẻ | [EXACT] | `cls` | openright | M1 |
| 162 | `GR-04` | Folio La Mã (tiền phần); header/footer theo loại trang | [EXACT] | `pagestyles` | \pagenumbering | M2 |
| 163 | `GR-05` | Màu nhấn đỏ/xanh dương/xanh ngọc, CMYK | [EXACT] | `tokens` | \blockaccent (GR-20) | M1 |
| 164 | `GR-06` | Kẻ section tràn mép, ô vuông đè kẻ | [EXACT] | `graphics` | z-order overlay | M2 |
| 165 | `GR-07` | Khoảng cách: 12 pt/12 pt run-in/6 pt/3 pt | [EXACT] | `layout` | \parskip \itemsep | M2 |
| 166 | `GR-08` | Ligature fi/fl, không \frenchspacing | [EXACT] | `fonts` | fontspec Ligatures=TeX | M1 |
| 167 | `GR-09` | Slug/dấu cắt loại bỏ | [EXACT] | `—` | không dựng | M1 |
| 168 | `GR-10` | Toolchain: Termes + calibration Formata | [EXACT] | `fonts` | ADR-02/03 | M1 |
| 169 | `GR-11` | Xanh=đơn vị có tiêu đề; đen=nhóm; đỏ=số | [EXACT] | `tokens` | quy ước màu | M1 |
| 170 | `GR-12` | Chương TOC tách trang không lặp | [EXACT] | `toc` | titletoc không \continued | M4 |
| 171 | `GR-13` | Keo dọc giữa chương TOC ≈ 23 (20,6–27,0) | [HYPOTHESIS] | `toc` | \vspace plus/minus (ADR-14) | M4 |
| 172 | `GR-14` | Chương từ 0; số lớn; mục chương.mục.thứ-tự | [EXACT] | `hierarchy` | \setcounter{chapter}{-1} | M3 |
| 173 | `GR-15` | Khoảng sau heading theo loại phần tử kế (23,9/29,9/11,9) | [EXACT] | `hierarchy` | titlesec \titlespacing + \afterheading | M3 |
| 174 | `GR-16` | Z-order trang mở chương | [EXACT] | `hierarchy` | thứ tự \draw trong hook | M3 |
| 175 | `GR-17` | Đánh số hình/bảng/định nghĩa c.s.n, ví dụ n, công thức (n) | [EXACT]/[HYPOTHESIS] | `math+boxes` | counters reset section | M5 |
| 176 | `GR-18` | Tam giác ▲▶ xanh ngọc (hình), ▶ mở/◀ kết ví dụ đỏ | [EXACT] | `graphics` | \calcettri | M2 |
| 177 | `GR-19` | Thứ tự khối cuối mục (Answers theo dòng chảy) | [EXACT] | `exercises` | \vspace flexible (ADR-14) | M7 |
| 178 | `GR-20` | Màu nhấn theo thành phần \blockaccent | [EXACT] | `tokens` | \calcetaccent{...} | M1 |
| 179 | `GR-21` | Tam giác nhãn hình chỉ vào hình | [EXACT] | `floats` | \calcetfigcap{dir} | M6 |
| 180 | `GR-22` | Thang cỡ chữ 10/12; 9,5/11,5; 9/10,95; 8/10 | [EXACT] | `fonts` | class sizes | M1 |
| 181 | `GR-23` | Example và công thức reset theo mục | [EXACT] | `math+boxes` | \counterwithin | M5 |
| 182 | `GR-24` | Formata=lời bình/hướng dẫn; Times=tường thuật | [EXACT]/[HYPOTHESIS] | `fonts` | quy ước style | M1 |
| 183 | `GR-25` | Bộ đếm bài tập và Figure Ex-n reset theo khối | [EXACT] | `exercises` | \counterwithin | M7 |
| 184 | `WL-01` | Header trang lẻ tiếp theo (đã giải P2) | RESOLVED | `pagestyles` | CMP-02 | M2 |
| 185 | `WL-02` | Tiêu đề 2 dòng | [HYPOTHESIS] | `hierarchy` | ADR-13 | M3 |
| 186 | `WL-03` | Heading trang chẵn dịch 16,1 (đã giải P2) | RESOLVED | `hierarchy` | CMP-05 | M3 |
| 187 | `WL-04` | \textheight: đáy baseline 694,0 (đã giải P4 [ESTIMATED]) | RESOLVED [ESTIMATED] | `layout` | ADR-08 | M2 |
| 188 | `WL-05` | Cân cột: không cân, chảy tuần tự (đã giải P5) | RESOLVED | `exercises` | multicols \raggedcolumns | M7 |
| 189 | `WL-06` | BoldItalic 12 pt giữa trang | [HYPOTHESIS] | `hierarchy` | ADR-13 | M3 |
| 190 | `WL-07` | Công thức hiển thị (đã giải P4) | RESOLVED | `math` | CMP-28 | M6 |
| 191 | `WL-08` | Phông Formata thay thế | OPEN | `fonts` | ADR-03 | M1 |
| 192 | `WL-09` | Margin note thật (đã giải P4) | RESOLVED | `boxes` | CMP-31/32 | M5 |
| 193 | `WL-10` | Bộ đếm (tách 10b, 10c) | SPLIT | `—` | — | — |
| 194 | `WL-10b` | Reset bài tập/Figure Ex (đã giải P7) | RESOLVED | `exercises` | GR-25 | M7 |
| 195 | `WL-10c` | Reset hình/bảng/định nghĩa ở ranh giới | OPEN | `math+boxes` | ADR-11 | M5 |
| 196 | `WL-11` | Hộp định lý/cảnh báo | OPEN | `boxes` | ADR-12 | M5 |
| 197 | `WL-12` | Dấu kết chứng minh; ký hiệu | OPEN | `boxes` | ADR-12 | M5 |
| 198 | `WL-13` | Hợp nhất K100/gray 0 (đã giải P5) | RESOLVED [HYPOTHESIS] | `tokens` | ADR-06 | M1 |
| 199 | `WL-14` | Lệch 6 bp dòng đầu sau tiêu đề mở mục | [HYPOTHESIS] | `hierarchy` | ADR-13 | M3 |
| 200 | `WL-15` | Kẻ STR-05 verso tràn 15,0 | [HYPOTHESIS] | `toc` | ADR-07 | M4 |
| 201 | `WL-16` | Độ rộng dòng TOC | [HYPOTHESIS] | `toc` | ADR-14 | M4 |
| 202 | `WL-17` | Keo dọc TOC | [HYPOTHESIS] | `toc` | ADR-14 | M4 |
| 203 | `WL-18` | Buộc APPENDICES sang trang mới | [HYPOTHESIS] | `toc` | ADR-14 (\needspace) | M4 |
| 204 | `WL-19` | Icon (tách 19b; công nghệ giải P5) | SPLIT | `—` | — | — |
| 205 | `WL-19b` | Icon STR-06 tiền phần | OPEN | `icons` | ADR-18 | M4 |
| 206 | `WL-20` | TOC mini đầu chương (đã giải P3) | RESOLVED | `hierarchy` | CMP-17 không có TOC mini | M3 |
| 207 | `WL-21` | Header/footer chính văn (đã giải P4) | RESOLVED | `pagestyles` | CMP-24 | M2 |
| 208 | `WL-22` | Mở chương trên trang chẵn | OPEN | `hierarchy` | ADR-21 (mirror policy) | M3 |
| 209 | `WL-23` | Neo khối đỏ chương 266,5 | [HYPOTHESIS] | `hierarchy` | ADR-21 | M3 |
| 210 | `WL-24` | Nhãn hộp THEOREM/WARNING/NOTE | OPEN | `boxes` | ADR-12 | M5 |
| 211 | `WL-25` | Heading tiểu mục 2 dòng/giữa trang | [HYPOTHESIS] | `hierarchy` | ADR-13 | M3 |
| 212 | `WL-26` | Hộp định nghĩa ngắt trang | OPEN | `boxes` | ADR-12 | M5 |
| 213 | `WL-27` | Margin note vs hộp (đã giải P4) | RESOLVED | `boxes` | CMP-31 | M5 |
| 214 | `WL-27b` | Neo hộp bên lề với dòng văn | [HYPOTHESIS] | `boxes` | ADR-23 | M5 |
| 215 | `WL-28` | Hộp tóm tắt chương thay đổi theo chương | OPEN | `hierarchy` | ADR-21 (độ cao theo nội dung) | M3 |
| 216 | `WL-29` | Bullet 2 cột: cột 2 x=360,4 | [HYPOTHESIS] | `hierarchy` | ADR-21 | M3 |
| 217 | `WL-30` | Bleed phải STR-01 640–649 | OPEN | `graphics` | ADR-07 | M2 |
| 218 | `WL-31` | Quy tắc tam giác nhãn (đã giải P5) | RESOLVED | `floats` | GR-21 | M6 |
| 219 | `WL-32` | Dựng lại hình vector | OPEN | `icons` | ADR-19 | M6 |
| 220 | `WL-33` | Khoảng công thức (đã giải P6) | RESOLVED | `math` | CMP-28 | M6 |
| 221 | `WL-34` | Ví dụ kết thúc bằng công thức: vị trí ◀ | OPEN | `boxes` | ADR-12 | M5 |
| 222 | `WL-35` | Phông toán thay thế, ε | OPEN | `fonts` | ADR-04 | M1 |
| 223 | `WL-36` | Hộp bên lề xếp chồng | OPEN | `boxes` | ADR-23 | M5 |
| 224 | `WL-37` | Exercise Set sang trang mới? | OPEN | `exercises` | ADR-14 (key exset) | M7 |
| 225 | `WL-38` | Vị trí Answers (đã giải P7); cắt bài giữa cột → WL-46 | RESOLVED | `exercises` | ADR-14 | M7 |
| 226 | `WL-39` | Technology Exercises/Discussion; icon treo | OPEN | `exercises` | ADR-12/ADR-18 | M7 |
| 227 | `WL-40` | Chi tiết hình (đường cong, chấm, mũi tên) | OPEN | `icons` | ADR-19 | M6 |
| 228 | `WL-41` | Khoảng giữa bài khi hình chiếm cột | OPEN | `exercises` | ADR-15 | M7 |
| 229 | `WL-42` | Hộp tiểu sử: neo đáy hay theo dòng chảy | OPEN | `boxes` | ADR-23 | M5 |
| 230 | `WL-43` | Khe 11,5 vs 12,0 | OPEN | `layout` | ADR-09 | M2 |
| 231 | `WL-44` | Hộp nhận xét: điều kiện dùng, ngắt trang | OPEN | `boxes` | ADR-12 | M5 |
| 232 | `WL-45` | Biến thể hộp tiểu sử | OPEN | `boxes` | ADR-12 | M5 |
| 233 | `WL-46` | Cắt bài giữa hai cột | OPEN | `exercises` | ADR-15 | M7 |
| 234 | `WL-47` | Keo dọc Exercise Set→Answers (36,2↔68) | OPEN | `exercises` | ADR-14 | M7 |
| 235 | `WL-48` | Canh bảng bài tập center/right | OPEN | `floats` | ADR-16 | M6 |
| 236 | `WL-49` | Dải Making Connections cao theo nội dung | OPEN | `exercises` | ADR-17 | M7 |
| 237 | `WL-50` | Khoảng giữa bài trong Review | OPEN | `exercises` | ADR-15 | M7 |

## I.2 — Sổ ADR (Architecture Decision Records)

Quy ước: mọi giá trị không `[EXACT]` trong spec đều có ADR; ADR `[AUTO-LOCKED]` = mặc định đã khoá, mã hoá luôn; ADR `[CẦN DUYỆT TRƯỚC KHI CODE]` = chờ bạn chọn ở Phần V (mặc định được ghi rõ). Mỗi quyết định được lưu vào đúng một token trong `calcet-tokens.sty` nên đổi sau này chỉ sửa một chỗ (SSOT).

| STT | ADR | Vấn đề & nguồn | Tác động | Đề xuất mặc định | Trạng thái |
|---|---|---|---|---|---|
| 1 | ADR-01 | Engine: Times/Formata cần OpenType + `unicode-math`, hook `shipout/background`; WL-35 | Toàn bộ M1–M7 | **LuaLaTeX chính, XeLaTeX tương thích** (không dùng `\directlua` trong lớp 0–4; chỉ lớp 5 có nhánh `\ifluatex`). Kernel ≥ 2023-06 (hook `\AddToHook`, `\NewDocumentCommand`) | `[AUTO-LOCKED]` |
| 2 | ADR-02 | Times → **TeX Gyre Termes** (GR-10). TYP-DEFLBL cần small caps **đậm thật** (Times-BoldSC); Termes không có SC thật. TYP-TBL cần RomanSC | CMP-23, CMP-30 | Macro `\calcetscbf{}` / `\calcetsc{}`: chữ HOA cỡ 100 % cho chữ đầu từ, 80 % cho phần còn lại (`\scalebox` + giữ nguyên độ đậm); nếu phông có `+smcp` thì dùng `+smcp` | `[AUTO-LOCKED]` |
| 3 | ADR-03 | **WL-08**: Formata (thương mại) không dùng được; cần phông thay thế có đủ Light/Regular/Medium/Bold/Italic | TYP-OPEN, SEC, CHNUM, TOC*, HEAD, … (≈ 30 TYP) | **Fira Sans** (Light, Regular, Medium, Bold, Italic; có tiếng Việt). Hiệu chỉnh độ rộng bằng hệ số `\calcetformatascale` để khớp 5 mẫu: "CONTENTS" 27 pt = 130,6 bp; "BEFORE CALCULUS" 27 pt = 232,1; "FUNCTIONS" 13,5 pt = 73,5; "DEFINITION OF A FUNCTION" 9,5 pt = 125,3; "APPENDICES" 12 pt = 71,3 (và "TRIGONOMETRY REVIEW" 12 pt = 137,5). Dung sai chấp nhận ±3 % → nếu vượt, dùng `LetterSpace` | `[CẦN DUYỆT TRƯỚC KHI CODE]` |
| 4 | ADR-04 | **WL-35**: MathTime (MTMI/MTSYN/MTEX), MathematicalPi, TechTimesTrig, Symbol, ε = `(cid:4)` | TYP-MATH, ANNOT, EQN; CMP-28 | **TeX Gyre Termes Math** qua `unicode-math` (`\setmathfont`), ε = `\epsilon` (glyph ε), "≠" dùng `\neq`; cỡ sub 6,6 bp, sup/sub-sub 6,0; ± 4,8 giữ ở M6 | `[CẦN DUYỆT TRƯỚC KHI CODE]` |
| 5 | ADR-05 | Phông nhãn hình: TradeGothic 7,5/8, NewCenturySchlbk-Italic (trục "v"), Helvetica-Bold ("C"), ZapfDingbats (✔ 19 pt, ■ 8 pt) | TYP-FIGLBL, QCHEAD, ENDMARK, STR-24 | TradeGothic → phông Formata-thay-thế Medium cỡ 7,5; NCS-Italic → TeX Gyre Schola Italic; Helvetica-Bold → TeX Gyre Heros Bold; ✔ và ■ **vẽ bằng TikZ path** (không phụ thuộc phông Dingbats), kích thước 19 pt / 8 pt | `[AUTO-LOCKED]` |
| 6 | ADR-06 | **WL-13**: đen thân trộn K100 (COL-04) và gray 0 (COL-05) | Mọi chữ | Một mực đen duy nhất COL-04 = CMYK 0/0/0/1; COL-05 là `\colorlet` alias (giữ ID để truy vết) | `[AUTO-LOCKED]` |
| 7 | ADR-07 | **WL-15, WL-30**: STR-01 bleed phải 640–649 (nguyên nhân chưa rõ); STR-05 verso tràn 15,0 | STR-01, STR-05 | Khổ cắt 612×738, nên kẻ vẽ từ **−13 → 649 bp** (STR-01) tuyệt đối theo trang, không phụ thuộc chẵn/lẻ; STR-05 dài cố định **484,2 bp** neo trái = cột chính − 47,8 (tràn thật ở verso, đúng spec) | `[AUTO-LOCKED]` |
| 8 | ADR-08 | **WL-04**: `\textheight` ≈ 639 bp `[ESTIMATED]`; baseline cuối trang đầy 693,8–694,0 | Mọi trang | `\topskip` = 10 bp (dòng đầu 67,0 → đỉnh khối chữ 57,0); `\textheight` = **639 bp** (đáy 696,0 = baseline cuối 694,0 + sâu 2,0). Có hằng hiệu chỉnh `tok/textheight-trim` ±2 bp, chốt sau test T2-GRID | `[AUTO-LOCKED]` |
| 9 | ADR-09 | **WL-43**: khe 11,5 (thân/lề) vs 12,0 (tiểu sử) vs 23,9 (bài tập) | CMP-42, GEO-06/07 | Giữ **3 token riêng** (`gap-margin` 11,5; `gap-bio` 12,0; `gap-exercise` 23,9), không gộp | `[AUTO-LOCKED]` |
| 10 | ADR-10 | GR-09: slug/dấu cắt (STR-04, CMP-01) và MediaBox 720×846 | Print | Trang = khổ cắt 612×738 bp. Tuỳ chọn `trim=crop` chỉ vẽ dấu cắt bằng `crop` khi in; không dựng slug | `[AUTO-LOCKED]` |
| 11 | ADR-11 | **WL-10c**: reset hình/bảng/định nghĩa ở ranh giới | GR-17, GR-23 | Hình/bảng/định nghĩa `c.s.n` reset theo mục; Example `n` và công thức `(n)` reset theo mục (GR-23 xác nhận); chương bắt đầu 0 | `[AUTO-LOCKED]` |
| 12 | ADR-12 | **WL-11, 12, 24, 26, 34, 39, 44, 45**: Theorem/Warning/Note/Proof, dấu hết chứng minh, ◀ khi Example kết bằng công thức, hộp nhận xét/tiểu sử biến thể, ngắt trang giữa hộp | CMP-23, 27, 42, 43 | Ngoài các hộp đã quan sát (Definition, Example, Remark, Biography, Margin note, Technology Mastery), môi trường khác (`theorem`, `warning`, `proof`) **suy ra từ Definition** theo GR-20/GR-11 (nhãn cùng kiểu, viền COL-09, accent theo khối); `breakable` bật; ◀ cuối Example dùng quy tắc "liền sau chữ cuối, 6,0 bp; nếu dòng cuối là display thì đặt ở đoạn văn kế" (CMP-27) | `[CẦN DUYỆT TRƯỚC KHI CODE]` |
| 13 | ADR-13 | **WL-02, 06, 14, 25**: tiêu đề 2 dòng, BoldItalic 12 pt giữa trang, lệch 6 bp dòng đầu sau mở mục, heading tiểu mục giữa trang | CMP-09, 22; GR-15 | Tiêu đề 2 dòng: dòng sau thẳng cột dòng đầu, pitch = cỡ × 1,2; khoảng trên tiểu mục giữa trang 30,0 bp, không kẻ trên (P4); sau heading: 23,9 / 29,9 / 11,9 theo phần tử kế (GR-15); lệch 6 bp bỏ qua | `[AUTO-LOCKED]` |
| 14 | ADR-14 | **WL-16/17/18/37/38/47**: giới hạn dòng TOC, keo dọc TOC (20,6–27,0), buộc APPENDICES sang trang, Exercise Set có bắt trang mới, keo Exercise Set→Answers 36,2 ↔ 68 | TOC, Exercises | TOC: độ rộng dòng tới x₁ khối chữ (565,4 recto / 549,3 verso, GEO-05a); keo chương `23bp plus 4bp minus 2.5bp`; `\needspace{55bp}` trước khối APPENDICES; Exercise Set **không** tự động sang trang mới (khoá `exset=flow` mặc định, `exset=newpage` tuỳ chọn), Answers: keo `36.2bp plus 32bp` | `[AUTO-LOCKED]` |
| 15 | ADR-15 | **WL-41/46/50**: cắt bài giữa 2 cột, khoảng giữa bài khi có hình | CMP-38 | Một bài không bị cắt giữa 2 cột (`\nobreak`), trừ danh sách Quick Check (cắt được, đúng CMP-34); khoảng giữa bài 13,45 (11,45 + 2,0) | `[AUTO-LOCKED]` |
| 16 | ADR-16 | **WL-48**: canh bảng bài tập giữa (P5) vs sát phải (P7) | CMP-29 | Mặc định **giữa** trong Exercise Set, **sát phải** trong Review (khoá `align=`); không caption trong Review | `[AUTO-LOCKED]` |
| 17 | ADR-17 | **WL-49**: dải Making Connections cao theo nội dung | CMP-45, STR-29 | Cao = nội dung + đệm đỉnh 15,0 / đáy 12,2; bleed x −16,6 → 631,4 | `[AUTO-LOCKED]` |
| 18 | ADR-18 | **WL-19b/39**: icon STR-06 (chuột vector, mặt trời mọc raster) và icon Graphing/CAS 8,8×9,0 | CMP-16, 36, 40 | Vẽ lại bằng TikZ gần đúng (chuột = 7 đường cong; mặt trời mọc = nửa đĩa + tia), đúng kích thước 23,9–24,7 bp; ảnh raster **không** nhúng | `[CẦN DUYỆT TRƯỚC KHI CODE]` |
| 19 | ADR-19 | **WL-32/40**: dựng lại từng hình vector của sách | CMP-25/26/41 | Ngoài phạm vi class: class chỉ cung cấp bộ **style TikZ** (STR-12/13/15/18/23) + khung `graphpanel`; hình riêng là nội dung tác giả | `[AUTO-LOCKED]` |
| 20 | ADR-20 | Ảnh chương (192×180 bp) và ảnh bên lề (131,9×109,8) có bản quyền | CMP-17, 33 | Khung giữ chỗ cùng kích thước, `\chapterimage{file}` thay bằng ảnh thật khi có | `[AUTO-LOCKED]` |
| 21 | ADR-21 | **WL-22/23/28/29**: mở chương trên trang chẵn, neo khối đỏ 266,5 = col₀ + 59,8, hộp tóm tắt cao theo nội dung, cột 2 bullet x = 360,4 | CMP-17/19, CMP-07 | Mở chương luôn `openright` (không có verso); neo = `col0 + 59.8bp` (token); hộp tóm tắt cao = nội dung (dòng đầu +18,3, dòng cuối −12,0); cột 2 bullet = col₀ + 153,7 cố định | `[AUTO-LOCKED]` |
| 22 | ADR-22 | Màu print/screen | Toàn bộ | `print`: CMYK nguyên bản, link không tô; `screen`: RGB đã chuyển, link COL-02 | `[AUTO-LOCKED]` |
| 23 | ADR-23 | **WL-27b/36/42**: neo hộp bên lề (CMP-31/32/33) và hộp tiểu sử theo dòng văn, chồng nhiều hộp | CMP-31, 32, 33, 42 | Neo thủ công: `\marginbox[dy=…]` đặt TikZ theo dòng gọi (`remember picture`), chồng nhau → đẩy xuống (`\calcetmarginstack`); tiểu sử theo dòng chảy | `[CẦN DUYỆT TRƯỚC KHI CODE]` |
| 24 | ADR-24 | GEO-05 bị dùng hai nghĩa (P2: độ rộng dòng TOC; P6: hằng treo 11,9) | TOC, hộp | Tách `GEO-05a` (dòng TOC, `[HYPOTHESIS]`) và `GEO-05b` (hang = 11,9 bp, `[EXACT]`) trong token | `[AUTO-LOCKED]` |
| 25 | ADR-25 | Ngôn ngữ nguồn tiếng Anh (GR-01); nội dung sau này có thể tiếng Việt | Phông, toán | `lang=english` mặc định; `lang=vietnamese` qua `babel`/`polyglossia` + test coverage dấu cho Termes/Fira Sans trong mọi milestone | `[AUTO-LOCKED]` |

---

# PHẦN II — KIẾN TRÚC HỆ THỐNG

## II.1 — Cây thư mục (một trách nhiệm / tệp)

| STT | Đường dẫn | Lớp | Trách nhiệm duy nhất |
|---|---|---|---|
| 1 | `calcet.cls` | L0 | Khung lớp: khai báo option, `\LoadClass{book}`, nạp `.sty` theo thứ tự II.2; không chứa giá trị số |
| 2 | `calcet-tokens.sty` | L0 | **SSOT duy nhất**: mọi COL-*, kích thước, độ dày kẻ, khoảng cách, khe, cỡ chữ (l3keys `calcet/tok`) |
| 3 | `calcet-fonts.sty` | L0 | Họ phông (Termes, Formata-thay-thế, Math), vai trò `TYP-*` → `\calcet@typ@<id>` |
| 4 | `calcet-layout.sty` | L1 | `geometry`, lưới dọc, chẵn/lẻ (GEO-01..04), `\calcetcol` (cột chính + vùng trái) |
| 5 | `calcet-pagestyles.sty` | L1 | `fancyhdr`: CMP-02, 03a/03b, 24; folio La Mã/Ả Rập |
| 6 | `calcet-primitives.sty` | L1 | Nền tảng TikZ: overlay tuyệt đối, ô vuông STR-03, tam giác STR-17, kẻ STR-01/05/20, z-layer GR-16 |
| 7 | `calcet-hierarchy.sty` | L2 | `\chapter`, `\section`, `\subsection`, run-in, bullet, GR-14/15 |
| 8 | `calcet-opener.sty` | L2 | CMP-04, CMP-17/18/19, STR-02/10/11 |
| 9 | `calcet-frontmatter.sty` | L2 | CMP-08..11 (reviewer 3 cột, cảm ơn, ISBN) |
| 10 | `calcet-toc.sty` | L2 | `titletoc`: CMP-12..16, STR-05/06, GR-12/13 |
| 11 | `calcet-boxes.sty` | L3 | `tcolorbox` kiểu: định nghĩa, Example, remark, biography, margin/TechMastery |
| 12 | `calcet-counters.sty` | L3 | Bộ đếm GR-17/23/25, định dạng `c.s.n` |
| 13 | `calcet-exercises.sty` | L3 | Quick Check, Exercise Set, Focus, Review, Making Connections |
| 14 | `calcet-math.sty` | L4 | Hiển thị công thức CMP-28, TYP-MATH/EQN/ANNOT, STR-30 |
| 15 | `calcet-floats.sty` | L4 | Hình/bảng (CMP-25/26/29/30/33), caption + tam giác GR-21 |
| 16 | `calcet-graphics.sty` | L4 | Style TikZ đồ thị STR-12/13/15/18/23, `graphpanel` CMP-41 |
| 17 | `calcet-icons.sty` | L4 | STR-06, STR-24/CMP-40 |
| 18 | `calcet-helpers.sty` | L5 | API công khai ngắn, `\blockaccent`, kiểm tra lỗi, hook, chế độ `draft/grid` |
| 19 | `calcet-compat.sty` | L5 | Vá xung đột (hyperref/titlesec/tcolorbox), `\AtBeginDocument` |
| 20 | `tests/t1-*.tex … t7-*.tex`, `tests/t-all.tex` | Test | Test từng milestone + tích hợp |
| 21 | `tests/baseline/*.pdf`, `tests/visual-qa.md` | QA | Ảnh chuẩn trang mẫu, bảng so khớp Phần IV |
| 22 | `docs/frozen-api-Mx.md` | Quản trị | Snapshot giao diện đóng băng (Interface Snapshot) cuối mỗi milestone |

## II.2 — Ma trận thứ tự nạp & chống xung đột

Quy tắc chung: `\PassOptionsToPackage` **trước** `\RequirePackage` đầu tiên; mỗi gói chỉ nạp một lần, và duy nhất trong `calcet.cls` hoặc `.sty` ghi ở cột "nạp tại"; tất cả `.sty` của ta dùng `\RequirePackage` rồi kiểm tra `\@ifpackageloaded` thay vì nạp lại.

| STT | Thứ tự | Gói | Nạp tại | Option truyền trước (`\PassOptionsToPackage`) | Phụ thuộc | Điểm xung đột & cách chặn |
|---|---|---|---|---|---|---|
| 1 | 1 | `expl3`, `xparse` (kernel), `etoolbox` | cls | — | — | — |
| 2 | 2 | `calcet-tokens` (own) | cls | — | 1 | Chỉ tạo token; không nạp gói đồ hoạ |
| 3 | 3 | `geometry` | `calcet-layout` | `paper size=612bp×738bp, twoside` | 2 | `geometry` ghi đè `\oddsidemargin`; đặt trước `fancyhdr`; **không** để class `book` đặt lề lần nữa |
| 4 | 4 | `xcolor` | `calcet-tokens` | `cmyk,table` (print) / `rgb,table` (screen) | 2 | Phải trước `tikz`, `tcolorbox`, `hyperref`, `colortbl`; truyền option để tránh "Option clash for xcolor" |
| 5 | 5 | `amsmath`, `mathtools` | `calcet-math` | — | — | Phải trước `unicode-math`; `amsmath` `\tag` dùng cho số `(n)` |
| 6 | 6 | `fontspec` | `calcet-fonts` | `no-math` không cần với LuaLaTeX; `quiet` | 5 | `fontspec` trước `unicode-math` |
| 7 | 7 | `unicode-math` | `calcet-fonts` | `math-style=TeX` | 5, 6 | Sau `amsmath`; `\setmathfont` **trước** `\begin{document}` |
| 8 | 8 | `microtype` | `calcet-fonts` | `babel` tắt; `protrusion=true, expansion=false` | 6 | Sau fontspec; tắt expansion để giữ độ rộng so khớp |
| 9 | 9 | `babel` / `polyglossia` | `calcet-fonts` | `english` (hoặc `vietnamese`) | 6 | `polyglossia` + `babel` không cùng nạp (chọn một theo engine) |
| 10 | 10 | `tikz` (+ libraries calc, positioning, shapes.geometric, arrows.meta, decorations.pathreplacing, backgrounds, fit) | `calcet-primitives` | — | 4 | **không** dùng `tikzexternal`; overlay bằng `remember picture, overlay` |
| 11 | 11 | `tcolorbox` | `calcet-boxes` | `most` (hoặc `skins,breakable,xparse`) | 4, 10 | Sau `xcolor`+`tikz`; `breakable` + `multicol` cần `\tcbuselibrary{skins,breakable}` |
| 12 | 12 | `fancyhdr` | `calcet-pagestyles` | — | 3 | Sau `geometry`; đặt `\setlength{\headheight}` theo token |
| 13 | 13 | `titlesec` | `calcet-hierarchy` | `explicit` | 3 | Không cùng lúc với `tocloft`/`sectsty`; dùng `titletoc` đi kèm |
| 14 | 14 | `titletoc` | `calcet-toc` | — | 13 | Dùng `\titlecontents`, không `tocloft` |
| 15 | 15 | `enumitem`, `multicol`, `array`, `booktabs`, `colortbl`, `graphicx`, `changepage`, `needspace`, `afterpage`, `etoolbox` | các `.sty` tương ứng | `table` (đã qua xcolor) | 4 | `colortbl` chỉ nạp qua `xcolor[table]` để tránh clash |
| 16 | 16 | `hyperref` | `calcet-compat` | `hidelinks` (print) / `colorlinks,linkcolor=calcet-blue` (screen), `pdfusetitle` | tất cả | **Nạp gần cuối**; sau `titlesec`, `tcolorbox`, `amsmath`; trước `cleveref` |
| 17 | 17 | `bookmark` | `calcet-compat` | — | 16 | Sau hyperref |
| 18 | 18 | `cleveref` | `calcet-compat` | `capitalise,noabbrev` | 16 | Sau hyperref và `amsmath` |
| 19 | 19 | Các `.sty` của ta (L1→L5) | cls | — | theo cột "Lớp" ở II.1 | DAG một chiều: lớp thấp không `\RequirePackage` lớp cao |

**Neo hook (một nơi cho mỗi hành vi):**
- `\AtEndPreamble`: kiểm tra phông hiệu chỉnh (T1-FONT-CAL), khoá `\setmathfont`.
- `\AtBeginDocument`: cấu hình `hyperref`, kích hoạt `\blockaccent` mặc định, bật `grid` debug nếu có option.
- `\AddToHook{shipout/background}`: vẽ lớp nền (thanh đỏ mép phải STR-10, hộp vàng STR-11, dải STR-29) **theo thứ tự GR-16**.
- `\AddToHook{cmd/chapter/before}`, `\AddToHook{cmd/section/after}`: reset bộ đếm, `\@afterindentfalse` (CMP-06).
- Xử lý clash option: `\DeclareOption*` chuyển option lạ cho `book`; `print`/`screen` loại trừ nhau (`\@ifpackagewith`); `oneside` ép mọi trang = recto (không dịch 16,1).

## II.3 — Namespace, hợp đồng token, API công khai, option

**Namespace:** tiền tố `calcet`. Token riêng tư: `\g__calcet_<nhóm>_<tên>_<kiểu>` (expl3); nội bộ lớp: `\calcet@…`; công khai: `\calcet<Tên>` hoặc môi trường không tiền tố `definition`, `example`… (đặt trong `calcet-helpers` với `\providecommand` để tránh đè). Màu: `calcet-red` = COL-01, `calcet-blue` = COL-02, `calcet-teal` = COL-03, `calcet-black` = COL-04…

**Hợp đồng token:** mọi giá trị số chỉ xuất hiện trong `calcet-tokens.sty` dưới dạng `\calcetset{ID/tên=giá trị}`. Mỗi token mang nhãn trạng thái (`exact` | `estimated` | `hypothesis`) in ra trong chế độ `draft`. Module khác chỉ đọc bằng `\calcettok{ID/tên}`; cấm số cứng ngoài tệp token (kiểm bằng script `grep` trong T7).

**API công khai:**
`\calcetsetup{key=val}`; `\blockaccent{red|blue|teal|orange}` (GR-20); `\chapterimage[credit]{file}`, `\chapternote{}` (CMP-18), `\begin{chaptersummary}` (CMP-19), `\sectionintro{}` (CMP-21), `\term{}` (TYP-BI); môi trường `definition`, `example`+`\solution`, `remark`, `biography`, `techmastery`, `marginbox`; `\marginfigure`, `\widefigure`, `\calcetfigcap{dir}{id}{text}`; `quickcheck`, `quickcheckanswers`, `exerciseset`, `focusonconcepts`, `chapterreview`, `makingconnections`, `\exgroup{range}{text}`, `\exercise`, `\exparts`, `\techicon{graph|cas}`.

**Option lớp:** `print|screen` (mặc định print), `draft|final`, `oneside|twoside` (mặc định twoside), `solutions=on|off` (Answers), `fonts=libre|licensed` (Formata thay thế hay thật), `math=termes|stix`, `lang=english|vietnamese`, `grid=on|off` (lưới gỡ lỗi), `trim=none|crop`, `exset=flow|newpage`.

---

# PHẦN III — KẾ HOẠCH THI CÔNG (7 MILESTONE)

Ghi chú lệch so với gợi ý: có **7 milestone** (không phải 6), vì lớp Bài tập (CMP-34..45, 12 thành phần) đủ lớn để tách riêng; tiện ích/hook/xử lý lỗi **không** gom ở cuối mà dựng dần (`calcet-helpers.sty` có khung từ M1) và nghiệm thu tích hợp ở M7. Mỗi milestone chỉ đụng các tệp liệt kê ở mục 1.

## M1 — Khung lớp, option, token, phông

**1. Deliverables.** `calcet.cls`, `calcet-tokens.sty`, `calcet-fonts.sty`, `calcet-helpers.sty` (khung), `calcet-compat.sty` (khung), `tests/t1-tokens.tex`, `tests/t1-fonts.tex`, `docs/frozen-api-M1.md`.
IDs hoàn tất: COL-01..23; toàn bộ TYP-* (định nghĩa họ phông + cỡ + màu; chưa dùng); GR-01, 02, 03, 05, 08, 09, 10, 11, 20, 22, 24; ADR-01..06, 22, 25; WL-08, 13, 35 (theo mặc định đã duyệt).

**2. Prerequisites.** Phần V đã trả lời (ADR-03, ADR-04). Có TeX Live ≥ 2023, LuaLaTeX, font Termes, Termes Math, Fira Sans.

**3. Checklist.**
- `\LoadClass[10pt,twoside,openright]{book}`; `\DeclareOption*` chuyển lạ cho `book`; option ở II.3.
- Token: màu CMYK COL-01 0/.9/.9/.3, COL-02 1/.4/0/0, COL-03 1/0/.3/0, COL-04 0/0/0/1 (COL-05 alias), COL-06 gray 1, COL-07 .7/0/.3/0, COL-08 0/.02/.15/0, COL-09 0/0/0/.3, COL-10 .7/.2/0/0, COL-11 .3/.7/0/0, COL-12 0/.8/.6/0, COL-13 .1/0/0/.1, COL-14 .2/.08/0/0, COL-15 0/0/.2/0, COL-16 .1/0/.1/0, COL-17 K40, COL-18 K50, COL-19 .5/0/.15/0, COL-20 0/.1/.3/0, COL-21 .2/0/.1/0, COL-22 .1/.5/1/0, COL-23 0/.45/.45/.15; bản RGB cho `screen` từ cột HEX trong spec.
- Quy ước đơn vị: mọi token đo bằng `bp` (1 bp = 1,00375 pt); cỡ chữ ghi cả `pt` gốc.
- Thang cỡ chữ GR-22: thân 10/12 (TYP-BODY), bài tập 9,5/11,5 (pitch thực 11,45 — token riêng `exbody-pitch`), tiểu sử 9/10,95, nhận xét 8/10, Technology Mastery 7/10, hộp lề 7/10.
- Phông: Termes (TYP-BODY, IT, BF, BI, INTRO, MNOTE 9/12, CAPT 6, SOL 11 BoldItalic, TBL 9/8, MCAPT 8, FIGCAP Bold 8, EXBODY 9,5/11,45, EXNUM Bold 9,5, ANS 9,5, BIO 9/10,95, BIOCRED 6); Formata-thay-thế: OPEN 27 Regular, SEC 13,5 Medium HOA, SUBSEC 9,5 Medium HOA, SECNUM 11 Medium, CHNUM 60 Light, RUNIN 11 Medium, EXLBL 10 Medium, TMHEAD 7,5 Bold, SUMM 8/12 Regular, TOC* (CH 12 Medium, SEC 10, APP 12, LT 12 Light, BLK 12, DESC 10/12), FOLIO 9 Bold/Medium, RUNHEAD 9, SIDEBAR 8/10, QCHEAD 10 Medium, EXSETHEAD 10, EXRANGE 9, WRITING 9, FOCUSLBL 7,5 Bold, MBOX 7/10.
- `\calcetscbf`/`\calcetsc` (ADR-02); `Ligatures=TeX`; `\nonfrenchspacing` (GR-08); `\epsilon` OK.
- Công thức hiệu chỉnh: macro `\calcetmeasure{font}{text}` in rộng bp vào `.log` để so với 5 mẫu của ADR-03.

**4. Pitfalls & phòng thủ.** (a) Overfull `hbox`: `\emergencystretch=3em`, `\tolerance=2000`, nhưng **không** đổi trong tokens. (b) Trang chẵn/lẻ: chưa có, M1 chỉ test token. (c) Dấu tiếng Việt: Fira Sans/Termes phải có `ệ ữ ợ`; test in 20 chữ khó, không có "tofu" (`Missing character` = 0). (d) Ghi đè kiểu: mọi `\renewcommand` của lớp đặt trong `\AtEndPreamble` đúng một lần; cấm `\let` trực tiếp vào lệnh gói. (e) Clash `fontspec` vs `unicode-math` (nạp sai thứ tự → "math alphabet" lỗi): theo II.2 mục 5–7. (f) `xcolor` option clash: truyền trước.

**5. Acceptance & Stress-Test Suite.**
- `tests/t1-tokens.tex`: in bảng 23 mẫu màu + giá trị CMYK từ `\calcettok`; kết quả: 23 ô, màu khớp spec (đo bằng `pdfimages`/`mutool` RGB sai số ≤ 3 %).
- `tests/t1-fonts.tex`: in 6 mẫu độ rộng ADR-03; chênh ≤ 3 %; in từng `TYP-*` một dòng.
- Hard cases: (1) option ngược nhau `print,screen` → lỗi báo rõ (đúng 1 error có chủ đích, trong file riêng `t1-neg.tex`); (2) `lang=vietnamese` + 20 chữ có dấu chồng; (3) `fonts=licensed` thiếu Formata → rơi về thay thế kèm 1 warning kiểm soát.
- Log kỳ vọng: **0 error**, warning chỉ cho phép: `Font shape ... undefined` = 0; "calcet: fallback fonts=libre" = tối đa 1.

**6. Interface Snapshot Handoff (đóng băng).** Tên token `COL-xx`/`TYP-xx` (dạng `\calcettok{COL-01}`), màu `calcet-red|blue|teal|black|white|…`, `\calcetset`, `\calcettok`, `\calcetsetup`, option lớp, `\calcetscbf`, `\calcetsc`, `\calcetmeasure`, `\blockaccent` (khai báo, logic ở M2), danh sách file ở II.1. Mọi `\g__calcet_*` là private.

**7. Activation prompt.**
```
Bạn là Senior LaTeX class engineer. Đầu vào: (1) master_spec_scl_tong_hop.md, (2) Master Implementation Blueprint (Phần I–V, đã duyệt), (3) lựa chọn ở Phần V: <điền>. Nhiệm vụ: hoàn tất Milestone M1 — chỉ tạo/sửa: calcet.cls, calcet-tokens.sty, calcet-fonts.sty, calcet-helpers.sty (khung), calcet-compat.sty (khung), tests/t1-tokens.tex, tests/t1-fonts.tex, tests/t1-neg.tex, docs/frozen-api-M1.md. Cấm sửa/tạo tệp khác. Dùng LuaLaTeX; thứ tự nạp theo II.2. Mọi số liệu phải lấy từ ID trong spec (COL-01..23, TYP-*, GR-22) và nằm CHỈ trong calcet-tokens.sty. Xuất đầy đủ mã nguồn từng tệp (không rút gọn), kèm lệnh biên dịch và log mong đợi: 0 error, warning theo mục 5 Blueprint. Nếu thiếu dữ liệu, ghi "ADR cần bổ sung", không tự đoán.
```

---

## M2 — Hình học, lưới, header/footer, nguyên liệu vẽ

**1. Deliverables.** `calcet-layout.sty`, `calcet-pagestyles.sty`, `calcet-primitives.sty`, cập nhật `calcet-tokens.sty` (chỉ thêm nhóm hình học), `tests/t2-grid.tex`, `tests/t2-pagestyles.tex`, `docs/frozen-api-M2.md`.
IDs: GEO-01..04 (GEO-05b, 06, 07 chỉ là token), STR-01..05, STR-17, CMP-01 (bỏ qua), CMP-02, 03, 03a, 03b, 24, GR-04, 06, 07, 18; WL-01, 04, 21, 30, 43; ADR-07..10, 24.

**2. Prerequisites.** M1 đóng băng; ADR-07, 08, 09, 10 `[AUTO-LOCKED]`.

**3. Checklist.**
- Khổ 612×738 bp; `twoside, openright` (GR-03); không MediaBox 720×846.
- Khối chữ rộng 502,2 bp; recto x 63,3 → 565,4; verso x 47,1 → 549,3 (dịch 16,1); `\oddsidemargin`/`\evensidemargin` tính từ token, không hard-code.
- Cột chính 358,7 bp, x₀ = 206,7 (recto) / 190,6 (verso); vùng trái 143,5 bp (không mirror) với phần tử lề rộng 131,9 + khe 11,5.
- `\topskip` 10 bp; dòng thân đầu trang tiếp ở baseline 67,0; `\textheight` 639 bp; baseline cuối 694,0 (ADR-08).
- Header baseline 42,9 (CMP-24): verso `folio · "Chapter n  Tên"` canh trái; recto `"n.m  Tên"` + `folio` canh phải tại x₁ = 565,4; Formata-Medium 9 (tên) + Bold 9 (folio), khe 10,0 (CMP-02); recto tiền phần: tên mục rồi folio; chẵn không footer; trang mở chương không header.
- Folio chân: CMP-03a (tiền phần, Medium 9, baseline 719,0, canh phải); CMP-03b (mở chương, Bold 9, baseline 709,8).
- STR-01 1,0 bp K100 từ −13 → 649 bp; STR-05 1,0 bp dài 484,2 neo col₀ − 47,8; STR-03 ô vuông 23,9×23,9 COL-01; STR-17 tam giác 5,8×5,8 (▲▶◀).
- GR-07: `\parskip` 0; run-in 12 pt trước; `\topsep` 12 pt, `\itemsep` 3 pt (khai báo token, dùng ở M3).
- Z-layer `\calcetlayer{n}` (GR-16): nền → kẻ → khối → ... theo bảng B.4 Phần 3.

**4. Pitfalls.** (a) Even/odd: kiểm bằng `\checkoddpage` (`changepage`) trong lúc xuất, không `\ifodd\c@page` lúc `\markboth`; (b) Overfull: header dài (3 chữ số verso x = 72,6) → `\hbox to\textwidth` + `\hss`; (c) `fancyhdr` + `geometry`: `\headheight`/`\headsep` tính từ baseline 42,9 – 67,0; (d) overlay TikZ phải dùng toạ độ `current page` (không phụ thuộc lề chẵn/lẻ); (e) Style override: `\pagestyle` do cls gọi một lần, người dùng đổi qua `\calcetpagestyle`.

**5. Acceptance & Stress-Test.**
- `t2-grid.tex`: 6 trang (recto, verso, 3 trang đầy, 1 trang trống do openright). Kết quả: đo `pdftotext -bbox` — recto x₀ = 206,7 ± 0,3; verso 190,6 ± 0,3; baseline đầu 67,0 ± 0,3; baseline cuối trang đầy 694,0 ± 0,5.
- `t2-pagestyles.tex`: tiền phần (La Mã), mở chương, trang tiếp chẵn/lẻ.
- Hard cases: (1) chương 123 (3 chữ số, header verso) không overfull; (2) trang mở chương đứng ở trang lẻ ngay sau trang chẵn trống (openright) — không header/footer lạ; (3) chế độ `oneside` — không dịch 16,1, không lỗi; (4) lưới `grid=on` in ruler bp, kiểm bằng mắt.
- Log: 0 error; warning cho phép ≤ 2 (Overfull tuyên bố trong test).

**6. Interface Snapshot.** Tên token hình học `GEO-01..07`, `\calcetcol` (x₀ cột), `\calcetleftzone`, `\calcetoverlay{…}`, `\calcetsquare`, `\calcettri`, `\calcetrule[full|toc]`, `\calcetlayer`, page style `calcet-front`, `calcet-open-front`, `calcet-open-chapter`, `calcet-main`, `\calcetpagestyle`, `\blockaccent` (logic đã thực thi).

**7. Activation prompt.**
```
Vai: Senior LaTeX engineer. Đầu vào: master_spec_scl_tong_hop.md; Blueprint (Phần I–V); docs/frozen-api-M1.md; calcet.cls, calcet-tokens.sty, calcet-fonts.sty, calcet-helpers.sty, calcet-compat.sty (M1, ĐÃ ĐÓNG BĂNG, không sửa ngoài thêm token hình học). Nhiệm vụ M2: tạo calcet-layout.sty, calcet-pagestyles.sty, calcet-primitives.sty, tests/t2-grid.tex, tests/t2-pagestyles.tex, docs/frozen-api-M2.md; được thêm nhóm token GEO-/STR- vào calcet-tokens.sty và nạp 3 .sty mới vào calcet.cls đúng thứ tự II.2. Cấm sửa các tệp khác. Số liệu: GEO-01..04, STR-01..05, STR-17, CMP-02/03a/03b/24 theo spec (x₀ 206,7/190,6; header baseline 42,9; folio 719,0/709,8; textheight 639 bp ADR-08). Xuất đầy đủ mã + lệnh biên dịch + log mong đợi (0 error). Không được hard-code số ngoài token.
```

---

## M3 — Hệ phân cấp, mở chương, tiền phần

**1. Deliverables.** `calcet-hierarchy.sty`, `calcet-opener.sty`, `calcet-frontmatter.sty`, `tests/t3-opener.tex`, `tests/t3-hierarchy.tex`, `tests/t3-frontmatter.tex`, `docs/frozen-api-M3.md`.
IDs: CMP-04..11, 17, 18, 19, 21, 22; STR-02, 07, 09, 10, 11; GR-14, 15, 16; WL-02, 03, 06, 14, 20, 22, 23, 25, 28, 29; ADR-13, 20, 21.

**2. Prerequisites.** M1, M2 đóng băng.

**3. Checklist.**
- Chương đánh số từ 0 (`\setcounter{chapter}{-1}` khởi đầu), mục `c.s`, mục con `c.s.n`, không hiện chữ "Chapter" (GR-14).
- CMP-17: thanh đỏ STR-10 rộng 47,82 (x 600,4 → 648,2; y −18,6 → 755,4); kẻ y = 83,7 K100; khối đỏ STR-02 71,7×107,6 tại x = 266,5 (= col₀ + 59,8) y −11,7 → 95,9; số chương Formata-Light 60 pt trắng baseline 78,0 canh giữa; tên chương Formata-Regular 27 pt COL-02 baseline 126,9 x = 265,0; ảnh 192×180 bp tại x = 63,3, y 50,0 → 230,0 (khung giữ chỗ); credit Times 6 pt baseline 238,1; hộp vàng STR-11 COL-08 x 206,7 → 649,1, y 251,3 → 353,3; kẻ mục y = 442,0; baseline tên mục 436,5; ô vuông số mục STR-03 tại x = 63,2 (y 422,5 → 446,4); Z-order theo GR-16.
- CMP-18: Times-Italic 9/12 (pitch 11,95), rộng 131,9 (63,3 → 195,2), baseline đầu 270,0. CMP-19: Formata-Regular 8/12 (pitch 11,95), đệm trái 12,0, dòng đầu cách đỉnh 18,3, dòng cuối cách đáy 12,0.
- CMP-04 (tiền phần): khối đỏ x₀ 206,7, tiêu đề 27 pt baseline 128,8, mép trên −10,7.
- CMP-05: ô vuông STR-03 + kẻ STR-01 (kẻ cách đỉnh ô 19,5; cách đáy 4,4); baseline kẻ = baseline + 5,5; khoảng sau heading: 29,9 (trước bullet/run-in), 23,9 (trước đoạn dẫn).
- CMP-21: Times-Italic 10/12 canh đều + kẻ STR-07 1,0 COL-01 dài 358,7 cách baseline dòng cuối 8,5.
- CMP-22: STR-09 ô 7,0×7,0 COL-07 tại x = 194,8 (hang 11,9; đáy = baseline) + TYP-SUBSEC; baseline heading cách kẻ đỏ 24,4; thân ngay sau +11,9; tiểu mục giữa trang cách trên 30,0 (P4).
- CMP-06: không thụt sau heading/display/hộp/ví dụ; thụt từ đoạn 2.
- CMP-07: bullet 12 pt, `\itemsep` 3 pt, `\topsep` 12 pt; hai cột: x = 206,7 và 360,4 (cách 153,7); chữ x = 219,9 / 373,5.
- CMP-08..11 (tiền phần): 3 cột reviewer, đoạn cảm ơn không thụt, ISBN ngắt tay.

**4. Pitfalls.** (a) `titlesec` + `explicit` + overlay: vẽ trong `\titleformat` bằng `\tikz[remember picture,overlay]` hai lượt biên dịch → bắt buộc `latexmk` + test `.aux` ổn định; (b) hộp vàng và thanh đỏ tràn mép: dùng `shipout/background`, **không** đặt trong luồng chữ; (c) chương 0 và đánh số `0.1.1`: kiểm `hyperref` anchor không trùng (`\theHchapter`); (d) tiêu đề 2 dòng ở heading mục: ô vuông chỉ canh theo dòng đầu; (e) trang mở chương rơi vào trang chẵn: openright đảm bảo; (f) hộp tóm tắt dài hơn 7 dòng: không tràn xuống heading mục (tính chiều cao rồi đẩy kẻ y = 442,0 theo `max`).

**5. Acceptance & Stress-Test.**
- `t3-opener.tex`: chương 0 mẫu; so khớp từng toạ độ ở mục 3 (sai số ≤ 0,5 bp), ảnh/hộp vàng/thanh đỏ z-order đúng.
- Hard cases: (1) tên chương dài 2 dòng ("Limits and Continuity"/ rất dài) – khối đỏ giữ nguyên, tên xuống dòng không đè ảnh; (2) hộp tóm tắt 3 dòng và 10 dòng; (3) chương số 10, 123 (khối đỏ 2–3 chữ số: giữ canh giữa); (4) mục mở ngay trên trang 1 trang liền sau mở chương và mục có tiêu đề 2 dòng; (5) heading tiểu mục ở dòng cuối trang (phải `\needspace`).
- Log: 0 error; warning: "Rerun to get cross-references" chỉ ở lượt 1.

**6. Interface Snapshot.** `\chapter`, `\chapterimage`, `\chapternote`, `chaptersummary`, `\sectionintro`, `\subsection`, `\runin`, `\frontmattertitle`, token `GEO-04` dọc, counters `chapter`/`section`/`subsection`, anchors `calcet.chapter.<n>`.

**7. Activation prompt.**
```
Vai: Senior LaTeX engineer. Đầu vào: spec; Blueprint; docs/frozen-api-M1.md & M2.md; toàn bộ tệp M1–M2 (ĐÃ ĐÓNG BĂNG, chỉ được thêm token nhóm CMP-04..22/STR-07..11 vào calcet-tokens.sty). Nhiệm vụ M3: tạo calcet-hierarchy.sty, calcet-opener.sty, calcet-frontmatter.sty, tests/t3-*.tex (3 tệp), docs/frozen-api-M3.md. Cấm động vào TOC, hộp, bài tập, toán. Dùng ID CMP-04..11, 17, 18, 19, 21, 22; STR-02/07/09/10/11; GR-14/15/16 với số đo cho ở Blueprint M3 mục 3. Xuất đầy đủ mã (không rút gọn), lệnh `latexmk -lualatex`, log mong đợi 0 error, tuân z-order GR-16.
```

---

## M4 — Mục lục (TOC) và biểu tượng STR-06

**1. Deliverables.** `calcet-toc.sty`, `calcet-icons.sty` (phần STR-06), `tests/t4-toc.tex`, `docs/frozen-api-M4.md`.
IDs: CMP-12..16; STR-05, STR-06; TYP-TOC*; GR-12, 13; GEO-05a; WL-15..19b; ADR-14, 18, 24.

**2. Prerequisites.** M1–M3 đóng băng; ADR-18 đã chọn.

**3. Checklist.**
- CMP-12: kẻ STR-05 tại y = R; ô STR-03 từ R − 2,4 đến R + 21,5; số chương Formata-Medium 14 trắng canh giữa ô (tâm ≈ 182,8 recto); tiêu đề Formata-Medium 12 HOA COL-02 tại col₀, baseline = R + 14,9; ô → chữ 12,0; 2 dòng pitch 14,0.
- CMP-13: số mục Medium 10 COL-01 + 7,7 bp + tiêu đề Regular 10 K100 + 7,0 bp + số trang Medium 9; không leader; pitch 13,95; dòng 2 pitch 11,9–12,0 thụt tại x tiêu đề.
- CMP-14: chữ cái Medium 12 COL-01 tại x = 206,7, tiêu đề HOA tại x = 224,7, pitch 20,9–21,0; số trang "A1".
- CMP-15: Formata-Light 12 HOA COL-01; cách mục D 30,9; pitch 20,9.
- CMP-16: kẻ STR-05 + icon STR-06 (23,9–24,7 bp) + tiêu đề đen baseline kẻ + 14,9; mô tả 10/12 pitch 12,0, "Available for download at …" rộng quá lề 18,5 bp được phép.
- Chương chia trang giữa các mục (GR-12): không lặp hàng chương, không "continued".
- Keo giữa chương `23bp plus 4bp minus 2.5bp` (GR-13); `\needspace` trước khối phụ lục; dòng đầu trang tiếp baseline 67,0, kẻ đầu 62,7, ô trên cùng y 60,3; trang mở mục: kẻ đầu y = 227,5.
- Dòng TOC rộng tới x₁ khối chữ (GEO-05a: 565,4 / 549,3); hanging theo tiêu đề.

**4. Pitfalls.** (a) `titletoc` không có `\titlecontents*` cho số trang ngay sau chữ (không leader) → dùng `\titlecontents{…}[…]{…}{…}{…}{\hspace{7bp}\thecontentspage}`; (b) số trang lẫn hyperref link: bọc `\hyperlink`; (c) Vietnamese diacritics trong mục: kiểm; (d) `\tableofcontents` hai lượt; (e) kẻ STR-05 verso tràn 15,0 (ADR-07) – không cắt; (f) tiêu đề "L'Hôpital's" nháy cong, "Stokes’".

**5. Acceptance & Stress-Test.**
- `t4-toc.tex`: dữ liệu mô phỏng 16 chương (0–15) + A–D + Answers/Index + web A–L; xuất 5 trang (xiii–xvii).
- Hard cases: (1) mục 9.10 và 10.1 tiêu đề dài → ngắt đúng tại vị trí thụt; (2) chương 7 chia trang (7.1–7.6 / 7.7–7.8) – không lặp; (3) APPENDICES gần cuối trang → sang trang mới; (4) mục số "9.10" thanh khoảng 233,9; (5) trang xvi kết ở chương 15.
- Log: 0 error; Overfull chỉ ở dòng URL web (đã khai báo).

**6. Interface Snapshot.** `\tableofcontents`, `\calcettocweb{}`, `\calcettocappendix`, `\calcettocitem`, tên `\l@chapter`…, style `calcet-toc`, `\calcetiicon{mouse|sunrise}`.

**7. Activation prompt.**
```
Vai: Senior LaTeX engineer. Đầu vào: spec (Phần 2: CMP-12..16, STR-05/06, TYP-TOC*, GR-12/13, GEO-05a); Blueprint; frozen-api M1–M3; toàn bộ tệp M1–M3 (ĐÓNG BĂNG). Nhiệm vụ M4: tạo calcet-toc.sty, calcet-icons.sty (chỉ STR-06), tests/t4-toc.tex, docs/frozen-api-M4.md. Dùng titletoc, không tocloft. Số đo theo Blueprint M4 mục 3. Cấm sửa tệp khác. Xuất đầy đủ mã + dữ liệu mô phỏng 16 chương + log kỳ vọng 0 error.
```

---

## M5 — Hộp, ví dụ, bộ đếm, hộp bên lề

**1. Deliverables.** `calcet-boxes.sty`, `calcet-counters.sty`, `tests/t5-boxes.tex`, `tests/t5-counters.tex`, `docs/frozen-api-M5.md`.
IDs: CMP-23, 27, 31, 32, 42, 43; STR-08, 16, 19, 26, 27, 28; GR-17, 23; TYP-DEFLBL, EXLBL, SOL, MBOX, TMHEAD, SIDEBAR, BIO, BIOCRED; WL-10c, 11, 12, 24, 26, 27b, 34, 36, 42, 44, 45; ADR-11, 12, 23.

**2. Prerequisites.** M1–M4 đóng băng; ADR-12, 23 đã duyệt.

**3. Checklist.**
- CMP-23: viền STR-08 1,0 bp COL-09, góc vuông, không nền; số `c.s.n` Times-Bold 10 COL-02 tại đệm trái 7,0; nhãn Times-BoldSC 10 COL-02 (ADR-02), khe 10,0 / 10,0; baseline đầu cách đỉnh 13,2, baseline cuối cách đáy 8,4; khoảng trước 12,6, sau 30,0; hộp cao 33,6 cho 2 dòng; dòng sau x = 213,7 (không treo).
- CMP-27: kẻ STR-19 0,5 COL-01 dài bằng "Example n", = baseline − 12,2 (P6); ▶ 5,8 COL-01 + "Example n" Formata-Medium 10 (khe 5,6) + đề bài (khe 10,0); "Solution." Times-BoldItalic 11 COL-01, cách đề bài 12 pt; ◀ 5,8 COL-01 liền sau chữ cuối **6,0 bp**; không khung.
- CMP-31: rộng 131,5 (x 63,3 → 194,8 recto / 47,1 → 178,7 verso); nền COL-16; thanh STR-16 1,99 COL-02 cách đỉnh 2,0–2,1; chữ Formata 7/10; đệm trái 5,9; baseline đầu cách đỉnh 11,5; cuối cách đáy 6,5 (cao = 10 × (dòng − 1) + 18).
- CMP-32: như CMP-31, nền COL-15, tiêu đề "TECHNOLOGY MASTERY" Formata-Bold 7,5 HOA COL-02 baseline cách thanh 5,5.
- CMP-42: nền STR-28 COL-08 rộng 502,2 × cao 188,4; ảnh chân dung 48,0×60,3 khung STR-27 1,0 COL-22 treo 11,9, đỉnh = đỉnh hộp + 9,9; 2 cột 239,1 khe 12,0 đệm 6,0; chữ bao quanh ảnh (6 dòng thụt 35,9); đáy 693,8 (GEO-07).
- CMP-43: thanh STR-26 1,99 COL-02, tâm x = cột − 7,0; Formata 8/10 trọn cột chính; khoảng sau 22,7.
- Bộ đếm (ADR-11): `definition`, `figure`, `table` = `\thesection.\arabic`; `example`, `equation` reset theo section; `\counterwithin`; ví dụ Example 8 @1.1 → Example 1 @1.4.

**4. Pitfalls.** (a) Hộp ngắt trang: `breakable` + `\tcbset{before upper…}` bảo đảm viền chỉ đóng ở trang cuối; (b) `tcolorbox` + `multicol` + `float`: không dùng float trong hộp; (c) `\hangindent` ◀ cuối: dùng `\unskip\nobreak\hspace{6bp}` cho chữ cuối, nếu dòng cuối là display thì đặt ◀ ở đoạn kế (ADR-12); (d) margin box xếp chồng (ADR-23): chiều cao tích luỹ, không vượt đáy 694,0; (e) tiếng Việt nằm trong small caps (không `\scshape` thật) → ADR-02 xử lý bằng tách ký tự; (f) kiểu hộp bị `hyperref` che link: không.

**5. Acceptance & Stress-Test.**
- `t5-boxes.tex`: 1 trang chứa mọi hộp; so khớp số đo mục 3 ≤ 0,5 bp.
- Hard cases: (1) Definition 1 dòng, 2 dòng, 8 dòng, và **ngắt qua trang**; (2) Example kết bằng công thức hiển thị (◀ ở đoạn kế); (3) 3 margin box liên tiếp cạnh nhau (stack không trùng); (4) Biography đáy trang sát 693,8; (5) mục tiêu `\label` trong hộp.
- `t5-counters.tex`: Example 8 @1.1 → Example 1 @1.4; chương 0 → 1 (số mục `0.1.1`).
- Log: 0 error; warning ≤ 1 ("Float too large" không cho phép).

**6. Interface Snapshot.** Môi trường `definition`, `example`/`\solution`, `remark`, `biography`, `techmastery`, `marginbox`; khoá `accent=`, `title=`; counter `defn`, `example`, `equation`; `\term`.

**7. Activation prompt.**
```
Vai: Senior LaTeX engineer. Đầu vào: spec (CMP-23, 27, 31, 32, 42, 43; STR-08/16/19/26/27/28; GR-17/23); Blueprint M5 (đã duyệt ADR-12 và ADR-23 theo Phần V); frozen-api M1–M4; tệp M1–M4 (ĐÓNG BĂNG). Nhiệm vụ M5: tạo calcet-boxes.sty, calcet-counters.sty, tests/t5-boxes.tex, tests/t5-counters.tex, docs/frozen-api-M5.md. Cấm sửa tệp khác (chỉ thêm token nhóm hộp vào calcet-tokens.sty). Dùng tcolorbox (skins, breakable). Xuất đầy đủ mã + test 5 hard case + log kỳ vọng 0 error.
```

---

## M6 — Bảng, hình, đồ họa, toán hiển thị

**1. Deliverables.** `calcet-math.sty`, `calcet-floats.sty`, `calcet-graphics.sty`, `calcet-icons.sty` (mở rộng STR-24), `tests/t6-math.tex`, `tests/t6-floats.tex`, `tests/t6-graphics.tex`, `docs/frozen-api-M6.md`.
IDs: CMP-25, 26, 28, 29, 30, 33, 41; STR-12..15, 18, 23, 24, 30; GR-21; TYP-MATH, EQN, ANNOT, FIGCAP, FIGLBL, TBLCAP, TBL, MCAPT; WL-07, 31, 32, 33, 40, 48; ADR-16, 19.

**2. Prerequisites.** M1–M5 đóng băng.

**3. Checklist.**
- CMP-28: căn giữa cột chính; số `(n)` canh phải x₁ (565,4 / 549,3), cùng baseline trục công thức; khoảng trên 8,0 (sau dòng ngắn) / 26,0 (sau dòng dài hoặc công thức cao); dưới 21,0–24,0; theo bảng P6: 19,3 / 19,4 / 7,0–7,4 / 17,9 / 19,7 (hiệu chỉnh `\abovedisplayskip`, `\abovedisplayshortskip`, … bằng test); đoạn sau không thụt.
- STR-30 thanh phân số 0,43 bp. TYP-MATH: sub 6,6 / ± 4,8 / ε = `\epsilon`; TYP-ANNOT: underbrace MTMI 7, +15,2 / +17,9.
- CMP-29: lưới 0,5 COL-02; ô COL-14; cao 34,3–34,4 (2×17,2); chữ 9 (hoặc 8); caption TYP-TBLCAP Times-Bold 9 canh giữa cách bảng 6,5; bảng Review cột đầu 26,8.
- CMP-30: booktabs 0,5 COL-02; hàng 12,0; "⋮" pitch 6,0.
- CMP-25: hình bên lề ≤ 131,9, ▲ COL-03 dưới, số hiệu Times-Bold 8, tam giác → chữ 1,7. CMP-26: hình rộng, (a)(b) Times 9, nhãn TradeGothic-thay 7,5/8. CMP-33: khung 131,9×109,8; credit +8,1; chú thích +11, pitch 9,5.
- STR-12 trục 0,5 K100; STR-13 đường cong 1,12 COL-10; STR-15 gióng đứt 0,6 COL-12; STR-18 0,75 COL-09; STR-23 lưới 0,5 bước 6,78/14,84 COL-17/18, nền COL-16; STR-24 icon 8,8×9,0 viền 0,5.
- Tam giác GR-21: ▲ chỉ lên hình, ◀▶ theo hướng caption.

**4. Pitfalls.** (a) Float bị tách hình/caption: dùng `[H]`-like `\calcetfig` (non-float) với `\needspace`; (b) Overfull trong bảng rộng 500 bp: `\tabcolsep` từ token; (c) `unicode-math` ε/`\varepsilon` sai: gán rõ ràng; (d) dấu tiếng Việt trong math: dùng `\text{}` (Termes); (e) tikz `remember picture` trong float: tắt khi `draft`; (f) `amsmath` `\tag` + `hyperref`: `\label` sau `\tag`.

**5. Acceptance & Stress-Test.**
- `t6-math.tex`: 6 công thức (ngắn sau dòng ngắn, phân số cao, nhiều dòng với annotation, số 3 chữ số, trong hộp Definition, trong remark 8,5).
- `t6-floats.tex`: bảng 1.1.1, 1.1.3, 1.1.8 (rộng toàn khối), Table Ex-11, hình bên lề, hình rộng.
- `t6-graphics.tex`: 3 `graphpanel`: lưới, đường cong + chấm, gióng đứt.
- Hard cases: (1) công thức dài vượt cột chính phải tách `split`; (2) hình bên lề kề hộp margin (ADR-23); (3) bảng toàn khối ở trang chẵn (x = 48,7 → 548,9); (4) caption dài 3 dòng.
- Log: 0 error; Overfull ≤ 0.

**6. Interface Snapshot.** `\calcetfig`, `\marginfigure`, `\widefigure`, `\calcetfigcap`, môi trường `graphpanel`, style TikZ `calcet axis`, `calcet curve`, `calcet guide`, `calcet grid`, `\techicon`, lệnh math `\calcetann`.

**7. Activation prompt.**
```
Vai: Senior LaTeX engineer. Đầu vào: spec (CMP-25, 26, 28, 29, 30, 33, 41; STR-12..15, 18, 23, 24, 30; TYP-MATH, EQN, ANNOT, FIGCAP, FIGLBL, TBLCAP, TBL; GR-21); Blueprint M6; frozen-api M1–M5; tệp M1–M5 (ĐÓNG BĂNG). Nhiệm vụ M6: tạo calcet-math.sty, calcet-floats.sty, calcet-graphics.sty, mở rộng calcet-icons.sty (chỉ STR-24/CMP-40), tests/t6-*.tex (3 tệp), docs/frozen-api-M6.md. Cấm sửa tệp khác. Không dựng từng hình sách; chỉ style + khung. Xuất đầy đủ mã + test 4 hard case + log 0 error.
```

---

## M7 — Bài tập, ôn tập, tích hợp toàn lớp

**1. Deliverables.** `calcet-exercises.sty`, cập nhật `calcet-helpers.sty` (API kiểm tra, `solutions`), `calcet-compat.sty` (vá cuối), `tests/t7-exercises.tex`, `tests/t-all.tex`, `tests/baseline/*.pdf`, `tests/visual-qa.md`, `docs/frozen-api-M7.md`.
IDs: CMP-34..40, 44, 45; STR-20, 21, 22, 25, 29; GEO-06; GR-19, 25; TYP-QCHEAD, EXSETHEAD, EXRANGE, EXBODY, EXNUM, EXPART, WRITING, FOCUSLBL, ANS, ENDMARK; WL-05, 10b, 37, 38, 39, 41, 46, 47, 49, 50; ADR-14..17.

**2. Prerequisites.** M1–M6 đóng băng.

**3. Checklist.**
- GEO-06: hai cột 239,1–239,4, khe 23,9, cột 2 tại +263,0; `multicols`, không cân (`\raggedcolumns`).
- CMP-34: ✔ 19 pt + Formata-Medium 10 HOA COL-02 + thanh STR-20 1,99 bp tại baseline + 7,0; khoảng trên 26,0; số bài Times-Bold 9,5, canh phải tại +11,8, chữ tại +16,7; blank STR-25 35,9 bp 0,5 bp; cắt bài giữa 2 cột được.
- CMP-36: tiêu đề đầu trang (baseline 69,0), thanh STR-20 COL-03, legend 2 icon; CMP-37 nhãn dải Formata-Medium 9 + ■ (gap 5,0) COL-19; CMP-38 thân Times 9,5/11,45, giữa bài +2,0 (13,45), lưới phần con (a)(b) +16,7, cột 2 +129,7, pitch 15,0, (i) +21,7.
- CMP-39: viền STR-21 0,5 COL-03 hở chỗ ngắt, thanh nhãn STR-22 12,95 (x 63,3 → 162,9) trắng Formata-Bold 7,5, đệm trái 7,0.
- CMP-35: Answers theo dòng chảy sau Exercise Set; số COL-02 Bold; gap 11,8–12,0; canh trái; keo 36,2 plus 32 (ADR-14).
- CMP-44: tiêu đề "CHAPTER n REVIEW EXERCISES" COL-01, ■ COL-23, bài từ 1; CMP-45: trang riêng, tiêu đề COL-22, thanh y = 76,0, dải STR-29 COL-08 x −16,6 → 631,4 bắt đầu 3,9 dưới tâm thanh, chữ đầu b = đỉnh dải + 15,0, chữ cuối b = đáy dải − 12,2; hai cột 47,1 → 286,2 và 310,2 → 549,3.
- `\blockaccent`: Example COL-01; Quick Check/Answers COL-02; Exercise Set/Focus COL-03; Review COL-01; Making Connections COL-22 (GR-20/25).
- Tích hợp: reset `exnum` mỗi khối (GR-25); `solutions=off` bỏ Answers; script `check-hardcode.sh` (không còn số cứng ngoài tokens).

**4. Pitfalls.** (a) `multicols` + `tcolorbox breakable` → box ngắt cột phải dùng `top hidden/bottom hidden` theo vị trí; (b) hình trong bài (Figure Ex-n) chiếm cả cột: `\needspace`, `\vfil`; (c) overfull bài tập có ma trận: `\raggedright`; (d) header recto đổi nhãn khối (`\markright`); (e) bài có công thức tách dòng (mục (i)(ii) tại +21,7); (f) `hyperref` trong Answers.

**5. Acceptance & Stress-Test.**
- `t7-exercises.tex`: 1 Quick Check (6 bài, cắt giữa cột), 1 Exercise Set (3 trang, Focus on Concepts ngắt cột/trang), 1 Review, 1 Making Connections.
- `t-all.tex`: chương 0 đầy đủ (mở chương → 0.1 → Definition → Example → hình → bảng → Quick Check → Exercise Set → Answers → Review → Making Connections), gồm trang chẵn, trang lẻ; `latexmk -lualatex` hai lượt.
- Hard cases: (1) Focus ngắt qua trang sang hai cột; (2) Answers khi Exercise Set kết thúc sát đáy (keo co giãn); (3) bài có hình chiếm cột; (4) Making Connections dày (392,6 bp); (5) `solutions=off`; (6) `oneside`.
- Log: 0 error; warning ≤ 3 có kiểm soát (danh sách ghi trong `visual-qa.md`).

**6. Interface Snapshot.** Môi trường `quickcheck`, `quickcheckanswers`, `exerciseset`, `focusonconcepts`, `chapterreview`, `makingconnections`, `\exgroup`, `\exercise`, `\exparts`, `\techicon`, khoá `solutions`, `accent`.

**7. Activation prompt.**
```
Vai: Senior LaTeX engineer + QA. Đầu vào: spec (CMP-34..40, 44, 45; STR-20, 21, 22, 25, 29; GEO-06; GR-19, 20, 25); Blueprint M7 & Phần IV; frozen-api M1–M6; toàn bộ tệp M1–M6 (ĐÓNG BĂNG). Nhiệm vụ M7: tạo calcet-exercises.sty, tests/t7-exercises.tex, tests/t-all.tex, tests/visual-qa.md, docs/frozen-api-M7.md; chỉ được vá calcet-helpers.sty/calcet-compat.sty đúng phần được liệt kê. Cấm sửa tệp khác. Xuất đầy đủ mã + test + kết quả đối chiếu Phần IV (bảng đạt/không đạt) + log 0 error.
```

---

# PHẦN IV — QA THỊ GIÁC 1-1 & DEFINITION OF DONE

## IV.1 — Checklist đối chiếu với PDF mẫu

| STT | Hạng mục | Cách đo | Chuẩn (ID, số) | Đạt/Không |
|---|---|---|---|---|
| 1 | Khổ trang & lề | `pdfinfo`, `pdftotext -bbox` | 612×738 bp; recto x 63,3 → 565,4; verso 47,1 → 549,3 (GEO-01/02) | ☐ |
| 2 | Cột chính / vùng trái | bbox | x₀ 206,7/190,6; rộng 358,7; vùng trái 143,5 (GEO-03) | ☐ |
| 3 | Nhịp baseline | bbox dòng | pitch 12 (thân); 11,45 (bài tập); 10,95 (tiểu sử); 10 (remark); đầu trang 67,0; cuối 694,0 (GEO-04, ADR-08) | ☐ |
| 4 | Màu | lấy mẫu pixel | COL-01..23 sai số ≤ 3 % (đo CMYK nếu có) | ☐ |
| 5 | Header/footer | bbox | baseline 42,9; folio 719,0 / 709,8; chẵn không footer; mở chương không header (CMP-02/03/24) | ☐ |
| 6 | Phân cấp tiêu đề | bbox + ảnh chồng | 27 pt / 13,5 / 9,5; ô vuông 23,9; STR-09 7,0; kẻ 1,0 (CMP-05/17/22) | ☐ |
| 7 | Bộ đếm | duyệt tay | `0.1`, `0.1.1`, Example reset theo mục, công thức `(n)`, Figure Ex-n (GR-14/17/23/25) | ☐ |
| 8 | Hộp, kẻ, góc | ảnh chồng 600 dpi | viền 1,0 COL-09 góc vuông; thanh 1,99; ◀ 6,0 (CMP-23/27/31/32/42/43) | ☐ |
| 9 | Bảng, hình, toán | bbox + ảnh | khoảng công thức 8/26/21–24; lưới 0,5; hàng 12,0 (CMP-28/29/30) | ☐ |
| 10 | Bài tập & Review | ảnh chồng | cột 239,1–239,4, khe 23,9; số +11,8; accent theo khối (CMP-34..45, GR-20) | ☐ |
| 11 | TOC | ảnh chồng | pitch 13,95; kẻ 484,2; ô −2,4/+21,5 (CMP-12..16) | ☐ |
| 12 | Print vs screen | mở 2 PDF | print = CMYK, link không màu; screen = RGB, link COL-02 (ADR-22) | ☐ |
| 13 | Phông | `pdffonts` | mọi phông nhúng; không `Type 3`; ✔/■ vẽ TikZ | ☐ |
| 14 | Z-order mở chương | ảnh chồng | thanh đỏ → kẻ → khối đỏ → hộp vàng → kẻ mục/ô → ảnh (GR-16) | ☐ |

## IV.2 — Definition of Done (toàn dự án)

1. Mọi dòng ma trận I.1 có trạng thái `done` (chạy được test của milestone tương ứng) hoặc `n/a` có lý do.
2. Mọi ADR `[CẦN DUYỆT]` đã ghi quyết định; ADR `[AUTO-LOCKED]` không còn mâu thuẫn.
3. `latexmk -lualatex tests/t-all.tex` và `-xelatex`: 0 error, 0 Overfull ngoài danh sách khai báo.
4. Hậu kiểm bảng IV.1: ≥ 95 % hạng mục đạt, 0 hạng mục lệch > 1 bp ở lưới (GEO), > 3 % ở màu.
5. Script `check-hardcode.sh`: 0 số cứng ngoài `calcet-tokens.sty`.
6. Có `docs/frozen-api-M1..M7.md`; thay đổi giao diện sau đóng băng cần ADR mới.
7. Không phụ thuộc phông thương mại (Formata, MathTime) khi `fonts=libre`.

---

# PHẦN V — XÁC NHẬN NHANH TRƯỚC KHI CODE (30 giây)

Trả lời dạng `1A 2A 3A 4A 5A`; trả lời "OK" = chấp nhận tất cả mặc định (A).

| STT | Câu hỏi | Lựa chọn (mặc định đầu tiên) |
|---|---|---|
| 1 | **ADR-03** Phông thay Formata | **A. Fira Sans** · B. Source Sans 3 · C. Lato · D. Tôi có Formata thật (`fonts=licensed`) |
| 2 | **ADR-04** Phông toán thay MathTime | **A. TeX Gyre Termes Math** · B. STIX Two Math · C. Tôi có MathTime thật |
| 3 | **ADR-12** Hộp không có trong mẫu (Theorem, Warning, Proof…) | **A. Suy ra từ Definition (nhãn cùng kiểu, accent theo khối)** · B. Chỉ dựng hộp đã quan sát, còn lại báo lỗi rõ ràng |
| 4 | **ADR-18** Icon STR-06 / Graphing / CAS | **A. Vẽ lại bằng TikZ gần đúng** · B. Khung giữ chỗ trống đúng kích thước · C. Tôi cung cấp ảnh/vector |
| 5 | **ADR-23** Neo hộp bên lề (Margin note, Technology Mastery, ảnh) | **A. Neo thủ công `\marginbox[dy=]`, tự đẩy xuống khi chồng** · B. Tự động theo dòng gọi (có thể lệch so với sách) |

---

## Tự kiểm (Self-audit)

| STT | Mục kiểm | Kết quả |
|---|---|---|
| 1 | Mọi ID trong spec có mặt ở ma trận I.1 | Đạt: 237/237 (COL 23, TYP 52, STR 30, GEO 7, CMP 46, GR 25, WL 54), script đối chiếu không thiếu/không thừa |
| 2 | Thứ tự nạp II.2 xử lý `hyperref`, `xcolor`, `fontspec`, `titlesec`, `tcolorbox` | Đạt: mục 4 (xcolor), 6–7 (fontspec/unicode-math), 11 (tcolorbox), 13 (titlesec), 16 (hyperref) |
| 3 | Mỗi milestone đủ 7 mục, có stress-test và activation prompt | Đạt: M1–M7 |
| 4 | Phần V đủ gọn cho một tin nhắn | Đạt: 5 câu |
| 5 | Không có từ mơ hồ ("theo mẫu", "tuỳ chỉnh hợp lý") | Đạt: các mục dẫn ID + số; chỗ nào chưa có số thì ghi `ESTIMATED`/ADR |
