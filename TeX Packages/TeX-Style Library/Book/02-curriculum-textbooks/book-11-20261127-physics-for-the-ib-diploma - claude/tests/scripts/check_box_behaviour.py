"""Kiem hanh vi hop (Giai doan 5) tren tests/build/behbox.{log,pdf}."""
import re
import sys

import pymupdf

from compare import BUILD

PX = 612 / 1569
ok_all = True


def check(label, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print("%-4s %s %s" % ("DAT" if cond else "LOI", label, info))


log = (BUILD / "behbox.log").read_text(encoding="utf-8", errors="ignore")
h = {k: float(v) for k, v in re.findall(r"HEIGHT (\w+) ([\d.]+)pt", log)}
box_lead, body_lead = (float(v) for v in re.search(r"LEADS ([\d.]+)pt ([\d.]+)pt", log).groups())
for a, b, lead in [("q1", "q5", box_lead), ("we1", "we5", box_lead), ("weq1", "weq5", box_lead),
                   ("tok1", "tok5", box_lead), ("panel1", "panel5", body_lead),
                   ("band1", "band5", body_lead)]:
    d = h[b] - h[a]
    check("co gian %-6s +4 dong" % a[:-1], abs(d - 4 * lead) < 0.05,
          "(%.3f pt, mong %.3f)" % (d, 4 * lead))

check("khong co Overfull/Underfull vbox", not re.search(r"(Over|Under)full \\vbox", log))
check("khong co Overfull hbox", "Overfull \\hbox" not in log)
check("khong thieu ky tu", "Missing character" not in log)

doc = pymupdf.open(BUILD / "behbox.pdf")
pages = [p.get_text() for p in doc]
text = re.sub(r"\s+", " ", " ".join(pages))
for want in ["q:a=1 q:c=3 we:a=1 p:b=1", "q:d=1 we:b=1"]:
    check("tham chieu / bo dem '%s'" % want, want in text)


def word(pi, w):
    r = doc[pi].search_for(w)
    return r[0] if r else None


def page_of(w):
    return next((i for i, t in enumerate(pages) if w in t), None)


# nhan rong: so 8, 9, 10, 11 canh phai cung mot mep
pi = page_of("WIDEA")
rights = []
for mark in ["WIDEA", "WIDEB", "WIDEC", "WIDED"]:
    r = word(pi, mark)
    nums = [w for w in doc[pi].get_text("words")
            if abs((w[1] + w[3]) / 2 - (r.y0 + r.y1) / 2) < 3 and w[0] < r.x0 - 1]
    rights.append((nums[-1][4], nums[-1][2]) if nums else None)
check("nhan 8..11 canh phai", all(rights) and [n for n, _ in rights] == ["8", "9", "10", "11"]
      and max(x for _, x in rights) - min(x for _, x in rights) < 0.6, str(rights))

# ngat trang: du moi muc, dung thu tu, nam trong vung chu
top, bottom = 150 * PX, (1950 + 12) * PX
for prefix, n, after in [("LONGQ", 30, "AFTERLONGQ"), ("LONGP", 28, "AFTERLONGP")]:
    where = [page_of(prefix + "%d." % i) for i in range(1, n + 1)]
    check("%s: du %d muc, trai nhieu trang, dung thu tu" % (prefix, n),
          None not in where and where == sorted(where) and where[-1] > where[0],
          "(trang %s..%s)" % (where[0], where[-1]))
    used = range(where[0], where[-1] + 1)
    out = [(i, round(w[3], 1)) for i in used for w in doc[i].get_text("words")
           if w[4] == "Hold" and not top < w[3] < bottom]
    check("%s: khong dong nao ra ngoai vung chu" % prefix, not out, str(out[:3]))
    check("%s: chu sau hop con nguyen" % prefix, page_of(after) is not None)

a, b = page_of("FILLSTART"), page_of("MOVEDWE")
check("Worked example khong vua thi chuyen nguyen sang trang sau", a is not None and b == a + 1,
      "(trang %s -> %s)" % (a, b))

# khong thut dong sau hop
p = page_of("Plain paragraph")
r, m = word(p, "Plain paragraph"), word(p, "REFS q:a")
check("doan sau hop khong thut dau dong", r is not None and m is not None and abs(r.x0 - m.x0) < 0.6,
      "(x=%.1f, moc=%.1f)" % (r.x0, m.x0) if r and m else "")
sys.exit(0 if ok_all else 1)
