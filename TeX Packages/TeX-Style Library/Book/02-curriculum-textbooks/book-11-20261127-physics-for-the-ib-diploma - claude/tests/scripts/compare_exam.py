"""Giai doan 10: phan cau hoi thi so voi trang 19, 20 (tren TRON trang).

Cung mot ham do cho anh goc va anh dung. So dong va so cum nhan phai bang nhau.

Cong dat (px):
  baseline moi dong                         <= 2
  goc nhan dau dong (Qn, chu cai, chu de)   <= 3
  goc chu sau nhan (de, phuong an)          <= 4
  o vuong tieu de: 4 canh <= 2;  tieu de: trai <= 3, be rong <= 6
  tieu de Paper: be rong <= 8   (font thay the);  dong ghi nguon: mep phai <= 3
  bang: rule so luong bang; mep <= 2; tam <= 1.5; baseline o <= 2; goc o <= 4
  do thi: 4 canh vung luoi <= 4
KNOWN = ngoai le nguon. KHONG so: noi dung de bai (chu gia), be rong dong, hinh
dang du lieu tren do thi, nhan do thi.
"""
import sys

from compare import BUILD, reference, render
from exam_measure import grid, lines, title_square
from table_measure import cell_lines, rules
from reportlog import rec, rec_iou

GREEN = (103, 181, 45)
# trang thu: (chi so trang PDF dung, trang PDF goc, parity, vung bo qua, day vung do)
PAGES = {"p19": (1, 28, 1, [(930, 1345)], 1960),
         "p20": (2, 29, 0, [(405, 692)], 1150)}
KNOWN = {}


def main():
    total = failed = known = 0
    path = BUILD / "ex-p19.pdf"
    if not path.exists():
        print("  KHONG CO PDF  TRUOT")
        return 1
    shift = {}
    for name, (idx, pdf, par, skip, bottom) in PAGES.items():
        src, our = reference(pdf), render(path, idx)
        msgs = []
        dmax = 0

        def check(label, got, want, tol):
            nonlocal total, failed, known
            total += 1
            rec(pdf, label, got, want,
                got is not None and want is not None and abs(got - want) <= tol,
                KNOWN.get((name, label)))
            if got is not None and want is not None and abs(got - want) <= tol:
                return
            if (name, label) in KNOWN:
                known += 1
                msgs.append(f"{label}: goc {want} dung {got} (ngoai le: {KNOWN[name, label]})")
            else:
                failed += 1
                msgs.append(f"{label}: goc {want} dung {got}  TRUOT")

        ls, lo = lines(src, par, 170, bottom, skip), lines(our, par, 170, bottom, skip)
        check("so dong", len(lo), len(ls), 0)
        if len(ls) == len(lo):
            for i, (s, o) in enumerate(zip(ls, lo)):
                check(f"dong {i} baseline", o[0], s[0], 2)
                dmax = max(dmax, abs(o[0] - s[0]))
                x, xo = s[1][0], o[1][0]
                if name == "p19" and i == 0:          # tieu de phan thi
                    sq_s = title_square(src, par, GREEN)
                    sq_o = title_square(our, par, GREEN)
                    if sq_s and sq_o:
                        for k, part in enumerate(("trai", "phai", "dinh", "day")):
                            check(f"o vuong {part}", sq_o[k], sq_s[k], 2)
                    else:
                        check("o vuong ton tai", None, 1, 0)
                    check("tieu de mep trai", o[1][1][0], s[1][1][0], 3)
                    check("tieu de be rong", o[1][-1][1] - o[1][1][0],
                          s[1][-1][1] - s[1][1][0], 6)
                    continue
                check(f"dong {i} goc dau", xo[0], x[0], 3)
                if name == "p19" and i == 1:
                    check("tieu de Paper be rong", o[1][-1][1] - xo[0],
                          s[1][-1][1] - x[0], 8)
                    continue
                if x[0] > 900:                         # dong ghi nguon
                    check(f"dong {i} ghi nguon mep phai", o[1][-1][1], s[1][-1][1], 3)
                    continue
                # dong co nhan (Qn hoac A-D): cum thu hai la goc chu
                labelled = x[1] - x[0] < 40
                if labelled:
                    ok_o = len(o[1]) > 1 and xo[1] - xo[0] < 40
                    check(f"dong {i} co nhan", int(ok_o), 1, 0)
                    if ok_o:
                        check(f"dong {i} goc chu", o[1][1][0], s[1][1][0], 4)
        if name == "p19":
            area = (560, 925, 1010, 1300)
            gs, go = grid(src, area), grid(our, area)
            if gs is None or go is None:
                check("luoi do thi ton tai", None, 1, 0)
            else:
                for k, part in enumerate(("trai", "phai", "tren", "duoi")):
                    check(f"luoi {part}", go[k], gs[k], 4)
        else:
            area = (180, 400, 1050, 700)
            rs, ro = rules(src, area), rules(our, area)
            check("so rule", len(ro), len(rs), 0)
            if len(rs) == len(ro):
                for i, (s, o) in enumerate(zip(rs, ro)):
                    check(f"rule {i} trai", o[0], s[0], 2)
                    check(f"rule {i} phai", o[1], s[1], 2)
                    check(f"rule {i} tam", round(o[2], 1), round(s[2], 1), 1.5)
                    check(f"rule {i} day", round(o[3], 2), round(s[3], 2), 0.6)
            for k, cell in enumerate(((222, 424, 280, 690), (290, 424, 620, 690),
                                      (620, 424, 1000, 690))):
                cs, co = cell_lines(src, cell), cell_lines(our, cell)
                check(f"cot {k} so dong", len(co), len(cs), 0)
                if len(cs) == len(co):
                    for i, (s, o) in enumerate(zip(cs, co)):
                        check(f"cot {k} dong {i} baseline", o[0], s[0], 2)
                        check(f"cot {k} dong {i} goc", o[1], s[1], 4)
        bad = [m for m in msgs if "TRUOT" in m]
        print(f"  {name}: {len(ls)} dong, baseline lech toi da {dmax} px  "
              f"{'DAT' if not bad else 'TRUOT'}")
        for m in msgs[:40]:
            print("        " + m)
    print("  ngoai le nguon dat tay trong trang thu: Q7 -> Q8 (trang 20) 44 px thay vi 46.8")
    print(f"  {total} phep do, {failed} truot, {known} ngoai le nguon")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
