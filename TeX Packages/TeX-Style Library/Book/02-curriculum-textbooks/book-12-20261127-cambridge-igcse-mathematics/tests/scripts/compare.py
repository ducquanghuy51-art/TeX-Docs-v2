#!/usr/bin/env python3
"""compare.py -- so ảnh sample-full.pdf với các PDF mẫu (110 dpi, theo vùng).

    python compare.py --fontpath D:/duong/dan/font/     # dựng rồi so
    python compare.py --pdf out/sample-full.pdf         # so PDF đã dựng sẵn
    python compare.py --pdf ... --update-baseline       # ghi lại mốc
    python compare.py --pdf ... --folio 11 14           # chỉ vài trang

Một điểm ảnh là "khác" khi, ở một kênh màu, nó nằm ngoài khoảng sáng/tối của
vùng 3x3 tương ứng bên kia quá TOLERANCE (chịu lệch ~1 px; xét cả hai chiều
nên bắt được cả nét thiếu lẫn nét thừa). Điểm khác được đếm theo ô CELL px.

Bản dựng không trùng mẫu từng điểm ảnh, nên kết quả đạt/không đạt là so với
MỐC (compare_baseline.json): ô nào khác NHIỀU HƠN mốc quá MARGIN điểm là hỏng.
Vì vậy đây là chốt CHỐNG THOÁI LUI, không chứng minh bản dựng giống mẫu; muốn
đánh giá độ giống, xem ảnh out/compare/*.png (mẫu | bản dựng | chỗ khác).
Mốc chỉ chứa toạ độ ô và số đếm, không chứa nội dung sách mẫu.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

TESTS = Path(__file__).resolve().parent
RAW = TESTS.parent.parent / "raw"
OUT = TESTS / "out"
BASELINE = TESTS / "compare_baseline.json"
DPI, TOLERANCE, CELL, MARGIN = 110, 48, 16, 4
PAGE_W, PAGE_H = 637.795, 799.37

# (PDF mẫu, [folio theo thứ tự trang]) -- đúng thứ tự trang của sample-full
SOURCES = [
    ("1.*.pdf", ["iii", "iv", "v"]),
    ("2.*.pdf", ["vi", "vii"]),
    ("3.*.pdf", ["viii"]),
    ("4.*page 1.pdf", ["1"]),
    ("5.*.pdf", [str(n) for n in range(2, 19)]),
    ("6.*.pdf", ["20"]),
    ("7.*.pdf", ["21"]),
    ("4.*page 2.pdf", ["22"]),
]

# Vùng LOẠI khỏi phép so, đơn vị bp (x0, y0, x1, y1), y từ mép trên.
# Hoạ tiết dựng lại theo ADR-03 chỉ tương đương thị giác, không so điểm ảnh.
HEADER = (0, 0, PAGE_W, 76)                     # chạy đầu trang: audit m2 lo
CORNERS = {"recto": (PAGE_W - 84, 742, PAGE_W, PAGE_H),
           "verso": (0, 742, 84, PAGE_H)}
TALL_HEADER = {"iii", "vi", "viii", "1", "22"}  # trang mở đầu: giữ để so
NO_HEADER_CUT = TALL_HEADER | {"7", "21"}       # p.7 có sàng số ở đầu trang
PICTURES = {                                    # ảnh chụp / tranh: ô giữ chỗ
    "1": [(284.0, 251.5, 524.0, 604.0)],
    "13": [(204.0, 97.0, 400.5, 229.0), (424.5, 97.0, 512.5, 229.0)],
    "22": [(199.0, 251.5, 589.0, 582.0)],
}


def exclusions(folio):
    boxes = list(PICTURES.get(folio, []))
    if folio not in NO_HEADER_CUT:
        boxes.append(HEADER)
    if folio == "7":
        boxes.append((0, 0, PAGE_W, 62))
    if folio != "21":  # trang Exam không có hoạ tiết góc
        recto = folio in ("iii", "v", "vii") or (folio.isdigit()
                                                 and int(folio) % 2 == 1)
        boxes.append(CORNERS["recto" if recto else "verso"])
    return boxes


def pages():
    """[(folio, tệp mẫu, trang trong tệp, trang trong sample-full)]."""
    out, ours = [], 0
    for pattern, folios in SOURCES:
        found = sorted(RAW.glob(pattern))
        for index, folio in enumerate(folios, 1):
            ours += 1
            out.append((folio, found[0] if found else None, index, ours))
    return out


def render(pdf, page, stem):
    subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(page), "-l",
                    str(page), "-singlefile", "-png", str(pdf), str(stem)],
                   check=True)
    path = Path(str(stem) + ".png")
    image = Image.open(path).convert("RGB")
    image.load()
    path.unlink()
    return image


def one_way(a, b):
    """Điểm của a không giải thích được bằng vùng 3x3 của b (mọi kênh)."""
    worst = Image.new("L", a.size, 0)
    for ca, cb in zip(a.split(), b.split()):
        above = ImageChops.subtract(ca, cb.filter(ImageFilter.MaxFilter(3)))
        below = ImageChops.subtract(cb.filter(ImageFilter.MinFilter(3)), ca)
        worst = ImageChops.lighter(worst, ImageChops.lighter(above, below))
    return worst.point(lambda v: 255 if v > TOLERANCE else 0)


def difference(sample, ours, folio):
    if ours.size != sample.size:  # khổ lệch quá 1 px là lỗi khổ giấy
        if max(abs(a - b) for a, b in zip(ours.size, sample.size)) > 1:
            raise SystemExit(f"p.{folio}: khổ trang khác mẫu "
                             f"{ours.size} != {sample.size}")
        ours = ours.crop((0, 0) + sample.size)
    mask = ImageChops.lighter(one_way(sample, ours), one_way(ours, sample))
    draw = ImageDraw.Draw(mask)
    scale = DPI / 72
    for box in exclusions(folio):
        draw.rectangle([round(v * scale) for v in box], fill=0)
    return ours, mask


def cell_counts(mask):
    """{"cột,hàng": số điểm khác} cho các ô có khác biệt."""
    out = {}
    box = mask.getbbox()
    if not box:
        return out
    for row in range(box[1] // CELL, (box[3] - 1) // CELL + 1):
        for column in range(box[0] // CELL, (box[2] - 1) // CELL + 1):
            tile = mask.crop((column * CELL, row * CELL,
                              (column + 1) * CELL, (row + 1) * CELL))
            count = tile.histogram()[255]
            if count:
                out[f"{column},{row}"] = count
    return out


def clusters(cells):
    """Gộp các ô kề nhau (kể cả chéo) -> [(tổng, hộp bp, [ô])]."""
    left = {tuple(map(int, k.split(","))): v for k, v in cells.items()}
    found = []
    while left:
        key, total = left.popitem()
        stack, members = [key], [key]
        while stack:
            x, y = stack.pop()
            for near in [(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]:
                if near in left:
                    total += left.pop(near)
                    stack.append(near)
                    members.append(near)
        xs, ys = [m[0] for m in members], [m[1] for m in members]
        unit = CELL * 72 / DPI
        box = (min(xs) * unit, min(ys) * unit,
               (max(xs) + 1) * unit, (max(ys) + 1) * unit)
        found.append((total, box, members))
    return sorted(found, reverse=True)


def sheet(sample, ours, mask, folio, worse, path):
    """Ảnh ba phần: mẫu | bản dựng | điểm khác (đỏ) + ô thoái lui (khung)."""
    faded = Image.blend(ours, Image.new("RGB", ours.size, "white"), 0.7)
    faded.paste((220, 0, 0), (0, 0), mask)
    draw = ImageDraw.Draw(faded)
    scale = DPI / 72
    for box in exclusions(folio):
        draw.rectangle([round(v * scale) for v in box], outline=(160, 160, 160))
    for _, box, _ in worse:
        draw.rectangle([round(v * scale) for v in box], outline=(0, 90, 255),
                       width=3)
    width, height = sample.size
    out = Image.new("RGB", (width * 3 + 16, height), (200, 0, 0))
    for index, image in enumerate((sample, ours, faded)):
        out.paste(image, (index * (width + 8), 0))
    out.save(path)


def build_pdf(fontpath):
    """Sinh asset, fixture rồi dựng sample-full.pdf."""
    import audit  # dùng lại cách biên dịch của bộ audit
    for script in sorted(TESTS.glob("gen_m*_fixture.py")) + [
            TESTS.parent / "assets" / "gen_header.py",
            TESTS.parent / "assets" / "gen_corner.py"]:
        subprocess.run([sys.executable, str(script)], check=True)
    _, pdf = audit.compile_tex("sample-full.tex",
                               fontpath.replace("\\", "/").rstrip("/") + "/")
    if any(not ok for _, ok, _ in audit.results):
        raise SystemExit("sample-full.tex biên dịch lỗi")
    return pdf


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = ap.add_mutually_exclusive_group(required=True)
    source.add_argument("--fontpath", help="thư mục font: dựng rồi so")
    source.add_argument("--pdf", help="sample-full.pdf đã dựng")
    ap.add_argument("--folio", nargs="*", help="chỉ so các folio này")
    ap.add_argument("--out", default=str(OUT / "compare"))
    ap.add_argument("--update-baseline", action="store_true")
    args = ap.parse_args()

    todo = pages()
    if any(sample is None for _, sample, _, _ in todo):
        print(f"thiếu PDF mẫu trong {RAW}: không so được")
        sys.exit(2)
    pdf = Path(args.pdf) if args.pdf else build_pdf(args.fontpath)
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True,
                          text=True, errors="replace", check=True).stdout
    count = int(next(l for l in info.splitlines()
                     if l.startswith("Pages:")).split()[1])
    if count != len(todo):
        print(f"{pdf.name}: {count} trang, cần {len(todo)} -- thứ tự trang "
              "không khớp nên không so")
        sys.exit(1)
    if args.folio:
        unknown = set(args.folio) - {t[0] for t in todo}
        if unknown:
            ap.error(f"không có folio: {sorted(unknown)}")
        todo = [t for t in todo if t[0] in args.folio]

    base = (json.loads(BASELINE.read_text(encoding="utf-8"))
            if BASELINE.exists() else {"pages": {}})
    settings = {"dpi": DPI, "tolerance": TOLERANCE, "cell": CELL}
    if base["pages"] and base.get("settings") != settings:
        if not args.update_baseline or args.folio:
            print("mốc được ghi với thông số khác: chạy lại --update-baseline "
                  "cho mọi trang")
            sys.exit(1)
        base = {"pages": {}}  # số đếm cũ không còn so được
    target = Path(args.out)
    target.mkdir(parents=True, exist_ok=True)
    failed, report = [], []
    for folio, sample_pdf, sample_page, our_page in todo:
        sample = render(sample_pdf, sample_page, target / "_s")
        ours, mask = difference(sample, render(pdf, our_page, target / "_o"),
                                folio)
        cells = cell_counts(mask)
        total = sum(cells.values())
        old = base["pages"].get(folio)
        worse = []
        if old is not None and not args.update_baseline:
            grown = {k: v - old.get(k, 0) for k, v in cells.items()
                     if v - old.get(k, 0) > MARGIN}
            worse = clusters(grown)
        name = f"{our_page:02d}-p{folio}.png"
        sheet(sample, ours, mask, folio, worse, target / name)
        if args.update_baseline:
            base["pages"][folio] = cells
            state = "ghi mốc"
        elif old is None:
            state = "CHƯA CÓ MỐC"
            failed.append(folio)
        elif worse:
            state = f"HỎNG ({len(worse)} vùng)"
            failed.append(folio)
        else:
            better = sum(max(0, v - cells.get(k, 0)) for k, v in old.items())
            state = "đạt" + (f" (tốt hơn mốc {better} điểm)" if better > 50
                             else "")
        line = f"p.{folio:<5} khác {total:6d} điểm  {state}"
        report.append(line)
        print(line)
        for extra, box, _ in worse[:6]:
            text = ("        +%d điểm tại x %.0f–%.0f, y %.0f–%.0f bp"
                    % (extra, box[0], box[2], box[1], box[3]))
            report.append(text)
            print(text)
    (target / "report.txt").write_text("\n".join(report) + "\n",
                                       encoding="utf-8")
    if args.update_baseline:
        base["settings"] = settings
        rows = ",\n".join(
            '    "%s": %s' % (k, json.dumps(v, separators=(",", ":")))
            for k, v in base["pages"].items())
        BASELINE.write_text(
            '{\n  "settings": %s,\n  "pages": {\n%s\n  }\n}\n'
            % (json.dumps(settings), rows), encoding="utf-8", newline="\n")
        print(f"đã ghi mốc: {BASELINE.name}")
    print(f"ảnh so: {target}")
    if failed:
        print("KHÔNG ĐẠT: p." + ", p.".join(failed))
        sys.exit(1)


if __name__ == "__main__":
    main()
