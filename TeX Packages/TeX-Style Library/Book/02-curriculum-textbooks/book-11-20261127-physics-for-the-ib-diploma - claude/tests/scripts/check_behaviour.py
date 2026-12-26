"""Kiem hanh vi tu dong tren behaviour.pdf va muc luc cua no."""
import pathlib
import sys

import pymupdf

B = pathlib.Path(__file__).resolve().parent / "build"
BP = 1.0                     # don vi PDF = bp
INDENT, HANG2, TOL = 14.2, 17.2, 0.6


def collect():
    """Danh sach dong: (trang, baseline, x0, van ban)."""
    out = []
    with pymupdf.open(B / "behaviour.pdf") as d:
        for pno, page in enumerate(d):
            rows = {}
            for bl in page.get_text("dict")["blocks"]:
                for ln in bl.get("lines", []):
                    x, y = ln["spans"][0]["origin"]
                    key = next((k for k in rows if abs(k - y) < 2), y)
                    rows.setdefault(key, []).append((x, "".join(s["text"] for s in ln["spans"])))
            for y in sorted(k for k in rows if k > 55):   # bo header
                parts = sorted(rows[y])
                out.append((pno, y, parts[0][0], " ".join(t for _, t in parts)))
        height = d[0].rect.height
    return out, height


def main():
    lines, _ = collect()
    failed = 0

    def find(tag):
        hits = [(i, ln) for i, ln in enumerate(lines) if tag in ln[3]]
        assert hits, f"khong thay the {tag}"
        return hits[0]

    def check(label, ok, detail=""):
        nonlocal failed
        failed += not ok
        print(f"  {'DAT      ' if ok else 'KHONG DAT'}  {label}  {detail}")

    left = find("Qaf")[1][2]                      # doan sau danh sach = sat mep cot
    ind = lambda tag: find(tag)[1][2] - left

    print("thut dau dong")
    for tag, label, want in [
            ("Qab", "doan thuong ke tiep co thut", INDENT),
            ("Qaf", "sau danh sach (co dong trong): khong thut", 0),
            ("Qag", "doan sau do thut lai; doan truoc danh sach van thut", INDENT),
            ("Qai", "sau danh sach (khong dong trong): khong thut", 0),
            ("Qal", "sau hai danh sach lien tiep: khong thut", 0),
            ("Qao", "sau H2: khong thut", 0), ("Qap", "doan sau do thut lai", INDENT),
            ("Qas", "sau H3: khong thut", 0), ("Qau", "sau H4: khong thut", 0),
            ("Qax", "danh sach -> H2 -> doan: khong thut", 0),
            ("Qay", "doan sau do thut lai", INDENT),
            ("Qbb", "sau tieu de muc: khong thut", 0), ("Qbc", "doan sau do thut lai", INDENT),
            ("Qbe", "sau tieu de muc khong co idea: khong thut", 0),
            ("Qbp", "sau danh sach bi ngat trang: khong thut", 0)]:
        base = left
        if find(tag)[1][0] != find("Qaf")[1][0]:  # trang khac parity: lay mep cot cua trang do
            base = min(ln[2] for ln in lines if ln[0] == find(tag)[1][0])
        got = find(tag)[1][2] - base
        check(label, abs(got - want) <= TOL, f"({got:+.1f} bp)")

    print("danh sach")
    i, first = find("Qac")
    cont = lines[i + 1]
    check("dong noi cua muc treo bang thut dau dong",
          abs(cont[2] - left - INDENT) <= TOL, f"({cont[2] - left:+.1f} bp)")

    print("tieu de ngat dong (VR-38)")
    for a, label, hang, pitch in [("Qam", "H2: treo tai goc chu, leading 16", HANG2, 16),
                                  ("Qaq", "H3: ve mep trai, leading 16.4", 0, 16.4),
                                  ("Qaz", "muc: ve mep trai, leading 13.3", 0, 13.3)]:
        i, first = find(a)
        nxt = lines[i + 1]
        dx, dy = nxt[2] - left, nxt[1] - first[1]
        check(label, abs(dx - hang) <= TOL and abs(dy - pitch) <= TOL,
              f"(treo {dx:+.1f}, leading {dy:.2f} bp)")

    print("tieu de muc")
    i, qbd = find("Qbd")
    check("idea rong: khong co gach noi", "–" not in qbd[3] and "--" not in qbd[3],
          f"[{qbd[3].strip()}]")
    check("co idea: co en dash", "–" in find("Qaz")[1][3])
    # file .toc chi duoc ghi khi co muc luc; doc lenh ghi muc luc trong .aux
    aux = (B / "behaviour.aux").read_text(encoding="utf-8").splitlines()
    toc = " ".join(line for line in aux if "{toc}" in line)
    check("muc luc chi nhan ten muc, khong nhan idea",
          "Section title" in toc and "idea sentence" not in toc)

    print("ngat trang")
    i, head = find("Qbf")
    after = [ln for ln in lines if ln[0] == head[0] and ln[1] > head[1]]
    check("H2 gan day trang khong bi bo lai mot minh (>= 2 dong sau no)",
          len(after) >= 2, f"({len(after)} dong sau, trang PDF {head[0] + 1})")
    pages = [find(t)[1][0] for t in ("Qbh", "Qbi", "Qbj", "Qbk", "Qbl", "Qbm", "Qbn", "Qbo")]
    check("danh sach ngat duoc giua cac muc", len(set(pages)) == 2, f"(trang {pages})")
    bottom = max(ln[1] for ln in lines)
    limit = 67.3 + 682
    check("khong dong nao vuot day vung chu", bottom <= limit + 0.5,
          f"(baseline thap nhat {bottom:.1f} bp, day {limit} bp)")
    print(f"\nso phep kiem khong dat: {failed}")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
