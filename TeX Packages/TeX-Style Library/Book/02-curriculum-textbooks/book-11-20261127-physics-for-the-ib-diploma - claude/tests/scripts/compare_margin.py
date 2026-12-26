"""Giai doan 4: vi tri vat the cot le va chu thich so voi trang goc.

Cong dat (px):
  NoS    : 4 mep hop <= 2; mep thanh <= 2; baseline noi dung <= 2;
           day thanh <= 8  (nguon khong deu: day thanh goc lech dong cuoi -3..+7)
  Icon   : mep phai, dinh <= 3; kich thuoc <= 3
  Caption: o vuong x, y <= 2; baseline chu thich canh day <= 2
Ngoai le nguon: trang 115 dat banh rang cao hon ~8 px so voi moi mau khac.
Hinh dang icon KHONG duoc so (la hinh ve lai).
"""
import json
import sys

from compare import BUILD, reference, render
from lines import lines
from margin_measure import icons, nos, squares
from reportlog import rec, rec_iou

ROOT = BUILD.parent
KNOWN = {("mg-gears115", "dinh"):
         "trang 115: dinh icon banh rang trong goc lech quy luat cua cac trang khac"}


def main():
    expect = json.loads((ROOT / "margin_expect.json").read_text(encoding="utf-8"))
    failed = known = checks = 0
    for name, e in expect.items():
        our = render(BUILD / f"{name}.pdf")
        folio = e["folio"]
        out = []

        def check(label, got, want, tol):
            nonlocal failed, known, checks
            checks += 1
            ok = abs(got - want) <= tol
            if not ok and (name, label) in KNOWN:
                known += 1
            elif not ok:
                failed += 1
            rec(e["pdf"], label, got, want, ok, KNOWN.get((name, label)))
            out.append(f"{label} {got - want:+.0f}{'' if ok else ' (KHONG DAT)'}")

        if e["kind"] == "nos":
            found = nos(our, folio)
            if not found:
                failed += 1
                print(f"  {name:12s} KHONG THAY nhan - KHONG DAT")
                continue
            r, o = e["nos"], found[0]
            for i, lab in enumerate(["hop trai", "hop phai", "hop dinh", "hop day"]):
                check(lab, o["box"][i], r["box"][i], 2)
            check("thanh trai", o["stem_x"][0], r["stem_x"][0], 2)
            check("thanh phai", o["stem_x"][1], r["stem_x"][1], 2)
            check("thanh day", o["stem_bottom"], r["stem_bottom"], 8)
            ob = [l[0] for l in lines(our, folio)]
            worst = max((min((b - w for b in ob), key=abs) for w in e["baselines"]), key=abs)
            check(f"baseline ({len(e['baselines'])} dong, lech lon nhat)", worst, 0, 2)
        elif e["kind"] == "icon":
            found = icons(our, folio, e["icon"])
            if not found:
                failed += 1
                print(f"  {name:12s} KHONG THAY icon - KHONG DAT")
                continue
            o, r = found[-1], e["box"]
            check("phai", o[1], r[1], 3)
            check("dinh", o[2], r[2], 3)
            check("rong", o[1] - o[0], r[1] - r[0], 3)
            check("cao", o[3] - o[2], r[3] - r[2], 3)
        else:
            sq = e["square"]
            cand = squares(our)
            if not cand:
                failed += 1
                print(f"  {name:12s} KHONG THAY o vuong - KHONG DAT")
                continue
            o = min(cand, key=lambda s: abs(s[0] - sq[0]) + abs(s[1] - sq[1]))
            check("o vuong x", o[0], sq[0], 2)
            check("o vuong y", o[1], sq[1], 2)
            if e["kind"] == "capbase":
                ob = [l[0] for l in lines(our, folio)]
                for w in e["baselines"]:
                    check(f"baseline than {w}", min(ob, key=lambda b: abs(b - w)), w, 2)
                check("day o vuong = baseline dong truoc cuoi", o[1] + o[2],
                      sq[1] + sq[2], 2)
        print(f"  {name:12s} " + "; ".join(out))
    print(f"\n{checks} phep kiem; so phep kiem khong dat: {failed}  "
          f"(ngoai le nguon da biet: {known})")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
