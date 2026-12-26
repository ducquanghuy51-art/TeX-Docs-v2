#!/usr/bin/env python3
r"""Thay gia tri literal trong vnsolmanual.sty bang token thiet ke theo tests/token_map.json (P2, ke hoach 02).

  python tests/tokenize.py --list                      thong ke gia tri dang gap, theo tung nhom
  python tests/tokenize.py radius arc --dry-run        xem se thay gi (khong ghi)
  python tests/tokenize.py radius arc                  thay that
  python tests/tokenize.py all                         moi nhom (thu tu trong tep map)

Moi vi tri duoc thay bang  \smtk{<token>}{<gia tri cu>}  (xem vnsolmanual.sty muc 0e):
  look=modern -> gia tri token ;  look=classic -> gia tri cu (v1.2 giong het tung diem anh).
Co the chay lai nhieu lan (vi tri da thay khong con khop mau).
"""
import json, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STY = os.environ.get("VNSOL_STY") or os.path.join(ROOT, "vnsolmanual.sty")   # VNSOL_STY: tep khac (de thu tung nhom)
MAP = os.path.join(ROOT, "tests", "token_map.json")


def token_for(rules, v):
    for r in rules:
        if v <= r["max"] + 1e-9:
            return r["token"]
    return None


def main(argv):
    cfg = json.load(open(MAP, encoding="utf-8"))
    cats = cfg["categories"]
    dry = "--dry-run" in argv
    names = [a for a in argv[1:] if not a.startswith("--")]
    if "all" in names:
        names = list(cats)
    text = open(STY, encoding="utf-8").read().replace("\r\n", "\n")

    if "--list" in argv:
        for name, c in cats.items():
            ms = re.findall(c["regex"], text)
            vals = Counter((m[-1] if isinstance(m, tuple) else m) for m in ms)
            print(f"{name:10} " + ", ".join(f"{k}(x{n})" for k, n in sorted(vals.items(), key=lambda kv: float(kv[0]))))
        return 0
    if not names:
        print(__doc__)
        return 2

    for name in names:
        c = cats[name]
        rx = re.compile(c["regex"])
        done, skipped = Counter(), Counter()

        def sub(m):
            groups = m.groups()
            old = groups[-1]
            key = groups[0] if len(groups) > 1 else ""
            tok = token_for(c["rules"], float(old))
            if tok is None:
                skipped[old] += 1
                return m.group(0)
            done[(old, tok)] += 1
            unit = "" if name in ("font", "tint") else "pt"
            return c["repl"].format(token=tok, old=old + unit, key=key)

        new = rx.sub(sub, text)
        total = sum(done.values())
        print(f"[{name}] thay {total} vi tri; giu nguyen (ngoai le): "
              + (", ".join(f"{k}(x{n})" for k, n in sorted(skipped.items(), key=lambda kv: float(kv[0]))) or "khong"))
        for (old, tok), n in sorted(done.items(), key=lambda kv: (kv[0][1], float(kv[0][0]))):
            print(f"    {old:>5} -> {tok:10} x{n}")
        text = new

    if not dry:
        open(STY, "w", encoding="utf-8", newline="\n").write(text)
        print("da ghi vnsolmanual.sty")
    else:
        print("(dry-run: chua ghi)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
