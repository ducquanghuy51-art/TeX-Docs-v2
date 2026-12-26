"""Lap bao cao sai lech TUNG TRANG tu so lieu cua cac script so (reportlog).

Dung:  python report.py <ten engine> [tep .md]     (chay SAU run_checks.py)

Sai lech tinh bang px tren anh trang rong 1569 px, ban dung tru ban goc.
"""
import json
import math
import pathlib
import re
import sys

from reportlog import DIR

SCRIPTS = {"compare": "lưới", "compare_headers": "header", "compare_rhythm": "nhịp",
           "compare_margin": "lề, chú thích", "compare_boxes": "hộp",
           "compare_math": "toán", "compare_floats": "bảng, hình",
           "compare_openers": "trang mở", "compare_toc": "mục lục",
           "compare_exam": "câu hỏi thi", "compare_back": "phần cuối sách"}
ROMAN = {1: "i", 2: "ii", 3: "iii", 4: "iv", 5: "v", 6: "vi", 7: "vii", 8: "viii",
         9: "ix"}
# 64 trang PDF cua sach goc nam trong 11 tep mau da phan tich (Phan 1-7); lay bang
# cach doi chieu MD5 anh trang cua tung tep mau voi sach day du.
ANALYSED = [*range(4, 9), *range(10, 30), *range(118, 129), *range(557, 561),
            *range(570, 573), *range(574, 595)]


def printed(pdf):
    return ROMAN.get(pdf, str(pdf - 9))


def is_width(label):
    """Be rong / chieu cao CHU: phu thuoc font thay the, tach rieng."""
    low = label.lower()
    return any(k in low for k in ("be rong", "rong muc", "nhan cao", "chu so cao"))


def load():
    rows, missing = [], []
    for script in SCRIPTS:
        f = DIR / f"{script}.jsonl"
        if not f.exists():
            missing.append(script)
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            r["script"] = script
            rows.append(r)
    return rows, missing


def split_skip(rows):
    """Tach phep do co chu y khong thuc hien: khong tinh vao so phep so."""
    return ([r for r in rows if not r.get("skip")], [r for r in rows if r.get("skip")])


def is_px(label):
    """Phep dem va phep do do dam khong phai sai lech px."""
    return not re.search(r"so (dong|rule|nhan|o bullet|vach)|do dam", label.lower())


def stats(rs):
    pos = [abs(r["dev"]) for r in rs
           if r["dev"] is not None and not r["exc"] and r["ok"] and not is_width(r["label"])
           and is_px(r["label"])]
    wid = [abs(r["dev"]) for r in rs
           if r["dev"] is not None and not r["exc"] and r["ok"] and is_width(r["label"])]
    iou = [r["iou"] for r in rs if "iou" in r and not r["exc"]]
    pos.sort()
    return dict(n=len(rs), fail=sum(1 for r in rs if not r["ok"] and not r["exc"]),
                exc=sum(1 for r in rs if r["exc"]),
                median=pos[len(pos) // 2] if pos else None,
                p95=pos[math.ceil(0.95 * len(pos)) - 1] if pos else None,
                mx=pos[-1] if pos else None, wid=max(wid) if wid else None,
                iou=min(iou) if iou else None)


def fmt(v, d=1):
    return "–" if v is None else f"{v:.{d}f}".replace(".", ",")


def main():
    engine = sys.argv[1] if len(sys.argv) > 1 else "?"
    rows, missing = load()
    rows, skips = split_skip(rows)
    by_page = {}
    for r in rows:
        by_page.setdefault(r["pdf"], []).append(r)
    out = [f"## Engine: {engine}", ""]
    if missing:
        out += ["**THIẾU số liệu của:** " + ", ".join(missing), ""]
    t = stats(rows)
    out += [f"Tổng: **{t['n']} phép so** trên **{len(by_page)} trang gốc**; "
            f"trượt {t['fail']}; ngoại lệ nguồn {t['exc']}. "
            f"Sai lệch vị trí (px): trung vị {fmt(t['median'])}, phân vị 95 {fmt(t['p95'])}, "
            f"lớn nhất {fmt(t['mx'])}.", "",
            f"Ngoài ra **{len(skips)} phép đo cố ý KHÔNG thực hiện** (khối phân số xếp "
            f"chồng trong đáp án: trang thử chỉ giữ số dòng); chúng không nằm trong "
            f"tổng trên.", "",
            "| Trang | PDF | Nội dung được so | Phép so | Trượt | Ngoại lệ | Không so "
            "| Trung vị | P95 | Lớn nhất | Bề rộng/cao chữ lớn nhất | IoU nhỏ nhất |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for pdf in sorted(by_page):
        rs = by_page[pdf]
        s = stats(rs)
        what = ", ".join(sorted({SCRIPTS[r["script"]] for r in rs}))
        out.append(f"| {printed(pdf)} | {pdf} | {what} | {s['n']} | {s['fail']} | {s['exc']} "
                   f"| {sum(1 for r in skips if r['pdf'] == pdf) or '–'} "
                   f"| {fmt(s['median'])} | {fmt(s['p95'])} | {fmt(s['mx'])} "
                   f"| {fmt(s['wid'])} | {fmt(s['iou'], 3)} |")
    gap = [printed(p) for p in ANALYSED if p not in by_page]
    out += ["", f"**Độ phủ:** {len(ANALYSED) - len(gap)}/{len(ANALYSED)} trang mẫu đã phân tích "
            f"có phép so trực tiếp."
            + (f" **{len(gap)} trang KHÔNG được so:** " + ", ".join(gap) + "." if gap else ""),
            "",
            "### Ngoại lệ nguồn theo trang", "",
            "Lý do được ghi không dấu, lấy nguyên văn từ biến `KNOWN` của script so.", "",
            "| Trang | Nhóm | Phép so | Lệch (px) hoặc IoU | Lý do |", "|---|---|---|---|---|"]
    for pdf in sorted(by_page):
        for r in by_page[pdf]:
            if r["exc"]:
                val = fmt(r.get("iou"), 3) if "iou" in r else fmt(r["dev"])
                out.append(f"| {printed(pdf)} | {SCRIPTS[r['script']]} | "
                           f"`{r['label']}` | {val} | {r.get('why') or ''} |")
    intro = pathlib.Path(__file__).resolve().parent / "report_intro.md"
    text = intro.read_text(encoding="utf-8") + "\n" + "\n".join(out) + "\n"
    if len(sys.argv) > 2:
        pathlib.Path(sys.argv[2]).write_text(text, encoding="utf-8")
    print(f"  {engine}: {t['n']} phep so, {len(by_page)} trang, truot {t['fail']}, "
          f"ngoai le {t['exc']}, lech vi tri trung vi {fmt(t['median'])} p95 "
          f"{fmt(t['p95'])} lon nhat {fmt(t['mx'])}; thieu script: {missing or 'khong'}")
    return 1 if t["fail"] or missing else 0


if __name__ == "__main__":
    sys.exit(main())
