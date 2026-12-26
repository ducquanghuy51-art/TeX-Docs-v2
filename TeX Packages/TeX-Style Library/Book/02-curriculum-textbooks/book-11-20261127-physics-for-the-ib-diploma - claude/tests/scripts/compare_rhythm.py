"""Giai doan 3: baseline va thut le cua trang thu so voi trang goc.

Cong dat: moi dong KHONG PHAI dong neo co baseline lech <= 2 px; dong van ban
(khong phai tieu de) co mep trai lech <= 3 px. Dong neo (dong dau sau vat the cua
giai doan khac) khong duoc tinh. Baseline duoc do CUNG MOT CACH tren hai anh.
"""
import sys

import numpy as np

from compare import BUILD, reference, render
from lines import lines
from structure import HEADS, PAGES, VALIDATION, expand
from reportlog import rec, rec_iou


def pick(measured, rows):
    out, idx = [], 0
    for gap, kind, ind, anchor in rows:
        if anchor is not None:
            idx = min(range(len(measured)), key=lambda i: abs(measured[i][0] - anchor))
        out.append(measured[idx])
        idx += 1
    return out


def main():
    failed = 0
    for title, group in [("TRANG THAM GIA KHOP", PAGES), ("TRANG KIEM DOC LAP", VALIDATION)]:
        print(title)
        for name, (pdf, folio, blocks) in group.items():
            rows = expand(blocks)
            ref = pick(lines(reference(pdf), folio), rows)
            ours = lines(render(BUILD / f"rh-{name}.pdf"), folio)
            try:
                our = pick(ours, rows)
            except IndexError:
                print(f"  {name}: trang dung thieu dong ({len(ours)}) - KHONG DAT")
                failed += 1
                continue
            db, dx, bad = [], [], []
            for i, (gap, kind, ind, anchor) in enumerate(rows):
                if gap is None:
                    if abs(our[i][0] - ref[i][0]) > 2:
                        bad.append((i, "NEO " + kind, ref[i][0], our[i][0], 0))
                    continue
                d, e = our[i][0] - ref[i][0], our[i][3] - ref[i][3]
                db.append(d)
                rec(pdf, f"baseline dong {i}", our[i][0], ref[i][0], abs(d) <= 2)
                head = kind in HEADS or kind == "SEC"
                if not head:
                    dx.append(e)
                if abs(d) > 2 or (not head and abs(e) > 3):
                    bad.append((i, kind, ref[i][0], our[i][0], int(e)))
            failed += bool(bad)
            print(f"  {name:9s} {len(db):3d} dong  baseline |max| {np.abs(db).max():2.0f} px"
                  f"  trung binh {np.mean(db):+.2f}  thut le |max| "
                  f"{(np.abs(dx).max() if dx else 0):.0f} px  {'KHONG DAT' if bad else 'DAT'}")
            for i, kind, r, o, e in bad[:8]:
                print(f"      dong {i} ({kind}): baseline goc {r} dung {o}; thut lech {e:+d}")
    print(f"\nso trang khong dat: {failed}")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
