"""Giai doan 12: ten noi bo \\ib... khong duoc dinh nghia o HAI module khac nhau.

\\def va \\renewcommand ghi de TRONG IM LANG, nen mot lan trung ten co the lam hong
module khac ma khong co thong bao. Quet dinh nghia o muc ngoai cung cua tung tep.
Ten tam (gan ben trong lenh, thut le) khong tinh. SHARED liet ke ten CO CHU Y
dung chung, kem ly do.
"""
import pathlib
import re
import sys

TEX = pathlib.Path(__file__).resolve().parents[1] / "tex"

DEF = re.compile(
    r"^(?:\\long\s*|\\global\s*|\\protected\s*)*"
    r"(?:\\(?:new|renew|provide)command\*?\s*\{?\\(ib[A-Za-z@]*)"
    r"|\\[gex]?def\s*\\(ib[A-Za-z@]*)"
    r"|\\(?:New|Renew|Declare|Provide)DocumentCommand\s*\{?\\(ib[A-Za-z@]*)"
    r"|\\new(?:dimen|skip|count|length|savebox|box|if|toks)\s*\{?\\((?:if)?ib[A-Za-z@]*)"
    r"|\\(?:New|Renew)DocumentEnvironment\s*\{(ib[A-Za-z@]*)\}"
    r"|\\(?:new|renew)environment\*?\s*\{(ib[A-Za-z@]*)\})")

SHARED = {
    "ib@a": "bien tam, luon gan ngay truoc khi doc",
    "ib@b": "bien tam",
    "ib@tmp": "bien tam",
    "ib@next": "bien tam dieu khien",
    "ib@boxorigin": "moi loai hop khai bao lai; mac dinh o ibp-margin",
    "ib@boxend": "ibp-math BOC lai co chu y (\\let giu ban goc), bo khoang sau cong thuc",
    "ib@toccontinuation": "moc rong o ibp-toc, ibp-compat thay noi dung",
}


def main():
    where = {}
    for f in sorted(TEX.glob("ibp-*.sty")):
        for line in f.read_text(encoding="utf-8").splitlines():
            m = DEF.match(line)
            if m:
                name = next(g for g in m.groups() if g)
                where.setdefault(name, set()).add(f.name)
    clash = {n: sorted(v) for n, v in where.items() if len(v) > 1 and n not in SHARED}
    print(f"    {len(where)} ten noi bo / cong khai trong {len(list(TEX.glob('ibp-*.sty')))} module")
    for n, v in sorted(clash.items()):
        print(f"    LOI  \\{n}: {', '.join(v)}")
    if not clash:
        print("    DAT  khong ten nao bi dinh nghia o hai module")
    print(f"  so phep kiem khong dat: {len(clash)}")
    return 1 if clash else 0


if __name__ == "__main__":
    sys.exit(main())
