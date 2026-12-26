# -*- coding: utf-8 -*-
"""Bộ kiểm thử hồi quy cho olympiadbook.sty.

Cách chạy (từ thư mục Books_Olympiad):
    python tests/run_tests.py                 # toàn bộ
    python tests/run_tests.py -k simil        # chỉ các ca có "simil" trong tên
    python tests/run_tests.py --no-matrix     # bỏ ma trận tuỳ chọn trên main.tex
    python tests/run_tests.py --keep          # giữ thư mục biên dịch để xem lại

Mọi thứ biên dịch trong một thư mục tạm; thư mục dự án không bị thay đổi.
Mã thoát 0 khi tất cả đạt, 1 khi có ca không đạt.
Cần: xelatex, lualatex, pdflatex, latexmk, pdftotext. Ca kiểm tra đích liên kết cần pypdf.
"""
import argparse
import concurrent.futures as cf
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
BOOK = r"\documentclass[11pt,twoside,openright]{book}"
SOL = "\\begin{solution}\nLoi giai mau.\n\\end{solution}\n"


def ex(body, name="De A", opts=""):
    return f"\\begin{{examset}}[{opts}]{{{name}}}\n{body}\\end{{examset}}\n"


def prob(opts="", body="De bai.\n", sol=SOL):
    return f"\\begin{{problem}}[{opts}]\n{body}{sol}\\end{{problem}}\n"


def doc(body, pkg="", pre="", cls=BOOK, tail="\\printallanswers\n", before=""):
    return f"{cls}\n{before}\n\\usepackage[{pkg}]{{olympiadbook}}\n{pre}\n\\begin{{document}}\n{body}{tail}\\end{{document}}\n"


LONGTXT = "Ky thi chon hoc sinh gioi quoc gia mon Toan hoc cap trung hoc pho thong nam hoc hai nghin khong tram hai muoi lam"


def COVER(n):
    lines = " ".join(f"Tieu de dong {i} rat dai cua cuon sach\\\\" for i in range(n))
    return "\\booktitle{" + lines + "}\\booksubtitle{PHUDEQQ}\\bookauthor{TACGIAQQ}"


FLOAT = "\\begin{table}[ht]\\centering\\begin{tabular}{c}FLOATQQ\\end{tabular}\\caption{CAPQQ}\\end{table}\n"


SIMPLE = ex(prob())
BACK = "\\printallanswers\n\\backmatter\\printexamstats\\printtopicindex\n"


def sol(text):
    return f"\\begin{{solution}}\n{text}\n\\end{{solution}}\n"


# Mỗi ca: tên -> (nguồn, điều kiện). Điều kiện:
#   error : regex của lỗi đầu tiên; bỏ trống nghĩa là phải 0 lỗi
#   has / hasnt : chuỗi phải có / không được có trong PDF
#   warn / nowarn : regex phải có / không được có trong log
#   engine : mặc định xelatex
CASES = {
    # --- nội dung
    "B1_ngoac_dau_loi_giai": (doc(ex(prob(sol=sol("[0,1] la doan DOANQQ.")))), {"has": ["[0,1]"]}),
    "B1_tieu_de_cung_dong": (doc(ex(prob(sol="\\begin{solution}[Cach TIEUDE]\nA.\n\\end{solution}\n"))), {"has": ["Cach TIEUDE"]}),
    "B2_similar_tieu_de": (doc(ex(prob(sol="\\begin{similarprob}[Bai tap XYZ]\nA.\n\\end{similarprob}\n"))), {"has": ["Bai tap XYZ"], "hasnt": [".code"]}),
    "B3_similar_dapso_inline": (doc(ex(prob(sol="\\begin{similarprob}[dapso={DAPSOQQ}]\nA.\n\\end{similarprob}\n")), pkg="mode=inline"), {"has": ["DAPSOQQ"], "hasnt": [".code"]}),
    "B3_similar_dapso_full": (doc(ex(prob(sol="\\begin{similarprob}[dapso={DAPSOQQ}]\nA.\n\\end{similarprob}\n"))), {"has": ["DAPSOQQ"]}),
    "B4_examonly_khong_lo": (doc(ex(prob(sol="") + "\\begin{solution}\nDAPANLOQQ\n\\end{solution}\n"), pkg="mode=examonly"), {"hasnt": ["DAPANLOQQ"]}),
    "A2_examonly_ghi_chu_ngoai_bai": (doc(ex(prob(sol="") + "\\begin{remark}\nGHICHUQQ\n\\end{remark}\n"), pkg="mode=examonly"), {"has": ["GHICHUQQ"]}),
    "capture_verb_dau": (doc(ex(prob(sol=sol("\\verb|#%$_^&{| VERBQQ.")))), {"has": ["VERBQQ"]}),
    "capture_listings": (doc(ex(prob(sol=sol("\\begin{lstlisting}\nint x; // 100%\n\\end{lstlisting}\nLISTQQ"))), pre="\\usepackage{listings}"), {"has": ["LISTQQ"]}),
    "capture_pdflatex_chu_co_dau": (doc(ex(prob(sol=sol("Đặt ẩn phụ VIETQQ.")))), {"has": ["VIETQQ"], "engine": "pdflatex"}),
    # --- dùng sai
    "B6_problem_ngoai_examset": (doc(prob()), {"error": "Moi problem phai nam"}),
    "A1_long_examset": (doc(ex(SIMPLE)), {"error": "long examset"}),
    "A1_long_problem": (doc(ex(prob(body="De.\n" + prob(), sol=""))), {"error": "long problem"}),
    "A1_de_sau_lenh_in": (doc(SIMPLE, tail="\\printallanswers\n" + SIMPLE), {"warn": "nam sau lenh in"}),
    "B6_in_truoc_de": (doc("\\printallanswers\n" + SIMPLE, tail=""), {"warn": "Chua co de thi"}),
    "B7_dokho_thap_phan": (doc(ex(prob("dokho=2.5"))), {"warn": "dokho phai la so"}),
    "B7_dokho_rong": (doc(ex(prob("dokho="))), {"warn": "dokho phai la so"}),
    "B14_font_sai": (doc(SIMPLE, pkg="font=xyz"), {"error": "font=xyz"}),
    "B14_examstart_sai": (doc(SIMPLE, pkg="examstart=xyz"), {"error": "examstart=xyz"}),
    "B14_printmodel_sai": (doc(SIMPLE, pkg="printmodel=xyz"), {"error": "printmodel=xyz"}),
    "khoa_problem_sai": (doc(ex(prob("dokh=2"))), {"error": "Khoa `dokh'"}),
    "A6_thong_bao_tieng_anh": (doc(ex(prob("dokh=2")), pkg="lang=en"), {"error": "Invalid problem key"}),
    "B10_thong_ke_khi_rong": (doc("", tail="\\backmatter\\printexamstats\\printtopicindex\n"), {}),
    # --- điểm
    "B9_tabularx_dem_mot_lan": (doc(ex(prob("diem=1", sol=sol("\\begin{tabularx}{\\linewidth}{X}\nA\\score{1}\\\\\n\\end{tabularx}"))), pre="\\usepackage{tabularx}"), {"nowarn": "Thang diem"}),
    "B9_score_va_markitem_rieng": (doc(ex(prob("diem=7", sol=sol("A\\score{7}\n\\begin{markscheme}\n\\markitem{3}{y}\n\\markitem{4}{z}\n\\end{markscheme}")))), {"nowarn": "Thang diem"}),
    "score_lech_co_canh_bao": (doc(ex(prob("diem=7", sol=sol("A\\score{3}")))), {"warn": "Thang diem bai 1.1"}),
    "B15_diem_khong_phai_so": (doc(ex(prob("diem={7 diem}"))), {"warn": "khong phai la so"}),
    "B15_tongdiem_lech": (doc(ex(prob("diem=7"), opts="tongdiem=20")), {"warn": "tongdiem la 20"}),
    "B15_tongdiem_khop": (doc(ex(prob("diem=7"), opts="tongdiem={7 diem}")), {"nowarn": "tongdiem"}),
    "B16_diem_phay_khong_ngoac": (doc(ex(prob("diem=1,5,dokho=2"))), {"has": ["1,5 điểm"]}),
    "B16_dokho_phay_van_loi": (doc(ex(prob("diem=7,dokho=2,5"))), {"error": "Khoa `5'"}),
    "B16_tong_dau_phay": (doc(ex(prob("diem={6,5}", sol=sol("A\n\\begin{markscheme}\n\\markitem{3,25}{y}\n\\markitem{3,25}{z}\n\\end{markscheme}")))), {"has": ["6,5đ"], "hasnt": ["6.5đ"]}),
    # --- cấu trúc
    "B11_goi_y_roi_loi_giai": (doc(ex(prob(sol="\\begin{hint}\nH\n\\end{hint}\n" + SOL)), tail="\\printallhints\n\\printallsolutions\n"), {"nowarn": "multiply defined", "engine": "pdflatex"}),
    "B12_lemma_trong_de": (doc(ex("".join(f"\\begin{{problem}}\n\\begin{{lemma}}L{i}\\end{{lemma}}\n\\end{{problem}}\n" for i in range(3)))), {"nowarn": "same identifier", "engine": "pdflatex"}),
    "B13_de_khong_loi_giai": (doc(ex(prob(sol="")) + SIMPLE), {"hasnt": ["ĐỀ SỐ 1\nDe A\nBÀI 1 Lời giải"], "count": {"LỜI GIẢI | ĐỀ SỐ": 1}}),
    "B18_ten_ngan": (doc(ex(prob(body=("chu " * 150 + "\n\n") * 8), "Ten rat dai " * 20, "tenngan=TENNGANQQ")), {"has": ["TENNGANQQ"], "nowarn": "headheight is too small"}),
    "B18_ten_dai_khong_tran": (doc(ex(prob(body=("chu " * 150 + "\n\n") * 8), "Ten rat dai " * 20)), {"warn": "qua dai", "nowarn": "headheight is too small"}),
    "D2_muc_luc_moi_de_mot_dong": ("\\documentclass[11pt,twoside,openright]{book}\n\\usepackage{olympiadbook}\n\\begin{document}\n\\tableofcontents\n\\mainmatter\n\\part{P}\n" + ex(prob(), "TENDEQQ") + "\\printallanswers\n\\end{document}\n", {"pdfpage": (2, 3), "count_toc": {"TENDEQQ": 1}}),
    "D6_screen": (doc(SIMPLE, pkg="screen=true"), {}),
    "A10_auxdir": (doc(ex(prob(sol=sol("AUXQQ"))), pkg="auxdir=obaux"), {"has": ["AUXQQ"], "mkdir": "obaux", "file_in": "obaux"}),
    "A7_tat_macro_toan": (doc(SIMPLE, pkg="mathmacros=false", tail="\\ifdefined\\sumcyc MACROCON\\else MACROTAT\\fi\n"), {"has": ["MACROTAT"]}),
    "A7_mac_dinh_co_macro_toan": (doc(SIMPLE, tail="\\ifdefined\\sumcyc MACROCON\\else MACROTAT\\fi\n"), {"has": ["MACROCON"]}),
    # --- float trong hộp
    "R1_float_trong_de": (doc(ex(prob(body=FLOAT))), {"has": ["FLOATQQ", "CAPQQ"]}),
    "R1_float_loi_giai_inline": (doc(ex(prob(sol=sol(FLOAT))), pkg="mode=inline"), {"has": ["FLOATQQ", "CAPQQ"]}),
    "R1_float_loi_giai_full": (doc(ex(prob(sol=sol(FLOAT)))), {"has": ["FLOATQQ", "CAPQQ"]}),
    "R1_float_hint": (doc(ex(prob(sol="\\begin{hint}\n" + FLOAT + "\\end{hint}\n"))), {"has": ["FLOATQQ"]}),
    "R1_float_remark": (doc(ex(prob(sol="\\begin{remark}\n" + FLOAT + "\\end{remark}\n"))), {"has": ["FLOATQQ"]}),
    "R1_float_probfigure": (doc(ex(prob(sol=sol("\\begin{probfigure}{X}\n" + FLOAT + "\\end{probfigure}")))), {"has": ["FLOATQQ"]}),
    "R1_float_tham_chieu": (doc(ex(prob(body="\\begin{figure}[ht]\\centering HINHQQ\\caption{C}\\label{f:x}\\end{figure}\nXem hinh \\ref{f:x}.\n"))), {"has": ["HINHQQ"], "nowarn": "undefined references"}),
    "R1_float_ngoai_hop_van_noi": (doc(ex(prob()) + FLOAT, tail="\\printallanswers\n"), {"has": ["FLOATQQ"]}),
    # --- màu khi in
    "R2_xcolor_truoc_xam": (doc(SIMPLE, pkg="print=true", before="\\usepackage{xcolor}"), {"nocolorops": ["rg", "RG", "k", "K"]}),
    "R2_xcolor_truoc_cmyk": (doc(SIMPLE, pkg="print=true,printmodel=cmyk", before="\\usepackage{xcolor}"), {"nocolorops": ["rg", "RG"]}),
    "R2_xcolor_truoc_ban_thuong": (doc(SIMPLE, before="\\usepackage{xcolor}"), {}),
    # --- nội dung dài, giá trị sai
    "R3_bia_dai_tu_giam_co": (doc("\\makecover\n" + SIMPLE, pre=COVER(5)), {"cover_y": ("PHUDEQQ", 0.70), "nowarn": "Noi dung bia"}),
    "R3_bia_qua_dai_canh_bao": (doc("\\makecover\n" + SIMPLE, pre=COVER(14)), {"warn": "Noi dung bia"}),
    "R4_thong_tin_de_dai": (doc(ex(prob(), opts=f"kythi={{{LONGTXT}}},nguon={{{LONGTXT}}}")), {"nowarn": "Overfull .hbox"}),
    "R6_bleed_sai": (doc(SIMPLE, pkg="bleed=abc"), {"error": "bleed=abc"}),
    "R6_bleed_am": (doc(SIMPLE, pkg="bleed=-3mm"), {"error": "bleed=-3mm"}),
    "R6_binding_sai": (doc(SIMPLE, pkg="binding=abc"), {"error": "binding=abc"}),
    "R6_bleed_dung": (doc(SIMPLE, pkg="bleed=3.5mm"), {}),
    "R7_khoa_examset_sai": (doc(ex(prob(), opts="nammm=2")), {"error": "Khoa `nammm' cua examset"}),
    "R7_tongdiem_phay": (doc(ex(prob("diem={20,5}"), opts="tongdiem=20,5,nam=2025")), {"has": ["20,5", "2025"], "nowarn": "tongdiem"}),
    "R7_so_sau_khoa_khac_van_loi": (doc(ex(prob(), opts="tongdiem=20,nam=2025,5")), {"error": "Khoa `5' cua examset"}),
    "R8_do_kho_dau_phay": (doc(ex(prob("dokho=2") + prob("dokho=3")), tail=BACK), {"has": ["2,5"], "hasnt": ["2.5"]}),
    "R8_do_kho_tieng_anh": (doc(ex(prob("dokho=2") + prob("dokho=3")), pkg="lang=en", tail=BACK), {"has": ["2.5"]}),
    "R9_chu_sau_end": (doc(ex(prob(sol="\\begin{hint}\nH\n\\end{hint} CHUTHUA\n" + SOL))), {"warn": "CHUTHUA.*bi bo"}),
    "R9_chu_thich_sau_end": (doc(ex(prob(sol="\\begin{hint}\nH\n\\end{hint} % ghi chu\n" + SOL))), {"nowarn": "bi bo|Characters dropped"}),
    "R9_verbatim_nguoi_dung": (doc(ex(prob()) + "\\begin{verbatim}\nx\n\\end{verbatim} CHU\n"), {"warn": "Characters dropped"}),
    "R5_vi_du_trong_tai_lieu": (re.search(r"```latex\n(\\documentclass.*?)```", (ROOT / "HuongDan_olympiadbook.md").read_text(encoding="utf-8"), re.S).group(1), {"nowarn": "olympiadbook Warning"}),
    # --- đợt R10-R15
    "R10_oneside": (doc(ex(prob("diem=1", sol=sol("A\\score{1}")) * 8), cls="\\documentclass[11pt,oneside]{book}"), {"nowarn": "fancyhdr Warning"}),
    "R11_phien_ban": (doc(SIMPLE), {"warn": r"Package: olympiadbook 2026/11/09 v2\.1"}),
    "R13_in_hai_lan": (doc(ex(prob(sol=sol("\\begin{claim}\\label{c:x}A\\end{claim}\n\\begin{align}\\label{e:x}a=b\\end{align}"))), tail="\\printallanswers\n\\printallanswers\n"), {"nowarn": "multiply defined", "engine": "pdflatex"}),
    "R14_mac_dinh_giu_so_cu": (doc(ex(prob(body="\\label{p:x}De.\n", sol=sol("\\begin{lemma}L\\end{lemma}"))) + ex(prob(body="Xem bai \\ref{p:x}.\n"))), {"has": ["Xem bai 1.", "Bổ đề 1.1"]}),
    "R14_fullref": (doc(ex(prob(sol="")) + ex(prob(body="\\label{p:x}De.\n", sol=sol("\\begin{lemma}L\\end{lemma}"))) + ex(prob(body="Xem bai \\ref{p:x}.\n")), pkg="fullref=true"), {"has": ["Xem bai 2.1.", "Bổ đề 2.1.1"]}),
    "R15_right_o_phan_2": (doc(ex(prob()) + ex(prob()), pkg="examstart=right"), {"odd_page": ["LỜI GIẢI | ĐỀ SỐ 1", "LỜI GIẢI | ĐỀ SỐ 2"]}),
    # --- tương thích
    "B8_siunitx": (doc(SIMPLE, pre="\\usepackage{siunitx}"), {}),
    "B8_tu_dinh_nghia_macro": (doc(SIMPLE, pre="\\DeclareMathOperator{\\lcm}{BCNN}\\newcommand\\abs[1]{|#1|}\\newcommand\\R{X}"), {}),
    "B8_lemma_tu_dinh_nghia": (doc(ex(prob(sol=sol("\\begin{lemma}LEMQQ\\end{lemma}"))), pre="\\newtheorem{theorem}{T}\\newtheorem{lemma}[theorem]{L}"), {"has": ["LEMQQ"]}),
    "B8_remark_tu_dinh_nghia": (doc(SIMPLE, pre="\\newtheorem{remark}{R}"), {"warn": "nguoi dung dinh nghia"}),
    "lop_article": (doc(ex(prob("chuyende={A}")), cls="\\documentclass[11pt,twoside]{article}", tail=BACK.replace("\\backmatter", "")), {"warn": "khong co .string.chapter|khong co .chapter"}),
    "lop_memoir": (doc(ex(prob("chuyende={A}")), cls="\\documentclass[11pt]{memoir}", tail=BACK.replace("\\backmatter", "")), {}),
    "goi_cleveref": (doc(SIMPLE, pre="\\usepackage{cleveref}"), {}),
    "goi_tkz": (doc(SIMPLE, pre="\\usepackage{tkz-euclide}"), {}),
}
# Ma trận trên main.tex: tên|engine|tuỳ chọn
MATRIX = """xe_full|xelatex|
lua_full|lualatex|
pdf_full|pdf|
xe_examonly|xelatex|mode=examonly
xe_inline|xelatex|mode=inline
pdf_inline|pdf|mode=inline
lua_inline|lualatex|mode=inline
xe_gray|xelatex|print=true
xe_cmyk|xelatex|print=true,printmodel=cmyk
xe_b5|xelatex|paper=b5
xe_a4|xelatex|paper=a4
xe_en|xelatex|lang=en
xe_crimson|xelatex|theme=crimson
xe_emerald|xelatex|theme=emerald
xe_mono|xelatex|theme=monochrome
xe_pagella|xelatex|font=pagella
lua_pagella|lualatex|font=pagella
xe_none|xelatex|font=none
xe_flow|xelatex|examstart=flow
xe_right|xelatex|examstart=right
xe_nomarks|xelatex|marks=false,tags=false
xe_screen|xelatex|screen=true
xe_crop|xelatex|bleed=3mm,cropmarks=true
pdf_crop|pdf|bleed=3mm,cropmarks=true
lua_crop|lualatex|bleed=3mm,cropmarks=true""".splitlines()


def sh(cmd, cwd, timeout=300):
    return subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)


def text_of(pdf, first=None, last=None):
    cmd = ["pdftotext", "-enc", "UTF-8"]
    if first:
        cmd += ["-f", str(first), "-l", str(last)]
    out = subprocess.run(cmd + [str(pdf), "-"], stdout=subprocess.PIPE).stdout
    return out.decode("utf8", "replace")


def run_case(name, src, cond, base, sty):
    d = base / name
    d.mkdir()
    shutil.copy(sty, d / "olympiadbook.sty")
    if "mkdir" in cond:
        (d / cond["mkdir"]).mkdir()
    (d / "t.tex").write_text(src, encoding="utf-8")
    engine = cond.get("engine", "xelatex")
    for _ in range(3):
        sh([engine, "-interaction=nonstopmode", "t.tex"], d)
    log = (d / "t.log").read_text(encoding="utf-8", errors="replace")
    flat = log.replace("\n", "")
    errs = re.findall(r"^! .*", log, re.M)
    pdf = d / "t.pdf"
    txt = text_of(pdf) if pdf.exists() else ""
    bad = []
    if "error" in cond:
        if not errs or not re.search(cond["error"], errs[0]):
            bad.append(f"mong loi /{cond['error']}/, thuc te: {errs[:1]}")
    elif errs:
        bad.append(f"loi khong mong doi: {errs[0][:90]}")
    if "error" not in cond and not pdf.exists():
        bad.append("khong tao duoc PDF")
    for s in cond.get("has", []):
        if s not in txt:
            bad.append(f"thieu chuoi: {s!r}")
    for s in cond.get("hasnt", []):
        if s in txt:
            bad.append(f"xuat hien chuoi: {s!r}")
    for s, n in cond.get("count", {}).items():
        if txt.count(s) != n:
            bad.append(f"{s!r}: {txt.count(s)} lan, mong {n}")
    if "count_toc" in cond and pdf.exists():
        toc = text_of(pdf, 1, 2)
        for s, n in cond["count_toc"].items():
            if toc.count(s) != n:
                bad.append(f"muc luc {s!r}: {toc.count(s)} lan, mong {n}")
    if "warn" in cond and not re.search(cond["warn"], flat):
        bad.append(f"thieu canh bao /{cond['warn']}/")
    if "nowarn" in cond and re.search(cond["nowarn"], flat):
        bad.append(f"co canh bao /{cond['nowarn']}/")
    if "odd_page" in cond and pdf.exists():
        n_pages = int(re.search(r"Output written.*?\((\d+) page", flat).group(1))
        for s in cond["odd_page"]:
            where = [p for p in range(1, n_pages + 1) if s in text_of(pdf, p, p)]
            if not where or any(p % 2 == 0 for p in where):
                bad.append(f"{s!r} o trang {where}")
    if "cover_y" in cond and pdf.exists():
        word, limit = cond["cover_y"]
        from pypdf import PdfReader
        page = PdfReader(str(pdf)).pages[0]
        h = float(page.mediabox.height)
        ys = []

        def visit(text, cm, tm, fd, fs):
            if word in text:
                ys.append(tm[4] * cm[1] + tm[5] * cm[3] + cm[5])

        page.extract_text(visitor_text=visit)
        if not ys or (h - min(ys)) / h > limit:
            bad.append(f"{word} nam ngoai vung mau")
    if "nocolorops" in cond and pdf.exists():
        from pypdf import PdfReader
        found = set()
        for pg in PdfReader(str(pdf)).pages:
            data = pg.get_contents()
            if data is not None:
                found |= set(re.findall(r"(?:^|\s)(rg|RG|k|K)(?=\s)", data.get_data().decode("latin1")))
        hit = found & set(cond["nocolorops"])
        if hit:
            bad.append(f"con toan tu mau: {sorted(hit)}")
    if "file_in" in cond and not list((d / cond["file_in"]).glob("t-ob-*.tex")):
        bad.append("khong co tep phu trong auxdir")
    return name, bad


def run_anchor(base, sty):
    try:
        from pypdf import PdfReader
    except ImportError:
        return "B5_dich_lien_ket", ["(bo qua: thieu pypdf)"]
    name = "B5_dich_lien_ket"
    body = "".join(prob("diem=1", "\n\n".join(f"Doan {j} bai {k}: " + "chu " * 40 for j in range(3)) + "\n",
                        sol("Giai " * 60)) for k in range(25))
    n, bad = run_case(name, doc(ex(body)), {}, base, sty)
    if bad:
        return n, bad
    d = base / name
    aux = (d / "t.aux").read_text(encoding="utf-8", errors="replace")
    labs = re.findall(r"\\newlabel\{(ob@prob@[\d.]+)\}\{\{[^}]*\}\{(\d+)\}\{[^}]*\}\{([^}]*)\}", aux)
    r = PdfReader(str(d / "t.pdf"))
    nd, pl = r.named_destinations, r.page_labels
    wrong = [k for k, p, a in labs if a in nd and str(pl[r.get_destination_page_number(nd[a])]) != p]
    return name, ([f"{len(wrong)}/{len(labs)} dich sai trang"] if wrong or not labs else [])


def run_matrix(line, base, sty):
    name, engine, opts = line.split("|")
    d = base / "mx" / name
    d.mkdir(parents=True)
    shutil.copy(sty, d / "olympiadbook.sty")
    shutil.copy(ROOT / "main.tex", d / "main.tex")
    (d / "r.tex").write_text("\\def\\OBopts{%s}\\input{main}\n" % opts, encoding="ascii")
    sh(["latexmk", f"-{engine}", "-interaction=nonstopmode", "-f", "r.tex"], d, 500)
    log = (d / "r.log").read_text(encoding="utf-8", errors="replace")
    bad = []
    errs = re.findall(r"^! .*", log, re.M)
    if errs:
        bad.append(errs[0][:90])
    if "Package olympiadbook Warning" in log:
        bad.append("co canh bao cua goi")
    if "Missing character" in log:
        bad.append("thieu glyph")
    if not (d / "r.pdf").exists():
        bad.append("khong tao duoc PDF")
    return "mx_" + name, bad


def jobs_named(jobs):
    return [(j, f"job_{i}") for i, j in enumerate(jobs)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-k", default="", help="chi chay ca co chuoi nay trong ten")
    ap.add_argument("--no-matrix", action="store_true")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--sty", default=str(ROOT / "olympiadbook.sty"))
    ap.add_argument("-j", type=int, default=8)
    a = ap.parse_args()
    sty = pathlib.Path(a.sty).resolve()
    base = pathlib.Path(tempfile.mkdtemp(prefix="obtest-"))
    jobs = []
    with cf.ThreadPoolExecutor(a.j) as ex_:
        for n, (src, cond) in CASES.items():
            if a.k in n:
                jobs.append(ex_.submit(run_case, n, src, cond, base, sty))
        if a.k in "B5_dich_lien_ket":
            jobs.append(ex_.submit(run_anchor, base, sty))
        if not a.no_matrix:
            for line in MATRIX:
                if a.k in "mx_" + line.split("|")[0]:
                    jobs.append(ex_.submit(run_matrix, line, base, sty))
        res = []
        for j, label in jobs_named(jobs):
            try:
                res.append(j.result())
            except Exception as e:  # lỗi của chính ca kiểm thử không được dừng cả loạt
                res.append((label, [f"loi khi chay ca kiem thu: {e!r}"]))
        res.sort()
    fails = [r for r in res if r[1]]
    for n, bad in res:
        print(("FAIL " if bad else "ok   ") + n + ("  <- " + "; ".join(bad) if bad else ""))
    print(f"\n{len(res) - len(fails)}/{len(res)} ca dat")
    if a.keep:
        print("Thu muc bien dich:", base)
    else:
        shutil.rmtree(base, ignore_errors=True)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
