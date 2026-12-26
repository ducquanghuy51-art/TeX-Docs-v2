# Duong co so bien dich vnsolmanual

- Ngay chay: 2026-11-12 15:08
- Phien ban TeX: pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025)
- Tep: vnsolmanual.sty, demo_vnsolmanual.tex (2 luot moi cau hinh)
- Dinh nghia canh bao: dong log bat dau bang LaTeX/Package/Class [Font ]Warning: (khong tinh dong nap goi infwarerr)

| Cau hinh | Engine | Trang | Giay | Loi | Canh bao | Font undefined | Overfull | Underfull | Font VNR |
|---|---|---|---|---|---|---|---|---|---|
| pdf_aops_full | pdflatex | 23 | 10 | 0 | 4 | 3 | 0 | 1 | 4 |
| pdf_aops_compact | pdflatex | 18 | 9 | 0 | 5 | 3 | 0 | 1 | 6 |
| pdf_zkai_rubriconly | pdflatex | 20 | 9 | 0 | 4 | 3 | 0 | 0 | 4 |
| pdf_mono_full | pdflatex | 23 | 10 | 0 | 4 | 3 | 0 | 1 | 4 |
| pdf_cambridge_full | pdflatex | 23 | 10 | 0 | 4 | 3 | 0 | 1 | 4 |
| lua_cambridge_full | lualatex | 24 | 15 | 0 | 10 | 0 | 0 | 1 | - |
| xe_aops_full | xelatex | 24 | 13 | 0 | 10 | 0 | 0 | 1 | - |

## Ghi chu

- Cac con so canh bao trong review 01 (5/5/4/4/10/10) dem long hon (tinh ca dong nap goi infwarerr
  va dong tong ket "Some font shapes"). Duong co so chinh thuc la bang tren; so trang khop review (23/18/20/23/24/24).
- Cau hinh `pdf_cambridge_full` them moi (pdflatex), review chi do cambridge tren lualatex.
- `Font undefined` = 3 va `Font VNR` > 0 la dau hieu loi phong T5 (review 3.1). Giai doan 1 (T1.1) phai dua `Font undefined` ve 0.
- PDF chuan: tests/baseline-pdf/ (aops full, monochrome full) dung de so sanh hinh anh sau moi giai doan.
