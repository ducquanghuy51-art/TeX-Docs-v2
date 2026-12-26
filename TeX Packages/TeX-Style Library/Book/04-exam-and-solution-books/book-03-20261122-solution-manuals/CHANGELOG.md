## v1.3 - Dien mao moi (look=modern) — tag v1.3

Phat hanh gom P0-P6 cua ke hoach 02. **`look=classic` giu dung v1.2** (kiem tra tung diem anh); `look=modern` la mac dinh.

### Tinh nang chinh
- Mau chu dat WCAG (4.5:1), vai tro mau (`smRole*`, ten cu la bi danh), he token thiet ke (`\smsettoken`), thang chu (caption 8, label 9, CAU 13, banner 20).
- Thanh phan thiet ke lai: meo nhanh, bay, buoc giai, ghi chu, `\smimmini[small|medium|wide]`, phim Casio.
- Dieu huong: bookmark PDF, `\smtableofexams`, header breadcrumb, goi y "bam vao o".
- Style TikZ cho hinh (`sm axis`, `sm curve`, `sm point`); `measure=narrow`; `bookmarks=false`.

### Chinh o buoc phat hanh (P7)
- Trang banner demo tran sang trang 2 (21 -> 24 trang) do chu lon hon: `F@h1` 24 -> 20, khoang cach `S@2` 6 -> 5.5pt; demo tro lai 21 trang.
- Anh truoc/sau: `tests/ui-baseline/v1.2_p*.png` (truoc) va `tests/ui-after/v1.3_p*.png` (sau), cung trang 1, 2, 5, 7, 13.
- Hieu nang: 2.1-2.3 giay/de (v1.2: 2.2-3.4), khong cham hon.
- Danh gia lai: `reviews/03_2026-11-16_*`.
## v1.3-dev - P6 cua ke hoach 02 (vai tro mau, style hinh) — tag v1.3-rc2

### Them
- Mau theo vai tro (D6): `smRolePrimary`, `smRoleSuccess`, `smRoleDanger`, `smRoleAccent`, `smRoleInfo` (moi) la ten goc; `smPrimary`, `smAnswer`, `smScore`, `smHack` la bi danh. `\smsetcolor` ghi de duoc ca hai loai ten (ten vai tro cap nhat luon bi danh).
- Style TikZ: `sm axis`, `sm label`, `sm curve` (+ `inc`/`dec`), `sm point`; `\smaxes`, `\smplot`, `\smhl` viet lai tren cac style nay; tuy bien bang `\tikzset{sm curve/.append style=...}`.
- `\smimmini[small|medium|wide]` = 0.40 / 0.46 / 0.58 (so cu van dung).

### Thay doi hinh anh (look=modern; classic khong doi)
- Theme `zkai`: `smRoleSuccess` la xanh luc toi (24,110,72) thay vang gold (tra lai nghia "xanh = dung").
- Truc 0,75pt, duong cong 1,25pt (classic 0,7 / 1,5pt).

### Kiem thu
- 36 test (them `pos_roles`); `contrast.py` doc ten vai tro va bi danh.
## v1.3-dev - P5 cua ke hoach 02 (typography) — tag v1.3-rc1

### Them
- `measure=narrow` (cot 15,2 cm, le 2,9 cm) cho dong <= 85 ky tu; `measure=wide` = mac dinh; gia tri khac -> `[MEASURE]`. Compact van dung le rieng.
- Token chu: `F@h2` (huy hieu CAU, 13pt), `F@h1` (ten de tren banner, 24pt); `\smsettoken` nhan them hai ten nay.

### Thay doi hinh anh (look=modern; `look=classic` khong doi, giong het v1.2)
- Thang chu: `F@caption` 8pt, `F@label` 9pt (nhan chip, `BUOC n`, phan, muc do, dang); `minfontsize` mac dinh 8 (D2; classic 7.5; dat tay thi ton trong).
- `CAU nn` 13pt (tu 11pt), ten de tren banner 24pt (tu 19pt).
- Trang demo `aops_full` 21 -> 24 trang (chu lon hon va nhan chip cao hon; doi `\smsettoken{F@h2}{12}` neu can gon hon).
- Chua lam: T5.3 (gian chu nhan hoa; da nang nhan len 9pt), T5.4 (doi cap phong sans; chua do x-height).

### Kiem thu
- 35 test am/duong (them `pos_measure`, `neg_measure`).
## v1.3-dev - P4 cua ke hoach 02 (dieu huong) — tag v1.3-beta2

### Them
- `bookmarks` (mac dinh `true`): PDF co muc luc ben (outline) — ma de la muc cap 0, tung cau la cap 1 (`CAU nn (PHAN x)`); `bookmarks=false` tat.
- `\smtableofexams[tieu de]`: muc luc cac de co lien ket (can 2 luot bien dich); nhan `\smtxt@toc`, `\smtxt@tocempty`.
- Chuoi moi cho `\smsettext`: `toc`, `tocempty`, `clickhint`.

### Thay doi hinh anh (look=modern; `look=classic` khong doi)
- Dau trang dang breadcrumb: `MA DE 101 · PHAN II · CAU 07` (theo trang, dung marks); thuong hieu chuyen xuong footer-trai.
- Thanh tieu de `smquickkey` co goi y "Bam vao o de xem loi giai" khi lien ket bat.
- `thumbinset` mac dinh 0.25cm (classic van 0cm).

### Kiem thu
- 33 test am/duong (them `pos_toc`, `pos_bookmarks_off`); classic giong het v1.2; token, tuong phan, l3build dat.
# Changelog

## v1.3-dev - P3 cua ke hoach 02 (thanh phan) — tag v1.3-beta1

Chi doi o `look=modern`; `look=classic` van giong het tung diem anh v1.2 (da kiem tra).

- **smfasttip**: bo thanh tieu de nau dac (the "khoi gach nau"). Nen `smTipBg`, tieu de chu `smHackText`, chip vien `smHackText`
  nen trang; vien trai 6pt `smHack` giu nguyen.
- **smtrap**: mot lop thay vi ba. Bo vien net dut va hai goc vat; vien dac `smScore!55` 1pt, bo goc 6pt; hai dong con
  `SAI` / `CHUAN` khong con nen rieng (cung nen hop). Giu icon, nhan mau, huy hieu diem tru.
- **smstep**: nen `smStepBg` (= `smPrimary!6`, chenh 10-14/255 so voi trang; `smBg` cu chi 3-7), khoang cach `S@2` (6pt) giua cac buoc;
  hop chot dap an cach buoc cuoi `S@4` (12pt).
- **smnote**: nen trang mo 92% (khong con nen kem), `inner sep` = `S@1`; **smimmini** cot hinh mac dinh 0.40 -> 0.46.
- **Phim Casio**: phim phang (khong gradient), thap hon (`inner ysep` 1pt); `SHIFT`/`ALPHA` la phim vien mau + chu mau thay cho nut dac.
- Mau moi: `smStepBg`, `smTrapRowW/R`, `smKeyShiftBg`, `smKeyAlphaBg`; style `sm tip title`, `sm tip chip`, `sm trap look`, `sm note look`, `sm key fill`.
- Ghi chu `% kieu container: ...` o 16 thanh phan (flat / outlined / headerbar) de lam tai lieu song cho P5.

So trang demo: pdflatex giu nguyen (21/16/18/21/21), lualatex va xelatex 22 -> 23 (khoang cach buoc giai).
`tests/tokens.ps1 -Check` van dat (0 literal ngoai le).
## v1.3-dev - P2 cua ke hoach 02 (he token) — tag v1.3-alpha2

### He token thiet ke (vnsolmanual.sty muc 0e)
- Moi gia tri hinh hoc di qua `\smtk{<token>}{<gia tri cu>}` (307 vi tri thay boi `tests/tokenize.py` theo `tests/token_map.json`):
  `look=modern` dung token, `look=classic` giu gia tri cu (**van giong het tung diem anh v1.2**, da kiem tra).
  | Token | Gia tri (modern) | Thay cho |
  |---|---|---|
  | `R@s`, `R@m` | 3pt, 6pt | 11 ban kinh bo goc + 3 `arc` |
  | `B@hair`, `B@base`, `B@strong` | 0.5, 1, 1.5pt | 9 do day vien (tru 0 va 2.6pt cua LCD) |
  | `S@1..S@4` | 3, 6, 9, 12pt | dem trai/phai, dem tren/duoi, before/after skip, `\vspace/\vskip` |
  | `T@1..T@3` | 6, 12, 20 (%) | 10 muc tint nen |
  | `F@caption`, `F@label` | 7.5, 8.5pt | co chu nho `\sm@fs` (bi kep boi `minfontsize`) |
- **Luoi khoang cach 3pt thay vi 4pt** (khac ke hoach): thu 4/8/12pt lam demo dai them 3 trang (21 -> 24), 3/6/9/12pt giu 21 trang.
- `\smsettoken{<token>}{<gia tri>}` doi token (chi voi `look=modern`); sai ten -> `[TOKEN-KEY]`.
- `tests/tokens.ps1 -Check`: chi con **0 literal ngoai le** (dich da dat); bao cao `tests/tokens-after-p2.md`.

### Thay doi hinh anh (look=modern)
- Ban kinh bo goc, do day vien, khoang cach, tint duoc lam tron ve token (<= 2pt moi vi tri); so trang demo khong doi
  (21/16/18/21/21/22/22), rubriconly 17 -> 18.

### Kiem thu
- `tests/tokenize.py`, `tests/token_map.json`; test `pos_token`, `neg_token_key` (31 test dat).
## v1.3-dev - P1 cua ke hoach 02 (mau va ngu nghia) — tag v1.3-alpha1

### Doi dien mao (mac dinh `look=modern`; `look=classic` giu dung v1.2, da kiem tra giong het tung diem anh)
- **Chu van ban dat WCAG 4.5:1** tren ca 4 theme (script `tests/contrast.py`, 43 cap, tat ca dat). Them mau vai tro
  cho CHU: `smAnswerText`, `smInkMuted`, `smHackLabel`, `smOnDarkAccent`, `smKeyShift`, `smKeyAlpha`, `smPhCText`.
  Truoc do v1.2 truot 10 cap o aops va 30 cap tren 4 theme (xem `tests/contrast-baseline.md`). `smHackText` dam them 6%.
  Chinh theo theme de chu trang tren nen dat nguong: `zkai` `smAnswer` dam 15%, `monochrome` `smPhC` xam 0.44.
- **Diem cong khong con do**: huy hieu `+0.25 d` dung navy (`smPlusText/Line/Bg`); chi diem tru va `TRU` giu crimson (D8).
- **Bo trung lap TONG DIEM**: `\smtotalscore` dat ngay sau `smrubric` co cung gia tri khong in lai pill
  (thanh tieu de barem da co `TONG DIEM TOI DA`).
- **Bo den thuan** trong bang bien thien: `smInk` = `smPrimary!92!black`.
- **Chan trang**: bo `MA DE nnn` o chan trai (da co o tab le va banner).

### Them
- Tuy chon goi `look=modern|classic`.
- `tests/contrast.py --look classic|modern`; `tests/run.ps1` them `pdf_aops_classic`, `pdf_mono_classic`
  (phai giong het anh v1.2); 2 test `pos_look_classic`, `pos_look_modern` (29 test).
- `tests/gallery.ps1 -Approve "ly do"` luu anh gallery moi sau khi duyet.

### Duyet
- Anh chuan 7 cau hinh demo va 8 cau hinh gallery da duyet; ly do ghi o `tests/ui-approvals.md`.
## v1.2 (2026-11-12) - Giai doan 5 cua ke hoach 01 (dong goi va kiem chung)

### Them
- `README.md`, `LICENSE` (LPPL 1.3c, tu TeX Live), tieu de giay phep trong `vnsolmanual.sty`.
- `vnsolmanual-doc.tex`: tai lieu day du (cai dat, vi du toi thieu, cach go URL cho QR, tac dong toan cuc
  khi nap goi, bang thong bao [MA], FAQ, hieu nang, bang tra cuu cu phap day du gom cac lenh tu v1.2).
  Bang tra cuu duoc chuyen tu demo sang day; demo chi con vi du de thi + mot trang `\smnoheader`.
- `build.lua` + `testfiles/*.lvt`: hoi quy `l3build check` (pdftex) cho chuan hoa Dung/Sai, tra loi ngan,
  `\smsettext`, `\sm@isint`.
- `tests/qr_test.py`: giai ma QR bang OpenCV voi 9 kieu URL (& _ ~ \% \# dau gach, URL dai): tat ca dung.
- `tests/perf.py` + `tests/perf.md`: do hieu nang 10/50/100 de (xem ben duoi).
- `tests/run.ps1` them cau hinh `doc_pdflatex` (bien dich tai lieu).

### Do duoc
- QR: `%` phai go `\%`, `#` phai go `\#` (go tho se loi); `& _ ~ ? =` go tho duoc.
- Hieu nang (pdflatex, 2 luot, ~4 trang/de): 10 de 24 s, 50 de 110 s (2.2 s/de), 100 de 343 s (3.4 s/de).
  Tang nhinh len sau 50 de; khuyen nghi tach tep `\include` moi 30 den 50 de.
- Chi kiem tra tren TeX Live 2025 (khong co ban cu hon de thu).

### Chua lam / ghi chu
- Chua tach `.cls` + `.sty` (quyet dinh D5 dang de ngo); tac dong toan cuc da ghi trong tai lieu muc 2.
- `\include` / `\includeonly` voi lien ket va doi chieu dap an chua duoc kiem tra.
## v1.2-dev - Giai doan 4 cua ke hoach 01 (API va tinh nang)

### API cong khai moi
- Tuy chon goi / `\smsetup`: `geometry={...}`, `hyperref={...}`, `pdftitle={...}`, `resetpage=true`,
  `thumbinset=<dai>`, `minfontsize=<pt>` (ben canh theme, style, strict, checkmissing). Tuy chon duoc xu
  ly SOM nen geometry/hyperref nhan duoc. Neu nguoi dung da nap geometry/hyperref truoc thi goi khong nap
  lai (het option clash) ma dung `\geometry` / `\hypersetup`.
- `\smsettext{<khoa>}{<chu>}` doi nhan co dinh `\smtxt@<khoa>` khong can `\makeatletter` (khoa sai -> [TEXT-KEY]).
- `\smsetcolor{<ten>}{<mo hinh>}{<gia tri>}`: dat mau SAU theme (truoc day theme zkai/cambridge/monochrome
  ghi de moi `\definecolor` cua nguoi dung).
- `\smresetpage` va `resetpage=true`: dat lai so trang o moi `\smheader` (kem pageanchor=false de
  hyperref khong bao dich `page.1` trung).
- `\smexplainwide{bieu thuc nhieu dong}{giai thich}` va `\smconc{a)}{Đ}{ly do}` (ket luan tung y Dung/Sai).
- `\smbbt` nhan them khoa trong tuy chon: `asym={i,...}` (tiem can dung: vach doi, hai gia tri y moi
  moc, moi nhanh chuan hoa rieng) va `zero={i,...}` (y'=0 khong doi dau). Cu phap cu khong doi.

### Hien thi / tiep can
- Nhan nho khong con duoi 7.5pt (truoc day 6.5 den 7pt); chinh bang `minfontsize`.
- Them mau `smHackText` (cam dam, ~5:1) cho chu trang tren nen cam va chu mau cam tren nen trang
  (smHack chi ~3.1:1): huy hieu MA DE, tieu de MEO GIAI NHANH, vong chu A-D, nhan muc do.
- `thumbinset` day chu tab le vao trong khi in may van phong.
- `style=compact`: thang co chu giu thu tu tiny < scriptsize < footnotesize < small < normalsize
  (truoc day footnotesize 9pt > small 8.5pt).

### Khac
- `\smimmini` cao hon mot trang: canh bao [IMMINI-TALL] va xep tiep thay vi mat noi dung.
- tcolorbox chi nap thu vien `skins,breakable` (truoc la `most`).
- Demo: them bang bien thien tiem can o cau 6b; chinh bang tra cuu (cot rong hon, tabcolsep 4pt).
- 8 test moi (tests/run-neg.ps1 ho tro them %LOG, %PAGES, %TITLE): 27 test, deu dat.

### Luu y
- Demo: lualatex/xelatex nay ra 24 trang (pdflatex 23) vi cau 6b dai them; chi la dan trang.
## v1.1-dev - Giai doan 3 cua ke hoach 01 (hop nhat ma)

### Sua loi
- `style=compact`: hop `smtwoways` bi de noi dung len thanh tieu de "Cach 1/Cach 2" (do `top=1.1cm` bi
  nhan doi cung moi khoang cach khac). Nay `top` cua smtwoways khong nhan he so.

### Thay doi hanh vi nho
- `style=compact` chi thu gon khoang cach cua cac hop do GOI tao ra (qua `\sm@sp`). Truoc day cach cu
  ghi de phim `top/bottom/before skip/after skip` cua tcolorbox TOAN CUC nen cung thu gon ca hop
  tcolorbox cua nguoi dung (vi du khung gioi thieu o trang tra cuu cua demo: trang 16 va 17 doi nhe).

### Cau truc ma (khong doi dau ra o style full)
- Xoa ~270 dong ma chet / trung (2438 -> 2174 dong): `smsolution` con 1 dinh nghia (+ ban `flat` cho
  compact), `smquickkey`, `\smtfsummary`, `\sm@refresh`, `\smscore`, `\smtotalscore` moi cai 1 dinh nghia.
- Bo cac vong "boc roi ghi de": `\smheader`, `\smkeymcq/tf/saq` (phan ve nay la `\sm@key*draw`), `\smtfitem`,
  `\smbbt` (phan ve la `\sm@bbtdraw`).
- Bo phu thuoc noi bo: `\csname\string\smsolution\endcsname`, `\csname\string\smbbt\endcsname`,
  `\kvtcb@*`, `\iftcb@minipage`, `\tcb@parfillskip@check`, kieu `breakable@false`. Thay bang
  `\sm@sp{<do dai>}` (he so `\sm@spn/\sm@spd`, compact dat 1/2) va `\tcbset{breakable/.style={}}`.
- Dong tieu de cau hoi dung chung `\sm@solbadges`; phan chung cua smsolution la `\sm@solprelude`,
  khung de bai la `\sm@solstatement`.
- Phan nhom lai tieu de: bo cac nhan "BUOC 2/5", "MODULE n", "ghi de"; danh so lai cac muc 1..50.

### Kiem chung
- `tests/visual.ps1` so sanh hash PNG tung trang voi ban v1.1-beta1: 7 cau hinh GIONG HET tung diem anh
  (ngoai compact trang 6, 16, 17 nhu neu tren). 19 test am/duong van dat.

### Ton dong (se lam o giai doan sau)
- Ten cong khai chua co trong bang tra cuu cua demo: `\smsffont`, `\smmonofont`, `\smthumbtop`,
  `\smthumbheight`, `\smthumbwidth` (bang da day mot trang, them dong se tran sang trang 24) -> T5.2.
## v1.1-dev - Giai doan 2 cua ke hoach 01 (chong loi im lang)

### Thay doi hanh vi (can biet khi nang cap)
- **Gia tri Dung/Sai khong hop le bi bao `[TF-VALUE]`** (truoc day moi gia tri la deu thanh "Dung").
  Chap nhan chinh xac: Đ đ D d T t 1 Đúng Dung True (Dung) va S s F f N n 0 Sai False (Sai).
  Tuy chon goi `strict=false` ha loi xuong canh bao.
- Ma de trung nhau, ma de co ky tu la, so cau khong phai so nguyen duoc bao.

### Them (chi them kiem tra, hinh thuc dau ra khong doi)
- Thong bao thong nhat `[MA]`: TF-VALUE, SAQ-LEN (dap so TLN > 4 ky tu bi cat im lang), SAQ-EMPTY, LEVEL,
  QNUM, NO-PHAN, TF-ITEMS (> 4 y), TF-COUNT (< 4 y), STRATEGY (the thu 4), EXAM-ZERO (smexamreport khong khai
  so cau, truoc day chia cho 0), BBT-LIST (smbbt lech so phan tu), EXAM-CODE, EXAM-DUP, NO-HEADER.
- **Doi chieu dap an (review 3.4):** moi hop chot (`\smfinalmcq/tf/saq`, cuoi `smtfsolution`) ghi dap an chuan
  hoa vao `.aux`; o luot sau moi o ma tran nhanh doi chieu: `[ANS-MISMATCH]` khi hai ben ghi khac nhau,
  `[ANS-DUP]` khi mot cau co hai hop chot khac nhau, `[ANS-MISSING]` (tuy chon `checkmissing=true`) khi cau
  co trong ma tran nhung khong co hop chot. Luot dau va de `\smlinksoff` khong bao.
- Tuy chon goi: `strict=true|false`, `checkmissing=true|false`.
- `tests/run-neg.ps1` + 19 tep `tests/neg/*.tex` (18 bao dung ma, 1 khong duoc bao gi).

### Luu y ky thuat
- Thong bao viet **khong dau**: pdfTeX ngat dong log o cot 79 theo byte, lam gay ky tu UTF-8 giua dong.
- Ghi dap an vao .aux dung `\immediate\write`: ban dau dung `\protected@write` sinh nut whatsit trong
  danh sach doc, lam doi cho ngat trang (rubriconly 19 -> 20 trang).

## v1.1-alpha1 (2026-11-12) - Giai doan 1

### Sua loi
- **Phong chu than (review 3.1):** `newtxtext` khong co `t5ntxtlf.fd` nen chu tieng Viet roi ve
  Computer Modern (VNR) ben canh toan Times. Nay chon theo thu tu: newtxtext (neu co .fd cho ma hoa
  hien hanh), TeX Gyre Termes (t5qtm), Nimbus Roman Vn (t5ptm), Latin Modern. Toan van dung newtxmath.
  Ket qua do duoc: 0 canh bao `Font shape undefined`, 0 font VNR trong PDF.
- **Nhanh lualatex/xelatex (review 3.8):** uu tien TeX Gyre Termes/Heros (di kem TeX Live), nap
  `unicode-math` voi TeX Gyre Termes Math (hoac Latin Modern Math) nen chu va toan cung ho; phim Casio
  dung DejaVu Sans Bold de co glyph U+222B, U+21D4 (truoc day thieu glyph). 0 canh bao font.
- `style=compact`: bo `a4paper` khoi `\newgeometry` (geometry bao "not available in \newgeometry").

### Them / doi
- Nhan co dinh chua qua macro: `\smtxt@exweights`, `\smtxt@abNB/abTH/abVD/abVDC`, `\smtxt@lcdlabel`.
- Cap nhat tieu de, danh sach goi can co, `\ProvidesPackage` thanh `2026/11/12 v1.1-dev`.
- Demo: sua con so "tiet kiem 28% trang" cua compact thanh "20 den 25% (do duoc 23 -> 18 trang)",
  sua mo ta "moi nhan co dinh", ghi chu bien dich 2 luot.
- `tests/run.ps1`: `-Only` nhan danh sach tach bang dau phay trong mot chuoi (`-Only 'a,b'`).

### Luu y
- So trang thay doi nhe do do rong phong: rubriconly 20 -> 19 (cac cau hinh khac giu nguyen).

## v1.0 (2026-11-03)
- Ban goc (thẻ git `v1.0-baseline`).
