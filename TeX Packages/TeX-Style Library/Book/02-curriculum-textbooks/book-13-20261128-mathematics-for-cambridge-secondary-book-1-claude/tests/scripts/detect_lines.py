"""So trang dựng với trang gốc bằng cách tự dò các đoạn chữ trên trang GỐC (mốc M6).

Một đoạn là cụm mực tối liền nhau theo hàng ngang trong một cột. Khung, kẻ bảng và các mảng lớn
bị loại trước khi dò. Mỗi đoạn được đo trên trang gốc và trên bản dựng bằng cùng một cửa sổ
(compare_lines.measure_segment): A3 baseline, A4 mép trái, bề rộng A5 (chữ đen) hoặc A6 (chữ màu
và các vùng khai là dùng phông thay thế). Chiều ngược lại cũng được kiểm: bản dựng không được có
mực ở nơi trang gốc không có.

Nhãn của đoạn chỉ là toạ độ, không chứa chữ của sách.
Vùng che và vùng A6 khai trong tests/fixtures/geometry.json, từng trang:
  "masks":      [{"box": [x0, y0, x1, y1], "reason": "...", "until": "M.."}]
  "a6_regions": [{"box": [x0, y0, x1, y1], "reason": "..."}]
  "position_only": [{"box": [x0, y0, x1, y1], "reason": "..."}]   (chỉ chấm A3, A4)
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import numpy as np
import pymupdf
from scipy import ndimage

import build_cases
import compare_lines as cl
import compare_pages
import measure_probes as mp

TARGETS = (33, 15, 9)
BODY = (60, 94, 1050, 1405)          # vùng thân được dò: x0, y0, x1, y1
# Mực: tối hơn NỀN TẠI CHỖ ít nhất INK_STEP mức. So với nền tại chỗ để bắt được cả nét rất
# mảnh và nhạt (dấu âm viết cao) trên nền trắng, nền xám lẫn ô bảng màu.
INK_STEP, LOCAL = 32, 9
# Ngưỡng tương phản (tổng ba kênh) dùng khi đo đoạn, chung cho gốc và bản dựng.
CONTRAST = 110
MAX_GLYPH = (70, 34)                 # thành phần rộng hoặc cao hơn là khung, kẻ, hình
WORD_GAP = 12                       # khe ngang lớn nhất giữa hai thành phần của cùng một đoạn
MIN_SEGMENT = (6, 9)                 # đoạn nhỏ hơn (chấm lẻ, nhiễu) không đo
PAD_X, PAD_Y = 6, 4
MAX_LINE = 36
LOOSE_PAD = 11                      # nhỏ hơn WORD_GAP: không chạm đoạn bên cạnh
FOLIO = {1: (1020, 1350, 1104, 1425), 0: (0, 1350, 84, 1425)}   # theo chẵn lẻ của số trang


def source_path(number: int):
    return mp.PROJECT / "raw" / "calibration" / f"calib-page-{number}.tex"


def ink_mask(image: np.ndarray, masks) -> np.ndarray:
    luma = image.astype(np.float32) @ np.array((0.299, 0.587, 0.114), dtype=np.float32)
    ink = ndimage.grey_closing(luma, size=(LOCAL, LOCAL)) - luma > INK_STEP
    keep = np.zeros_like(ink)
    x0, y0, x1, y1 = BODY
    keep[y0:y1, x0:x1] = True
    for mx0, my0, mx1, my1 in masks:
        keep[my0:my1, mx0:mx1] = False
    return ink & keep


def glyphs(ink: np.ndarray) -> list[tuple[int, int, int, int]]:
    labels, _ = ndimage.label(ink, structure=np.ones((3, 3)))
    out = []
    for rows, cols in ndimage.find_objects(labels):
        if cols.stop - cols.start <= MAX_GLYPH[0] and rows.stop - rows.start <= MAX_GLYPH[1]:
            out.append((cols.start, rows.start, cols.stop, rows.stop))
    return out


def join(boxes) -> list[tuple[int, int, int, int]]:
    """Ghép thành phần chữ thành đoạn: chồng nhau theo chiều đứng ít nhất nửa chiều cao của
    thành phần thấp hơn, và cách nhau theo chiều ngang không quá WORD_GAP. Thành phần thấp
    (< 8: dấu bằng, dấu trừ, dấu chấm) nằm lọt trong chiều đứng của đoạn thì được gắn vào đoạn;
    lặp đến khi không còn gì đổi, vì mỗi lần gắn có thể nối được hai đoạn lại với nhau."""
    def union(a, b):
        return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]

    def touching(a, b):
        gap = max(a[0], b[0]) - min(a[2], b[2])
        if gap > WORD_GAP:
            return False
        low, high = sorted((a, b), key=lambda box: box[3] - box[1])
        if low[3] - low[1] < 8:
            return high[3] - high[1] >= 8 and low[1] >= high[1] - 4 and low[3] <= high[3] + 2
        return min(a[3], b[3]) - max(a[1], b[1]) >= 0.5 * (low[3] - low[1])

    items = sorted((list(b) for b in boxes), key=lambda b: (b[0], b[1]))
    changed = True
    while changed:
        changed = False
        merged: list[list[int]] = []
        for item in items:
            for i, other in enumerate(merged):
                if touching(item, other):
                    merged[i] = union(other, item)
                    changed = True
                    break
            else:
                merged.append(item)
        items = sorted(merged, key=lambda b: (b[0], b[1]))
    return sorted((tuple(l) for l in items
                   if l[2] - l[0] >= MIN_SEGMENT[0] and l[3] - l[1] >= MIN_SEGMENT[1]),
                  key=lambda l: (l[1], l[0]))


def detect(image: np.ndarray, masks) -> list[tuple[int, int, int, int]]:
    return join(glyphs(ink_mask(image, masks)))


def inside(box, region) -> bool:
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    return region[0] <= cx < region[2] and region[1] <= cy < region[3]


def page_masks(number: int, page: dict) -> list:
    return [m["box"] for m in page.get("masks", [])] + [FOLIO[number % 2]]


def segments_of(number: int, image: np.ndarray, page: dict, widths: bool = True) -> list[dict]:
    """widths=False cho mốc không chấm bề rộng (M7: chỉ A3, A4); cửa sổ nới rộng hơn, vì chênh
    lệch bề rộng ở đó không phải lỗi, miễn không chạm đoạn bên cạnh."""
    masks = page_masks(number, page)
    regions = [r["box"] for r in page.get("a6_regions", [])]
    middle = 543 if number % 2 else 560
    out = []
    for slot, box in enumerate(detect(image, masks)):
        x0, y0, x1, y1 = box
        pixels = image[y0:y1, x0:x1].reshape(-1, 3).astype(int)
        luma = pixels @ np.array((299, 587, 114)) / 1000
        dark = pixels[luma <= np.percentile(luma, 10)]
        coloured = len(dark) > 0 and float(np.median(dark.max(axis=1) - dark.min(axis=1))) > 60
        metric = "A6" if coloured or any(inside(box, r) for r in regions) else "A5"
        # Thành phần thuộc mốc không chấm bề rộng (bóng thoại, M7): chỉ chấm A3, A4.
        position_only = any(inside(box, r["box"]) for r in page.get("position_only", []))
        # Cửa sổ phải đủ rộng để chứa sai số bề rộng được phép; hẹp hơn thì đoạn dài lệch
        # trong ngưỡng lại bị báo "không đo được".
        pad = max(PAD_X, int(np.ceil(mp.WIDTH_TOL[metric] * (x1 - x0))) + 2)
        if not widths or position_only:
            pad = max(pad, LOOSE_PAD)
        out.append({"page": number, "column": 1 if x0 < middle else 2, "slot": slot, "segment": "run",
                    # đoạn tự dò: chỉ vài chữ nên baseline đo theo đáy mực, bề rộng đo theo mép mực
                    "own_ink": True, "bottom": True, "contrast": CONTRAST,
                    "label": f"x{x0}-{x1} y{y0}-{y1}", "width": metric if widths and not position_only else None, "box": box,
                    "window": (max(x0 - pad, 0), y0 - PAD_Y, min(x1 + pad, mp.PAGE_W), y1 + PAD_Y)})
    return out


def measurable(segments, refs):
    """Tách các đoạn đo được trên trang gốc. Đoạn không đo được (cửa sổ chạm mực của đoạn bên)
    được đếm và báo riêng; chúng không bao giờ được tính là đạt."""
    good, bad = [], []
    for segment in segments:
        # Cao hơn một dòng chữ: hai dòng chạm nhau trên ảnh gốc bị gộp, không đo được đúng.
        if segment["box"][3] - segment["box"][1] > MAX_LINE:
            bad.append(segment)
            continue
        try:
            cl.measure_segment(refs[segment["page"]], segment)
            good.append(segment)
        except mp.MeasureError:
            bad.append(segment)
    return good, bad


def extra_ink(number: int, original: np.ndarray, built: np.ndarray, page: dict) -> list:
    """Đoạn của bản dựng mà quanh đó (±3 px) trang gốc không có mực."""
    masks = page_masks(number, page)
    near = ndimage.binary_dilation(ink_mask(original, masks), iterations=3)
    mine = ink_mask(built, masks)
    out = []
    for x0, y0, x1, y1 in detect(built, masks):
        part = mine[y0:y1, x0:x1]
        covered = float((part & near[y0:y1, x0:x1]).sum()) / max(int(part.sum()), 1)
        if covered < 0.5:
            out.append((x0, y0, x1, y1))
    return out


def compare_page(number: int, fixture: dict, check, widths: bool = True) -> None:
    print(f"  -- tr.{number}")
    page = fixture["pages"][str(number)]
    source = source_path(number)
    try:
        pdf, log = cl.compile_calibration(source, source.read_text(encoding="utf-8"))
    except build_cases.BuildError as error:
        check(f"tr.{number}: biên dịch nguồn hiệu chỉnh", False, str(error))
        return
    noisy = build_cases.dirty_lines(log)
    check(f"tr.{number}: biên dịch sạch nguồn hiệu chỉnh", not noisy, "; ".join(noisy[:4]))
    out = mp.OUT_DIR / "chapter" / f"p{number:03d}"
    code = compare_pages.main(["--out", str(out), "candidate", str(pdf), "--pages", str(number)])
    check(f"tr.{number}: mọi điểm đo của fixture", code == mp.EXIT_PASS, f"mã {code}")
    with pymupdf.open(pdf) as doc:
        check(f"tr.{number}: nguồn hiệu chỉnh ra đúng một trang", len(doc) == 1, str(len(doc)))
        built = {number: mp.render_pdf_page(doc, 0)}
    refs = {number: mp.decode_image(mp.REF_DIR / f"p{number:03d}.png")}
    for mask in page.get("masks", []):
        print(f"      che {mask['box']} đến {mask['until']}: {mask['reason']}")
    segments, unmeasured = measurable(segments_of(number, refs[number], page, widths), refs)
    # Ngưỡng chặn trên cho số đoạn không đo được, để không âm thầm bỏ sót cả mảng trang.
    total = len(segments) + len(unmeasured)
    check(f"tr.{number}: đo được ít nhất 95% số đoạn dò thấy ({len(segments)}/{total})",
          total > 0 and len(segments) >= 0.95 * total,
          "; ".join(s["label"] for s in unmeasured[:12]))
    for segment in unmeasured:
        print(f"      KHÔNG ĐO {segment['label']}")
    cl.check_comparator(segments, refs, check)
    cl.judge_rows(cl.compare(segments, refs, built), exceptions_file_for(number), out / "lines.json", check)
    extra = extra_ink(number, refs[number], built[number], page)
    check(f"tr.{number}: bản dựng không có mực ở nơi trang gốc để trống", not extra, str(extra[:8]))


def exceptions_file_for(number: int):
    """Mỗi trang một tệp, để ngoại lệ của trang này không bị coi là lỗi thời khi chấm trang khác."""
    return mp.PROJECT / "tests" / "fixtures" / f"chapter-p{number}-exceptions.json"


def run_targets(check, targets=TARGETS, widths: bool = True) -> bool:
    """Trả về False nếu không có gì để so (thiếu tài liệu gốc hoặc chưa có nguồn nào)."""
    print("B. Trang đích so với trang gốc")
    have = [n for n in targets if source_path(n).is_file()]
    if not mp.RAW_PDF.is_file() or not have:
        print("B. BỎ QUA: thiếu tài liệu gốc hoặc raw/calibration/calib-page-<số>.tex.")
        return False
    fixture = mp.load_fixture()
    for number in targets:
        if number in have:
            compare_page(number, fixture, check, widths)
        else:
            check(f"tr.{number}: có nguồn hiệu chỉnh", False, str(source_path(number)))
    print(f"  Ảnh chồng và ảnh lệch (A8, cần người duyệt): {mp.OUT_DIR / 'chapter'}")
    return True


if __name__ == "__main__":
    # Chạy riêng cho một hoặc vài trang khi hiệu chỉnh: python detect_lines.py 33
    sys.stdout.reconfigure(encoding="utf-8")
    failures: list[str] = []

    def report(name, condition, detail=""):
        print(f"  [{'ok' if condition else 'HỎNG'}] {name}" + (f": {detail}" if detail else ""))
        if not condition:
            failures.append(name)

    numbers = tuple(int(a) for a in sys.argv[1:]) or TARGETS
    ran = run_targets(report, numbers, widths=not set(numbers) <= {19, 23, 24, 28, 8, 32, 34, 35, 36, 7, 37, 49})
    sys.exit(mp.EXIT_FAIL if failures else mp.EXIT_PASS if ran else mp.EXIT_SKIP)
