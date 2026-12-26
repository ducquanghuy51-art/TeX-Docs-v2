#!/usr/bin/env python3
"""audit_pages.py -- kiểm Milestone 2 (được audit.py gọi): trang, header/footer, asset."""
import subprocess

import pdfplumber
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTFigure
from PIL import Image

# điểm lấy mẫu ADR-03: (x, y) bp từ góc trên-trái trang; tránh vùng chữ của mẫu
POINTS_H1 = [(32, 14), (190, 20), (320, 14), (480, 105), (606, 14)]
POINTS_H2 = [(32, 12), (190, 16), (320, 12), (320, 34), (606, 12)]
ROMAN = {"iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7, "viii": 8}


def render(pdf, page, stem):
    stem.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", "72", "-f", str(page), "-l", str(page),
                    "-singlefile", "-png", str(pdf), str(stem)], check=True)
    return Image.open(str(stem) + ".png").convert("RGB")


def patch(im, x, y, rx=12, ry=6):
    """Trung vị một ô 25x13 bp (đủ rộng để nét lưới không chi phối)."""
    px = [im.getpixel((i, j))
          for i in range(max(0, x - rx), min(im.width, x + rx + 1))
          for j in range(max(0, y - ry), min(im.height, y + ry + 1))]
    return [sorted(p[c] for p in px)[len(px) // 2] for c in range(3)]


def lab(rgb):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    xyz = ((0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047,
           0.2126 * r + 0.7152 * g + 0.0722 * b,
           (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883)
    fx, fy, fz = (t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116 for t in xyz)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def delta_e(a, b):
    return sum((p - q) ** 2 for p, q in zip(lab(a), lab(b))) ** 0.5


def figures(pdf_path):
    """Khung bao các form XObject (asset) trên từng trang, toạ độ từ mép trên."""
    pages = []
    for layout in extract_pages(str(pdf_path)):
        boxes = []
        for item in layout:
            if isinstance(item, LTFigure):
                x0, y0, x1, y1 = item.bbox
                boxes.append((min(x0, x1), layout.height - max(y0, y1),
                              max(x0, x1), layout.height - min(y0, y1)))
        pages.append(boxes)
    return pages


def words(page, base, tol=0.1):
    """Ký tự (bỏ khoảng trắng) nằm trên một baseline."""
    cs = [c for c in page.chars
          if abs(page.height - c["matrix"][5] - base) <= tol and c["text"].strip()]
    return sorted(cs, key=lambda c: c["x0"])


def text_of(chars):
    return "".join(c["text"] for c in chars)


def same_hue(colour, base):
    """colour có phải là một tint của base không (CMYK)."""
    peak = max(range(4), key=lambda i: base[i])
    t = colour[peak] / base[peak]
    return all(abs(c - b * t) < 0.006 for c, b in zip(colour, base))


def is_recto(folio):
    return (int(folio) if folio.isdigit() else ROMAN[folio]) % 2 == 1


def expected_art(geo, style, side):
    art, out = geo["art"], []
    if style == "chapter":
        out.append(("H1", art["H1"][side]))
    if style == "front":
        out.append(("H2f", art["H2f"][side]))
        if side == "R":
            out.append(("HL", art["HL"]))
    if style == "body":
        out.append(("H2b", art["H2b"][side]))
    if style != "exam":
        out.append(("C", art["C"][side]))
    return out


def audit(ref, pdf_path, outdir, check):
    spec, tol = ref["m2"], ref["tolerance"]["exact"]
    geo = spec["geometry"]
    colours = {k: [v / 100 for v in vals] for k, vals in ref["colors_pct"].items()}

    def near(group, what, got, want):
        check(group, abs(got - want) <= tol, f"{what}: {got:.3f} != {want}")

    figs = figures(pdf_path)
    with pdfplumber.open(pdf_path) as pdf:
        check("m2-page", len(pdf.pages) == len(spec["pages"]),
              f"{len(pdf.pages)} trang != {len(spec['pages'])}")
        for no, (page, want) in enumerate(zip(pdf.pages, spec["pages"]), 1):
            folio, style, tone, corner, label, head = want
            tag = f"p{no}({folio})"
            side = "R" if is_recto(folio) else "V"
            near("m2-page", f"{tag} rộng", page.width, geo["page"][0])
            near("m2-page", f"{tag} cao", page.height, geo["page"][1])
            # chữ mốc: cột chính + baseline đầu
            body = words(page, geo["first_base"])
            check("m2-grid", text_of(body) == "BODYPROBE", f"{tag} chữ mốc: {text_of(body)!r}")
            if body:
                near("m2-grid", f"{tag} x cột chính", body[0]["x0"], geo["main_x"][side])
            # folio + nhãn
            foot = geo["foot"][side]
            num = words(page, foot["folio_base"])
            check("m2-foot", text_of(num) == folio, f"{tag} folio: {text_of(num)!r}")
            lab_chars = words(page, foot["label_base"])
            check("m2-foot", text_of(lab_chars) == label.replace(" ", ""),
                  f"{tag} nhãn: {text_of(lab_chars)!r}")
            if num and lab_chars:
                edge, pick = ("x1", -1) if side == "R" else ("x0", 0)
                near("m2-foot", f"{tag} folio {edge}", num[pick][edge], foot["folio_x"])
                near("m2-foot", f"{tag} nhãn {edge}", lab_chars[pick][edge], foot["label_x"])
            # kẻ chân trang
            rules = [o for o in page.rects + page.lines
                     if o["x1"] - o["x0"] > 400 and abs(o["top"] - geo["rule_y"]) < 1]
            count = 0 if style == "exam" else 1
            check("m2-rule", len(rules) == count, f"{tag} {len(rules)} rule, cần {count}")
            if count and len(rules) == 1:
                r = rules[0]
                if r["height"] > 0:
                    mid, thick = (r["top"] + r["bottom"]) / 2, r["height"]
                    col = r["non_stroking_color"]
                else:
                    mid, thick, col = r["top"], r["linewidth"], r["stroking_color"]
                x0, x1 = geo["rule_x"][side]
                near("m2-rule", f"{tag} rule x0", r["x0"], x0)
                near("m2-rule", f"{tag} rule x1", r["x1"], x1)
                near("m2-rule", f"{tag} rule y", mid, geo["rule_y"])
                near("m2-rule", f"{tag} rule dày", thick, geo["rule_w"])
                check("m2-rule", all(abs(a - b) < 0.0005 for a, b in zip(col, colours[corner])),
                      f"{tag} màu rule {col} != {corner}")
            # running header
            rh = words(page, geo["runhead_base"])
            check("m2-head", text_of(rh) == head.replace(" ", ""), f"{tag} running: {text_of(rh)!r}")
            if rh and head:
                if side == "R":
                    near("m2-head", f"{tag} running x1", rh[-1]["x1"], geo["runhead_x"]["R"])
                else:
                    near("m2-head", f"{tag} running x0", rh[0]["x0"], geo["runhead_x"]["V"])
                    if len(head.split()[0]) == 1:
                        near("m2-head", f"{tag} running chữ", rh[1]["x0"], geo["runhead_title_x"])
            # asset: đúng số lượng, đúng khung
            expect = expected_art(geo, style, side)
            got = figs[no - 1]
            check("m2-art", len(got) == len(expect), f"{tag} {len(got)} asset, cần {len(expect)}")
            for name, box in expect:
                best = min(got, key=lambda g: sum(abs(a - b) for a, b in zip(g, box)),
                           default=None)
                ok = best and all(abs(a - b) <= tol for a, b in zip(best, box))
                check("m2-art", ok,
                      f"{tag} {name}: {best and [round(v, 2) for v in best]} != {box}")
            # tông màu: nét đậm nhất của lưới phải là tint của màu gốc
            zones = [] if style == "exam" else [("góc", corner, (757, 801))]
            if tone:
                zones.append(("header", tone, (0, 140)))
            for part, cname, (top_y, bottom_y) in zones:
                strokes = [ln["stroking_color"] for ln in page.lines
                           if top_y <= ln["top"] <= bottom_y and ln["x1"] - ln["x0"] < 100
                           and ln["stroking_color"] and len(ln["stroking_color"]) == 4]
                top = max(strokes, key=sum, default=None)
                check("m2-tone", top and same_hue(top, colours[cname]),
                      f"{tag} {part}: {top} không phải tint của {cname}")
    # BR-05: ART-C đậm ở mép NGOÀI, nhạt dần vào trong (khung đúng chưa đủ để
    # biết ảnh đã lật gương); so độ sáng ở dải đáy, nơi không có chữ
    for no, want in enumerate(spec["pages"], 1):
        folio, style = want[0], want[1]
        if style == "exam":
            continue
        im = render(pdf_path, no, outdir / "mirror")
        x0, _, x1, _ = geo["art"]["C"]["R" if is_recto(folio) else "V"]
        left = sum(patch(im, int(x0) + 10, 793, 7, 4))
        right = sum(patch(im, int(x1) - 10, 793, 7, 4))
        outer, inner = (right, left) if is_recto(folio) else (left, right)
        check("m2-mirror", inner - outer > 30,
              f"p{no}({folio}): mép ngoài {outer}, mép trong {inner}")
    # ADR-03: sai khác tông tại 5 điểm so với giá trị đo từ mẫu
    for name, target in spec["tones"].items():
        im = render(pdf_path, target["page"], outdir / ("tone-" + name))
        values = [delta_e(patch(im, *p), rgb)
                  for p, rgb in zip(target["points"], target["rgb"])]
        print(f"  ΔE {name:12} " + " ".join(f"{v:4.1f}" for v in values))
        check("m2-dE", max(values) <= ref["tolerance"]["delta_e"],
              f"{name}: ΔE max {max(values):.1f}")
