"""Phép kiểm dàn trang trên test-layout.tex: lớp phải tự dàn, không đè nhau.

Không so với sách mẫu. Mỗi nhóm ứng với một lỗi từng thấy khi soạn chương mới;
log hộp lề (IGC-SIDE/BLOCK/RESERVE) cho vị trí, PDF cho chữ.
"""
import pdfplumber


def boxes(log, tag):
    """Các dòng log `tag|trang|id|...` -> (trang, phần còn lại)."""
    rows = [l.split("|") for l in log.splitlines() if l.startswith(tag + "|")]
    return [(r[1], dict(f.split("=") for f in r[3:] if "=" in f)) for r in rows]


def check_side(log, check):
    notes = boxes(log, "IGC-SIDE")
    placed = [(p, {k: float(v) for k, v in f.items()}) for p, f in notes if f]
    areas = [(p, {k: float(v) for k, v in f.items()})
             for tag in ("IGC-BLOCK", "IGC-RESERVE") for p, f in boxes(log, tag)]
    check("lay-side", len(placed) == 4 and len(areas) >= 3,
          f"cần 4 hộp lề, >=3 vùng cấm; có {len(placed)}, {len(areas)}")
    for page, n in placed:
        hit = [a for p, a in areas
               if p == page and n["top"] < a["bottom"] - 0.01
               and n["bottom"] > a["top"] + 0.01]
        check("lay-side", not hit,
              f"trang {page}: hộp lề {n['top']}..{n['bottom']} đè {hit}")
    # không rỗng: phải có hộp bị đẩy xuống và hộp được nhích lên
    down = [n for _, n in placed if n["top"] > n["natural"] + 1]
    up = [n for _, n in placed
          if n["top"] < n["natural"] - 1 and n["bottom"] >= n["anchor"]]
    check("lay-side", down and up,
          f"phải có hộp đẩy xuống ({len(down)}) và nhích lên ({len(up)})")


def check_secnum(pdf, log, check):
    """Số mục ở cột lề không bị hộp lề nào che (đo chữ trong PDF)."""
    # lọc theo cỡ trước khi ghép chữ: chữ hộp lề đè lên làm trộn hai lớp
    big = pdf.pages[2].filter(
        lambda o: o["object_type"] != "char"
        or (o["size"] > 15 and o["x0"] < 200 and 150 < o["top"] < 700))
    num = word(big.extract_words(x_tolerance=1.2), "3.1")
    notes = [(float(f["top"]), float(f["bottom"]))
             for p, f in boxes(log, "IGC-SIDE") if f and p == "43"]
    hit = [n for n in notes
           if num and n[0] < num["bottom"] and n[1] > num["top"]]
    check("lay-secnum", num and notes and not hit,
          f"số mục {num and (round(num['top'], 2), round(num['bottom'], 2))}"
          f" bị che bởi {hit}; hộp trên trang: {notes}")


def word(words, text):
    return next((w for w in words if w["text"] == text), None)


def check_boxes(pdf, ref, check):
    """Mục trong Key words và hộp learn nằm gọn trong bề rộng hộp."""
    page = pdf.pages[0]
    words = page.extract_words(x_tolerance=1.2)
    limit = ref["layout"]["box_right_recto"]
    side = [w for w in words if w["x0"] < limit - 20 and 200 < w["top"] < 700]
    over = [w["text"] for w in side if w["x1"] > limit]
    check("lay-wrap", side and not over, f"chữ vượt mép hộp {limit}: {over}")
    for first, last in (("rather", "box"), ("objective", "frame")):
        a, b = word(side, first), word(side, last)
        check("lay-wrap", a and b and b["bottom"] - a["bottom"] > 8,
              f"mục '{first} … {last}' phải xuống dòng")
    one, two = word(side, "line"), word(side, "second")
    check("lay-wrap", one and two and two["top"] > one["bottom"],
          "mục sau phải nằm dưới dòng cuối của mục đã xuống dòng")


def check_graph(pdf, check):
    words = pdf.pages[2].extract_words(x_tolerance=1.2)
    above, top = word(words, "ABOVEGRAPH"), word(words, "TOPLABEL")
    gap = top["top"] - above["bottom"] if above and top else None
    check("lay-graph", gap is not None and gap > 1,
          f"khe giữa câu dẫn và nhãn trên cùng: {gap}")


def check_summary(pdf, check):
    words = pdf.pages[3].extract_words(x_tolerance=1.2)
    a, b = word(words, "COLAHEAD"), word(words, "COLBHEAD")
    diff = abs(a["bottom"] - b["bottom"]) if a and b else None
    check("lay-summary", diff is not None and diff <= 0.1,
          f"hai tiêu đề cột lệch {diff}")


def audit_layout(ref, pdf_path, log, check):
    check_side(log, check)
    with pdfplumber.open(pdf_path) as pdf:
        check("lay-pages", len(pdf.pages) == 4,
              f"test-layout: cần 4 trang, có {len(pdf.pages)}")
        if len(pdf.pages) == 4:
            check_boxes(pdf, ref, check)
            check_graph(pdf, check)
            check_secnum(pdf, log, check)
            check_summary(pdf, check)
