#!/usr/bin/env python3
"""audit_dod.py -- Definition of Done của plan-001 (được audit.py gọi cuối cùng).

  dod2       : mọi ngoại lệ với trang mẫu thuộc đúng một nhóm trong
               exceptions.json (hai chiều).
  d3-*       : tài liệu chỉ dùng lệnh của lớp (test-canon.tex) không mang các
               sai lệch vi mô 3B mục 8.
  r-*        : phép kiểm riêng cho quy tắc chưa nhóm nào chạm tới.
  trace      : mọi ID trong Phần I.1 của kế hoạch có tên phép kiểm trong
               reference.json["trace"], và các nhóm đó đã chạy, đã đạt.
"""
import json
import re
import subprocess
from pathlib import Path

import pdfplumber

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
PLAN = ROOT.parent / "plans"


# ====================== tiêu chí 2: phân loại ngoại lệ ======================
def collect_exceptions(ref):
    keys = set()
    for block, spec in ref.items():
        if not re.fullmatch(r"m\d+", block):
            continue
        for tag in spec.get("line_exceptions", {}):
            keys.add(f"{block}:{tag}")
        for tag in spec.get("shape_exceptions", {}):
            keys.add(f"{block}:shape:{tag}")
        for name in ("x_exceptions", "width_exceptions", "rule_x0_exceptions"):
            for tag in spec.get(name, {}):
                keys.add(f"{block}:{tag}")
        for tag in spec.get("known_line_mismatch", []):
            keys.add(f"{block}:{tag}")
    return keys


def check_exceptions(ref, check):
    table = json.loads((TESTS / "exceptions.json").read_text(encoding="utf-8"))
    seen = {}
    for item in table["items"]:
        check("dod2", item["class"] in table["classes"] and item.get("evidence"),
              f"nhóm lạ hoặc thiếu bằng chứng: {item['class']}")
        for key in item["keys"]:
            check("dod2", key not in seen, f"{key}: xếp hai nhóm")
            seen[key] = item["class"]
    used = collect_exceptions(ref)
    for key in sorted(used):
        check("dod2", key in seen, f"ngoại lệ chưa được phân nhóm: {key}")
    for key in sorted(set(seen) - used):
        check("dod2", False, f"nhóm ghi ngoại lệ không còn tồn tại: {key}")
    count = {}
    for key in used & set(seen):
        count[seen[key]] = count.get(seen[key], 0) + 1
    print("  ngoại lệ theo nhóm:", ", ".join(
        f"{k} {v}" for k, v in sorted(count.items())), f"(tổng {len(used)})")
    check("dod2", "width_medium" not in ref.get("m4", {})
          or "m4:width_medium" in table["tolerances"],
          "dung sai nới width_medium chưa được giải thích")


# ====================== tài liệu chuẩn: tiêu chí 3, BR, K ===================
def base_of(page, char):
    return page.height - char["matrix"][5]


def lines(page, x_from=0, x_to=700):
    rows = {}
    for c in page.chars:
        if x_from <= c["x0"] < x_to and c["text"].strip():
            rows.setdefault(round(base_of(page, c), 2), []).append(c)
    out = []
    for base in sorted(rows):
        chars = sorted(rows[base], key=lambda c: c["x0"])
        out.append((base, "".join(c["text"] for c in chars), chars))
    return out


def find(page, word, x_from=0):
    return [row for row in lines(page, x_from) if word in row[1]]


def font(char):
    return char["fontname"].split("+")[-1]


def cmyk_is(obj, want, tol=0.002):
    value = obj.get("non_stroking_color")
    return isinstance(value, (tuple, list)) and len(value) == 4 \
        and all(abs(a - b / 100) <= tol for a, b in zip(value, want))


def is_unit_font(char):
    return "Black" in char["fontname"]  # tên nhúng: Dax-Black hoặc DaxBlack


def check_toc(pdf, check):
    """3B §8: nhãn Unit, rule, cột phải, mép trái trang v."""
    lefts, total = {}, 0
    for number in range(3):
        page = pdf.pages[number]
        recto = number != 1
        want_left, want_right = (128.98, 366.61) if recto else (122.83, 360.47)
        labels = [(b, cs) for b, text, cs in lines(page, 0, 260)
                  if re.match(r"Unit\d", text) and is_unit_font(cs[0])]
        total += len(labels)
        for base, chars in labels:
            check("d3-toc", abs(chars[0]["x0"] - want_left) <= 0.02,
                  f"trang {number + 1}: nhãn Unit tại {chars[0]['x0']:.2f}")
            label = [c for c in chars if is_unit_font(c)]
            rules = [o for o in page.lines + page.rects
                     if o["width"] > 300 and abs((o["top"] + o["bottom"]) / 2
                                                 - (base - 1.0)) < 0.5]
            check("d3-toc", len(rules) == 1 and abs(
                rules[0]["x0"] - label[-1]["x1"] - 5.08) <= 0.05,
                f"trang {number + 1}: khe nhãn → rule khác 5.08")
        starts = {round(cs[0]["x0"], 2)
                  for _, text, cs in lines(page, 340)
                  if text.startswith("Chapter")}
        check("d3-toc", not starts or (len(starts) == 1 and abs(
            starts.pop() - want_right) <= 0.02),
            f"trang {number + 1}: cột phải không cùng một mép")
        lefts[number] = min(cs[0]["x0"] for _, _, cs in lines(page, 100, 340))
    check("d3-toc", total == 6, f"phải thấy đủ 6 nhãn Unit, thấy {total}")
    check("d3-toc", abs(lefts[0] - lefts[2]) <= 0.02,
          f"mép trái trang v {lefts[2]:.2f} khác trang iii {lefts[0]:.2f}")


def strokes(page, ref, name):
    """Chiều dài các nét ngang 0.5 mang màu `name' (đường kẻ hoặc hình tô)."""
    want = ref["colors_pct"][name]
    out = [o["width"] for o in page.lines
           if o["height"] < 0.1 and abs(o.get("linewidth", 0) - 0.5) <= 0.02
           and cmyk_is({"non_stroking_color": o.get("stroking_color")}, want)]
    return out + [o["width"] for o in page.rects
                  if 0.45 <= o["height"] <= 0.55 and cmyk_is(o, want)]


def glyph_run(page, word):
    """Các glyph tạo nên `word' (glyph ghép chứa nhiều ký tự)."""
    glyphs = [c for c in page.chars if c["text"].strip()]
    for start in range(len(glyphs)):
        text, end = "", start
        while end < len(glyphs) and len(text) < len(word):
            text += glyphs[end]["text"]
            end += 1
        if text == word:
            return glyphs[start:end]
    return []


def hint_boxes(page, ref):
    return [r for r in page.rects if 100 < r["width"] < 150
            and cmyk_is(r, ref["colors_pct"]["COL15"])]


def check_body(ref, pdf, check):
    recto, verso = pdf.pages[3], pdf.pages[4]
    for page, side, x in ((recto, "recto", 53.86), (verso, "verso", 48.19)):
        boxes = hint_boxes(page, ref)
        check("d3-note", boxes and all(abs(r["width"] - 136.06) <= 0.02
                                       for r in boxes),
              f"{side}: hộp lề phải rộng đúng 136.06")
        main = min(c["x0"] for _, t, cs in find(page, "PARA", 190) for c in cs)
        check("r-BR13", boxes and abs(boxes[0]["x0"] - x) <= 0.02
              and boxes[0]["x1"] < main, f"{side}: hộp lề phải ở bên TRÁI")
    paras = [row[0] for row in find(recto, "PARA", 190)]
    gaps = [round(b - a, 2) for a, b in zip(paras, paras[1:])]
    check("d3-parskip", len(gaps) == 2 and all(abs(g - 17.67) <= 0.02
                                               for g in gaps),
          f"khoảng đoạn phải luôn 17.67: {gaps}")
    # BR-22: bộ đếm
    text = "".join(c["text"] for c in recto.chars).replace(" ", "")
    check("r-BR22", all(s in text for s in ("Exercise1.1", "Exercise1.2",
                                           "Workedexample1", "Workedexample2"))
          and "Exercise3.1" not in text, "Exercise/WE phải đánh tuần tự theo chương")
    numbers = []
    for word in ("QONE", "QTWO", "QTHREE"):
        row = find(recto, word, 190)[0]
        lead = row[2][0]
        numbers.append(lead["text"])
        check("d3-qnum", font(lead) == "Formata-Medium",
              f"số câu {word}: {font(lead)} (không mô phỏng Formata-Bold)")
    check("r-BR22", numbers == ["1", "2", "1"],
          f"số câu phải đặt lại theo Exercise: {numbers}")
    check("d3-we", "Workedexampple" not in text, "tiêu đề hộp bị lặp ký tự")
    # BR-25: từ khoá đậm COL25 ở thân và trong bảng
    for word in ("BODYKEY", "TABLEKEY"):
        chars = glyph_run(recto, word)
        check("r-BR25", chars and all(
            font(c) == "MinionPro-Bold" and cmyk_is(c, ref["colors_pct"]["COL25"])
            for c in chars), f"{word} phải đậm màu COL25")
    # RUL: nét ghi chú 0.5 magenta, viền bảng 0.5, ngăn ô ví dụ 3.0
    check("r-RUL", any(100 < w < 140 for w in strokes(recto, ref, "COL14")),
          "thiếu nét 0.5 COL14 dưới hộp Rewind")
    check("r-RUL", any(w > 200 for w in strokes(recto, ref, "COL08")),
          "thiếu viền bảng 0.5 màu chương")
    check("r-RUL", any(abs(o["width"] - 3.0) <= 0.02 and
                       cmyk_is(o, ref["colors_pct"]["COL27"])
                       for o in recto.rects), "thiếu nét ngăn ô 3.0")
    # BR-26: thân canh trái, không gạch nối
    body = lines(verso, 190)
    check("r-BR26", not any(t.endswith(("-", "\u2010")) for _, t, _ in body),
          "có dòng bị gạch nối")
    edges = {round(max(c["x1"] for c in cs)) for _, t, cs in body[1:]
             if len(t) > 30}
    check("r-BR26", len(edges) > 1, "các dòng bằng mép phải: không phải ragged")


def check_opener(pdf, check):
    page = pdf.pages[5]
    check("r-ARTFIG", not page.images,
          "hình giữ chỗ không được nhúng ảnh raster")
    title = [cs for _, text, cs in lines(page, 0, 200) if "Inthischapter" in text]
    check("r-K1", title and font(title[0][0]) == "Formata-Medium",
          "tiêu đề hộp In this chapter mặc định phải là Medium (ADR-07)")


def check_exam(ref, pdf, log, check):
    page = pdf.pages[6]
    rows = [(b, cs) for b, text, cs in lines(page, 80)
            if re.match(r"\dEXAMQ", text)]
    gaps = [round(b - a, 2) for (a, _), (b, _) in zip(rows, rows[1:])]
    check("d3-exam", len(gaps) == 3 and all(abs(g - 19.0) <= 0.05 for g in gaps),
          f"khoảng câu hỏi phải luôn 19.0, kể cả dòng có phân số: {gaps}")
    check("r-K12", rows and all(font(cs[0]) == "MinionPro-Bold"
                                for _, cs in rows),
          "số câu trang Exam phải là Minion Bold (khác bài tập)")
    white = [r for r in page.rects if cmyk_is(r, (0, 0, 0, 0))]
    check("d3-frac", len(white) == 1 and white[0]["width"] > 500,
          f"chỉ được có một hình trắng (bảng trang): {len(white)} "
          "— không chép lỗi che phân số")
    check("r-BR30", len(re.findall(r"without a\s*(?:\(igcse-endchapter\)\s*)?"
                                   r"source \(BR-30\)", log)) == 1,
          "câu đề thi thiếu nguồn phải cảnh báo đúng một lần")
    source = [cs for _, text, cs in lines(page, 80) if "Placeholdersource" in text]
    check("r-BR30", source and abs(max(c["x1"] for c in source[0]) - 575.5) <= 0.4,
          "dòng nguồn phải canh phải tại 575.5")


def check_toc_data(check):
    """BR-02, BR-03: cấu trúc 6 Unit, 24 chương, 108 mục, mục đặt lại theo chương."""
    data = (ROOT / "data" / "toc-data.tex").read_text(encoding="utf-8")
    data = "\n".join(re.split(r"(?<!\\)%", line)[0] for line in data.splitlines())
    units = [int(v) for v in re.findall(r"\\igcUnitBlock(?:\[[^\]]*\])?\{(\d)\}",
                                        data)]
    chapters = [int(v) for v in
                re.findall(r"\\igcChapLine(?:\[[^\]]*\])?\{(\d+)\}", data)]
    sections = re.findall(r"\\igcSecLine(?:\[[^\]]*\])?\{(\d+)\.(\d+)\}", data)
    check("r-BR02", units == list(range(1, 7)), f"Unit: {units}")
    check("r-BR02", chapters == list(range(1, 25)), f"chương: {chapters[:30]}")
    per = [[int(m) for c, m in sections if int(c) == n] for n in range(1, 25)]
    check("r-BR02", all(p == list(range(1, len(p) + 1)) for p in per),
          "số mục phải đặt lại theo chương")
    want = [7, 5, 6, 3, 6, 4, 3, 5, 3, 2, 4, 5, 5, 8, 8, 1, 3, 6, 5, 2, 7, 3, 5, 2]
    check("r-BR03", [len(p) for p in per] == want and sum(want) == 108,
          f"số mục mỗi chương: {[len(p) for p in per]}")


def check_toc_pages(pdf, check):
    found = [sorted(set(int(v) for v in re.findall(
        r"Unit(\d)", "".join(c["text"] for c in pdf.pages[n].chars
                             if is_unit_font(c))
        .replace(" ", "")))) for n in range(2)]
    check("r-BR06", found == [[1, 2, 3], [4, 5, 6]], f"Unit theo trang: {found}")
    text = "".join(pdf.pages[n].extract_text() or "" for n in range(3))
    check("r-BR01", "..." not in text and ". . ." not in text,
          "mục lục không được có đường chấm dẫn số trang")


def check_embedded_fonts(pdf_path, check):
    out = subprocess.run(["pdffonts", str(pdf_path)], capture_output=True,
                         text=True, errors="replace", check=True).stdout
    names = [line.split()[0].split("+")[-1] for line in out.splitlines()[2:]]
    stray = [n for n in names if not re.match(r"Dax|Formata|MinionPro|Times", n)]
    check("r-BR09", names and not stray, f"font ngoài bộ thiết kế: {stray}")


def check_constraints(log, check):
    """II.2 và II.3: gói bị cấm, hook, thứ tự nạp."""
    loaded = set(re.findall(r"^Package: (\S+)", log, re.M))
    banned = {"titlesec", "fancyhdr", "eso-pic", "multicol", "marginnote",
              "microtype", "parskip", "setspace", "caption", "float",
              "unicode-math", "hyperref"}
    check("arch", not banned & loaded, f"gói bị cấm: {banned & loaded}")
    for path in ROOT.glob("*.sty"):
        code = "\n".join(re.split(r"(?<!\\)%", l)[0]
                         for l in path.read_text(encoding="utf-8").splitlines())
        check("arch", "\\AtBeginDocument" not in code,
              f"{path.name}: dùng AtBeginDocument rải rác")
        check("arch", "\\marginpar{" not in code and
              "\\tableofcontents" not in code, f"{path.name}: lệnh bị cấm")
    order = re.findall(r"RequirePackage\{(igcse-[\w-]+)\}",
                       (ROOT / "igcsemath.cls").read_text(encoding="utf-8"))
    dag = ["tokens", "colors", "fonts", "geometry", "art", "pagestyles", "body",
           "lists", "sidenotes", "counters", "frontmatter", "headings", "boxes",
           "figures", "math", "questions", "boxes-we", "endchapter"]
    check("arch", order == ["igcse-" + n for n in dag], f"thứ tự nạp: {order}")


def audit_canon(ref, pdf_path, log, check):
    check_toc_data(check)
    check_constraints(log, check)
    with pdfplumber.open(pdf_path) as pdf:
        check("d3-pages", len(pdf.pages) == 7, f"{len(pdf.pages)} trang != 7")
        if len(pdf.pages) != 7:
            return
        check_toc(pdf, check)
        check_toc_pages(pdf, check)
        check_body(ref, pdf, check)
        check_opener(pdf, check)
        check_exam(ref, pdf, log, check)
    check_embedded_fonts(pdf_path, check)


# ============================ tiêu chí 4: truy vết ==========================
def plan_ids():
    """Mọi ID trong Phần I.1, khai triển các dải như 'CMP-04…10'."""
    text = sorted(PLAN.glob("plan_001*.md"))[0].read_text(encoding="utf-8")
    part = text[text.index("## I.1"):text.index("## I.2")]
    ids = []
    for line in part.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cell = line.split("|")[1].strip()
        if cell in ("ID",):
            continue
        ids += expand(cell)
    watch = part[part.index("### WL"):]
    row = re.search(r"^WL-(.*?) → ", watch, re.M).group(1)
    row = re.sub(r"\s*\([^)]*\)", "", row)
    ids += ["WL-" + v.strip() for v in row.split(",")]
    return list(dict.fromkeys(ids))


def expand(cell):
    """'CMP-13/14', 'COL-02…07', 'TYP-NUM, TYP-CHT', 'C-1…C-5, K-1…K-8'."""
    out, prefix = [], None
    for part in re.split(r",\s*", cell):
        part = part.strip()
        if "/" in part:
            first, *rest = part.split("/")
            prefix = first.rsplit("-", 1)[0]
            out += [first] + [f"{prefix}-{r}" for r in rest]
            continue
        m = re.fullmatch(r"(?:([A-Z]+)-)?(\d+)…(?:[A-Z]+-)?(\d+)", part)
        if m:
            prefix = m.group(1) or prefix
            width = len(m.group(2))
            out += [f"{prefix}-{n:0{width}d}"
                    for n in range(int(m.group(2)), int(m.group(3)) + 1)]
            continue
        if re.match(r"[A-Z]+-", part):
            prefix = part.split("-")[0]
            out.append(part)
        elif prefix:
            out.append(f"{prefix}-{part}")
    return out


def check_trace(ref, results, check):
    """Mỗi ID: danh sách nhóm audit (hoặc 'nhóm#khoá'), hay lý do không test."""
    table = {k: v for k, v in ref["trace"].items() if not k.startswith("_")}
    ids = plan_ids()
    for missing in sorted(set(ids) - set(table)):
        check("trace", False, f"ID chưa có phép kiểm: {missing}")
    for extra in sorted(set(table) - set(ids)):
        check("trace", False, f"ID không có trong kế hoạch: {extra}")
    waivers = ref["decisions"]["waivers"]
    state = {}
    for group, ok, detail in results:
        good = ok or detail in waivers.get(group, [])
        state[group] = state.get(group, True) and good
    keys = {"token": ref["tokens"], "typ": ref["typ_size_lead"],
            "color": ref["colors_pct"]}
    untested = []
    for name, value in table.items():
        if value.startswith("KHÔNG-TEST:"):
            untested.append(name)
            check("trace", len(value) > 25, f"{name}: thiếu lý do")
            continue
        for item in value.split():
            group, _, key = item.partition("#")
            check("trace", group in state, f"{name}: không có nhóm `{group}'")
            check("trace", state.get(group, False), f"{name}: nhóm {group} hỏng")
            if key:
                check("trace", key in keys.get(group, {}),
                      f"{name}: `{key}' không có trong bảng của {group}")
    print(f"  truy vết: {len(ids)} ID; có phép kiểm {len(ids) - len(untested)}; "
          f"không test được {len(untested)}: {', '.join(untested)}")
