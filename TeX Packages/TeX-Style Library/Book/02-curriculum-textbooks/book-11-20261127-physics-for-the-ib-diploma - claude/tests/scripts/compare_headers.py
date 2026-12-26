"""Giai doan 2: so header, rule, folio voi trang goc (Blueprint 7.4).

Cong dat:
  rule   : IoU THEO DO PHU = tong min / tong max >= 0.975; hai dau va tam lech <= 1 px.
           R-46 (nguoi dung chot 2026-11-28, truoc la 0.99): chinh cac trang goc
           cung mat chi khop nhau toi thieu 0.976 (rule goc day 5.12-5.29 px).
           IoU nhi phan (nguong 0.5) chi de tham khao: khi hang mep co do phu
           ~0.5 (vd. goc 0.52, dung 0.46) no nhay ca mot hang du chenh 0.06 px.
  folio  : hop muc trai/phai/day lech <= 2 px
  chu    : mep NEO (recto: mep phai; verso: mep trai) va day chu hoa lech <= 2 px
  footer : trang dung khong co muc duoi y = 1960
  dam    : do dam muc cua chu chay lech <= 25 %. Chi de bat CHON NHAM KIEU CHU
           (Light Italic = -36 %). Italic thuong cua font thay the dam hon goc ~15 %.
  khe    : khe muc lon nhat giua so va ten lech <= 2 px
Be rong chu chay chi bao cao: font la font thay the (WL-02).
"""
import pathlib
import sys

import numpy as np

from compare import BUILD, reference, render
from reportlog import rec, rec_iou

# ten -> (trang PDF cua sach day du, mat)
PAGES = {"hdr-v": (5, "recto"), "hdr-002": (11, "verso"), "hdr-003": (12, "recto"),
         "hdr-019": (28, "recto"), "hdr-020": (29, "verso"),
         "hdr-549": (558, "recto"), "hdr-550": (559, "verso"),
         "hdr-109": (118, "recto"), "hdr-110": (119, "verso"), "hdr-viii": (8, "verso")}
# Ngoai le NGUON: rule anh goc trang v day 5.67 px, cac trang khac (ke ca FM viii)
# ~5.2 px = GEO-01. Van in KHONG DAT, nhung dem rieng, khong lam script that bai.
KNOWN = {("hdr-v", "rule IoU"):
         "trang v: rule goc day 5.67 px, cac trang khac khoang 5.2 px"}
INDEX = {"hdr-003": 1, "hdr-019": 1, "hdr-109": 1}   # trang PDF duoc do
L0 = {"recto": 132.0, "verso": 165.5}
BLOCK = 1271


def ink(a, thr):
    return (765 - a.sum(2)) > thr


def box(a, x0, x1, y0=100, y1=136, thr=250):
    m = ink(a[y0:y1, x0:x1], thr)
    if not m.any():
        return None
    ys, xs = np.where(m)
    return np.array([xs.min() + x0, xs.max() + x0 + 1, ys.min() + y0, ys.max() + y0 + 1])


def baseline(a, x0, x1):
    """Hang cuoi con nhieu muc (bo phan duoi cua chu q, g, p)."""
    r = ink(a[100:136, x0:x1], 250).sum(1)
    return int(max(i for i in range(len(r)) if r[i] >= r.max() * 0.4)) + 101


RULE_IOU_MIN = 0.975   # R-46


def weight(a, x0, x1):
    """Tong do toi cua chu chia cho be rong: tang theo do day net."""
    part = a[105:136, x0:x1]
    return float(((255 - part.mean(2)) / 255).sum() / (x1 - x0))


def word_gap(a, x0, x1):
    """Khe sau so chuong/muc: khe LON NHAT trong ba khe (>= 4 px) dau chuoi."""
    cols = np.where(ink(a[105:136, x0:x1], 250).any(0))[0]
    gaps = [int(b - c - 1) for c, b in zip(cols[:-1], cols[1:]) if b - c - 1 >= 4]
    return max(gaps[:3]) if gaps else 0


NUMBERED = {"hdr-002", "hdr-003", "hdr-109", "hdr-110"}


def rule_cov(a):
    """Do phu 0..1 cua rule trong dai y 133..147, chuan hoa theo mau loi."""
    band = a[133:147].astype(float)
    core = np.median(band[band.sum(2) < 600], axis=0)
    ch = int(np.argmax(255 - core))
    return np.clip((252 - band[:, :, ch]) / max(1.0, 252 - core[ch]), 0, 1), core


def rule_stats(a):
    cov, core = rule_cov(a)
    m = cov >= 0.5
    cols = np.where(m.sum(0) >= 3)[0]
    prof = cov[:, 600:900].mean(1)
    centre = float((prof * (np.arange(len(prof)) + 133.5)).sum() / prof.sum())
    return m, cols.min(), cols.max() + 1, centre, float(prof.sum()), core, cov


def main():
    failed = 0
    known = 0

    def check(label, diff, tol, extra=""):
        nonlocal failed
        ok = abs(diff) <= tol
        failed += not ok
        rec(pdf_page, label, diff, 0, ok)
        print(f"    {label:14s} lech {diff:+6.1f}  (<= {tol})  {'DAT' if ok else 'KHONG DAT'} {extra}")

    for name, (pdf_page, side) in PAGES.items():
        ref, our = reference(pdf_page), render(BUILD / f"{name}.pdf", INDEX.get(name, 0))
        print(f"{name} ({side})")
        rm, r0, r1, rc, rt, rcol, rcv = rule_stats(ref)
        om, o0, o1, oc, ot, ocol, ocv = rule_stats(our)
        iou = np.minimum(rcv, ocv).sum() / np.maximum(rcv, ocv).sum()
        hard = (rm & om).sum() / (rm | om).sum()
        rec_iou(pdf_page, "rule header", iou, iou >= RULE_IOU_MIN,
                KNOWN.get((name, "rule IoU")))
        if (name, "rule IoU") in KNOWN:
            known += iou < RULE_IOU_MIN
        else:
            failed += iou < RULE_IOU_MIN
        print(f"    rule IoU       {iou:.4f}  (>= {RULE_IOU_MIN})  {'DAT' if iou >= RULE_IOU_MIN else 'KHONG DAT'}"
              f"   nhi phan {hard:.4f}"
              f"   mau goc {rcol.astype(int).tolist()} dung {ocol.astype(int).tolist()}"
              f"   day {rt:.2f}/{ot:.2f} px")
        check("rule trai", o0 - r0, 1)
        check("rule phai", o1 - r1, 1)
        check("rule tam", oc - rc, 1)
        left = int(L0[side])
        right = left + BLOCK
        zone = (40, left - 8) if side == "verso" else (right + 6, 1520)
        fr, fo = box(ref, *zone), box(our, *zone)
        if fr is None or fo is None:
            failed += 1
            print("    folio: KHONG THAY", fr, fo)
        else:
            for i, lab in [(0, "folio trai"), (1, "folio phai"), (3, "folio day")]:
                check(lab, fo[i] - fr[i], 2)
        # chu chay: trang v goc co them bo trai -> chi tim nua phai
        tx = (700 if name == "hdr-v" else left - 6, right + 3)
        tr, to = box(ref, *tx), box(our, *tx)
        if tr is None and to is None:
            print("    chu chay: ca hai deu khong co")
            continue
        if tr is None or to is None:
            failed += 1
            print("    chu chay: KHONG KHOP", tr, to)
            continue
        i, lab = (1, "chu mep phai") if side == "recto" else (0, "chu mep trai")
        check(lab, to[i] - tr[i], 2)
        check("chu baseline", baseline(our, *tx) - baseline(ref, *tx), 2)
        wr, wo = tr[1] - tr[0], to[1] - to[0]
        gr, go = weight(ref, tr[0], tr[1]), weight(our, to[0], to[1])
        ok = abs(go / gr - 1) <= 0.25
        failed += not ok
        print(f"    chu do dam     goc {gr:.2f} dung {go:.2f} ({go / gr - 1:+.1%})  "
              f"{'DAT' if ok else 'KHONG DAT'}")
        if name in NUMBERED:
            check("chu khe so-ten", word_gap(our, to[0], to[1]) - word_gap(ref, tr[0], tr[1]), 2)
        print(f"    chu be rong    goc {wr} dung {wo} ({(wo - wr) / wr:+.1%})  (tham khao)")
        if ink(our[1960:], 60).any():
            failed += 1
            print("    footer: co muc - KHONG DAT")
    # compat: bo trai cua trang v
    pdf_page = 5
    ref, our = reference(5), render(BUILD / "hdr-v-compat.pdf")
    print("hdr-v-compat (bo trai cua trang v)")
    for lab, zone in [("folio", (40, 100)), ("chu", (120, 600))]:
        r, o = box(ref, *zone), box(our, *zone)
        if r is None or o is None:
            failed += 1
            print("    KHONG THAY", lab, r, o)
            continue
        check(f"{lab} trai", o[0] - r[0], 2)
    if box(render(BUILD / "hdr-v.pdf"), 40, 600) is not None:
        failed += 1
        print("    hdr-v (compat tat) co bo trai - KHONG DAT")
    else:
        print("    compat tat: khong co bo trai  DAT")
    print(f"\nso phep kiem khong dat: {failed}  (ngoai le nguon da biet: {known})")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
