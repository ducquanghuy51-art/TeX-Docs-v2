#!/usr/bin/env python3
"""Kiem tra tuong phan WCAG cua cac cap (chu, nen) trong vnsolmanual cho moi theme (P0 cua ke hoach 02).

Doc mau tu vnsolmanual.sty:
  - theme aops: cac \\definecolor o muc goc;
  - theme zkai / cambridge / monochrome: khoi \\sm@themezkai, \\sm@themecambridge, \\sm@thememono
    (ten mau khong duoc dinh nghia lai thi ke thua tu aops).
Cac cap can kiem tra: tests/contrast_pairs.json.

Chay:
  python tests/contrast.py                    in bang, thoat 1 neu co cap gate that bai
  python tests/contrast.py --allow-known      bo qua cac that bai da ghi trong tests/contrast-known.txt
  python tests/contrast.py --report tests/contrast-baseline.md   ghi bang Markdown
  python tests/contrast.py --theme aops       chi mot theme
  python tests/contrast.py --look classic     dien mao v1.2 (mac dinh: modern)
  python tests/contrast.py --write-known      ghi baseline that bai hien tai
Nguong: chu nho >= 4.5:1, chu lon >= 3:1 (WCAG 2.1 AA).
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STY = os.path.join(ROOT, "vnsolmanual.sty")
PAIRS = os.path.join(ROOT, "tests", "contrast_pairs.json")
KNOWN = os.path.join(ROOT, "tests", "contrast-known.txt")
THEMES = ["aops", "zkai", "cambridge", "monochrome"]
THEME_MACRO = {"zkai": "sm@themezkai", "cambridge": "sm@themecambridge", "monochrome": "sm@thememono"}

DEF_RE = re.compile(r"\\definecolor\{(\w+)\}\{(\w+)\}\{([^}]*)\}")


def to_rgb(model, spec):
    model = model.lower()
    if model == "rgb":
        r, g, b = [float(x) for x in spec.split(",")]
        if max(r, g, b) > 1:      # \definecolor{x}{RGB}{r,g,b} (0..255)
            return (r / 255.0, g / 255.0, b / 255.0)
        return (r, g, b)
    if model == "gray":
        v = float(spec)
        return (v, v, v)
    raise ValueError(f"mo hinh mau chua ho tro: {model}")


def brace_body(text, start):
    """Tra ve noi dung giua cap { } bat dau tai text[start] == '{'."""
    depth, i = 0, start
    while i < len(text):
        c = text[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1 : i]
        i += 1
    raise ValueError("ngoac khong can bang")


COLORLET_RE = re.compile(r"\\colorlet\{(\w+)\}\{([^}]*)\}")


def load_themes():
    src = open(STY, encoding="utf-8").read().replace("\r\n", "\n")
    # bo khoi theme ra khoi "muc goc" de aops chi gom dinh nghia goc
    theme_bodies = {}
    cut = src
    for th, macro in THEME_MACRO.items():
        m = re.search(r"\\newcommand\{\\" + re.escape(macro) + r"\}\{", src)
        if not m:
            raise SystemExit(f"khong thay {macro} trong vnsolmanual.sty")
        start = m.end() - 1
        body = brace_body(src, start)
        theme_bodies[th] = body
        cut = cut.replace(src[m.start() : start + len(body) + 2], "")
    base = {n: to_rgb(m, s) for n, m, s in DEF_RE.findall(cut)}
    ALIAS = {"smPrimary": "smRolePrimary", "smAnswer": "smRoleSuccess", "smScore": "smRoleDanger", "smHack": "smRoleAccent"}   # bi danh cu (D6)
    def alias(d):
        for old, role in ALIAS.items():
            d[old] = d[role]
        return d
    themes = {"aops": alias(dict(base))}
    for th, body in theme_bodies.items():
        d = dict(base)
        for n, m, s in DEF_RE.findall(body):
            d[n] = to_rgb(m, s)
        themes[th] = alias(d)
    return themes, src


def apply_look(palette, src, look, theme):
    r"""Ap dung \sm@look@classic / \sm@look@modern len bang mau cua mot theme: cac \colorlet va \definecolor
    theo thu tu; khoi \ifdefstring{\sm@theme}{ten}{...}{} chi ap dung khi ten == theme."""
    m = re.search(r"\\newcommand\{\\sm@look@" + look + r"\}\{", src)
    if not m:
        return palette
    pal = dict(palette)
    run_body(brace_body(src, m.end() - 1), pal, theme)
    return pal


TOKEN_RE = re.compile(r"\\colorlet\{(\w+)\}\{([^}]*)\}|\\definecolor\{(\w+)\}\{(\w+)\}\{([^}]*)\}|\\ifdefstring\{\\sm@theme\}\{(\w+)\}\{")


def run_body(body, pal, theme):
    i = 0
    while True:
        m = TOKEN_RE.search(body, i)
        if not m:
            return
        if m.group(1):
            pal[m.group(1)] = color(m.group(2), pal)
            i = m.end()
        elif m.group(3):
            pal[m.group(3)] = to_rgb(m.group(4), m.group(5))
            i = m.end()
        else:
            start = m.end() - 1
            inner = brace_body(body, start)
            if m.group(6) == theme:
                run_body(inner, pal, theme)
            # bo qua nhom "dung" va nhom "sai" ({inner}{else})
            j = start + len(inner) + 2
            if j < len(body) and body[j] == "{":
                j += len(brace_body(body, j)) + 2
            i = j

def mix(a, b, p):
    return tuple(p * x + (1 - p) * y for x, y in zip(a, b))


def color(expr, palette):
    parts = expr.split("!")
    base = parts[0]
    cur = {"white": (1, 1, 1), "black": (0, 0, 0)}.get(base) or palette.get(base)
    if cur is None:
        raise KeyError(f"mau chua dinh nghia: {base}")
    i = 1
    while i < len(parts):
        p = float(parts[i]) / 100.0
        other = "white"
        if i + 1 < len(parts):
            other = parts[i + 1]
        oc = {"white": (1, 1, 1), "black": (0, 0, 0)}.get(other) or palette.get(other)
        if oc is None:
            raise KeyError(f"mau chua dinh nghia: {other}")
        cur = mix(cur, oc, p)
        i += 2
    return cur


def lin(c):
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = [lin(x) for x in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = lum(fg), lum(bg)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", choices=THEMES)
    ap.add_argument("--look", choices=["modern", "classic"], default="modern")
    ap.add_argument("--allow-known", action="store_true")
    ap.add_argument("--report")
    ap.add_argument("--write-known", action="store_true", help="ghi cac that bai hien tai vao tests/contrast-known.txt (baseline)")
    args = ap.parse_args()

    themes, src = load_themes()
    themes = {k: apply_look(v, src, args.look, k) for k, v in themes.items()}
    pairs = json.load(open(PAIRS, encoding="utf-8"))["pairs"]
    known = set()
    if args.allow_known and os.path.exists(KNOWN):
        for line in open(KNOWN, encoding="utf-8"):
            line = line.split("#")[0].strip()
            if line:
                known.add(line)
    use = [args.theme] if args.theme else THEMES

    rows, fails = [], []
    for p in pairs:
        gate = p.get("gate", True)
        need = 4.5 if p["size"] == "small" else 3.0
        cells = []
        for th in use:
            try:
                r = ratio(color(p["fg"], themes[th]), color(p["bg"], themes[th]))
            except KeyError as e:
                cells.append((th, None, str(e)))
                if gate:
                    fails.append((p["id"], th, "thieu mau"))
                continue
            ok = r >= need
            cells.append((th, r, ok))
            if gate and not ok and f"{p['id']}|{th}" not in known:
                fails.append((p["id"], th, f"{r:.2f} < {need}"))
        rows.append((p, need, gate, cells))

    if args.write_known:
        with open(KNOWN, "w", encoding="utf-8") as f:
            f.write("# Cac cap chua dat WCAG da biet (baseline v1.2). Moi dong: id|theme. Xoa dong khi da sua.\n")
            for pid, th, why in fails:
                f.write(f"{pid}|{th}   # {why}\n")
        print(f"Da ghi baseline: {len(fails)} cap -> {KNOWN}")
    # in bang
    head = f"{'cap':26} {'nguong':>6} " + " ".join(f"{t:>11}" for t in use)
    print(head)
    print("-" * len(head))
    for p, need, gate, cells in rows:
        out = []
        for th, r, ok in cells:
            if r is None:
                out.append(f"{'??':>11}")
            else:
                mark = "" if ok else ("!" if gate else "~")
                out.append(f"{r:>10.2f}{mark}")
        tag = "" if gate else "  (thong tin)"
        print(f"{p['id']:26} {need:>6} " + " ".join(out) + tag)
    print()
    if fails:
        print(f"THAT BAI ({len(fails)}):")
        for pid, th, why in fails:
            print(f"  {pid} [{th}]: {why}")
    else:
        print("Tat ca cap gate dat nguong.")

    if args.report:
        lines = ["# Bao cao tuong phan WCAG", "",
                 "Chu nho >= 4.5:1, chu lon >= 3:1. `!` = truot (gate), `~` = truot nhung chi la thong tin.", "",
                 "| Cap | Nguong | " + " | ".join(use) + " | Dung o |",
                 "|---|---|" + "---|" * len(use) + "---|"]
        for p, need, gate, cells in rows:
            cs = []
            for th, r, ok in cells:
                if r is None:
                    cs.append("?")
                else:
                    cs.append(f"{r:.2f}" + ("" if ok else (" !" if gate else " ~")))
            lines.append(f"| `{p['id']}` | {need} | " + " | ".join(cs) + f" | {p.get('where', '')} |")
        lines += ["", f"Cap gate that bai: {len(fails)}"]
        for pid, th, why in fails:
            lines.append(f"- `{pid}` [{th}]: {why}")
        with open(args.report, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print(f"Da ghi {args.report}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
