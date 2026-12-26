"""Small PDF/log readers used by the checks.  Coordinates: bp, y measured from the top of the page."""
import collections
import re
import subprocess
from functools import lru_cache
from pathlib import Path

import pdfplumber
from pypdf import PdfReader


class Missing(Exception):
    """The thing to be measured is not there: the check is an ERROR, never a silent expected failure."""


class Doc:
    def __init__(self, build: Path, name: str):
        self.name = name
        self.pdf_path = build / (name + ".pdf")
        self.log_path = build / (name + ".log")
        self._pdf = None

    @property
    def exists(self):
        return self.pdf_path.is_file() and self.pdf_path.stat().st_size > 0

    @property
    def pdf(self):
        if self._pdf is None:
            if not self.exists:
                raise Missing(f"{self.name}.pdf not produced")
            self._pdf = pdfplumber.open(self.pdf_path)
        return self._pdf

    @property
    def pages(self):
        return self.pdf.pages

    def page(self, n):
        if n > len(self.pages):
            raise Missing(f"{self.name}: no page {n} ({len(self.pages)} pages)")
        return self.pages[n - 1]

    @property
    def log(self):
        if not self.log_path.is_file():
            raise Missing(f"{self.name}.log not produced")
        return self.log_path.read_text(encoding="utf-8", errors="replace")

    def close(self):
        if self._pdf is not None:
            self._pdf.close()
            self._pdf = None


class Line:
    def __init__(self, base, chars):
        self.base = base
        self.chars = sorted(chars, key=lambda c: c["x0"])
        self.text = "".join(c["text"] for c in self.chars)
        self.x0 = self.chars[0]["x0"]
        self.x1 = max(c["x1"] for c in self.chars)

    @property
    def size(self):
        return self.chars[0]["size"]

    @property
    def font(self):
        return clean_font(self.chars[0]["fontname"])

    def at(self, key):
        """chars of the first occurrence of key (spaces are not stored in the PDF)."""
        i = self.text.find(key)
        if i < 0:
            raise Missing(f"'{key}' not in line")
        # a glyph may carry several code points (ligature)
        owner = [c for c in self.chars for _ in c["text"]]
        return owner[i:i + len(key)]


def clean_font(name):
    return re.sub(r"-Identity-H$", "", name.split("+")[-1])


def lines(page, x_from=None, x_to=None):
    h = float(page.height)
    groups = collections.defaultdict(list)
    for c in page.chars:
        if not c["text"].strip():
            continue
        if x_from is not None and c["x0"] < x_from:
            continue
        if x_to is not None and c["x0"] >= x_to:
            continue
        groups[round(h - c["matrix"][5], 1)].append(c)
    return [Line(y, groups[y]) for y in sorted(groups)]


def find(page, key, **kw):
    for ln in lines(page, **kw):
        if key in ln.text:
            return ln
    raise Missing(f"text '{key}' not found on page {page.page_number}")


def find_anywhere(doc, key):
    for n, page in enumerate(doc.pages, 1):
        for ln in lines(page):
            if key in ln.text:
                return n, ln
    raise Missing(f"text '{key}' not found in {doc.name}")


def text_of(doc):
    return "".join(ln.text for p in doc.pages for ln in lines(p))


def shapes(page):
    return page.rects + page.curves


def color(obj, stroking=False):
    value = obj.get("stroking_color" if stroking else "non_stroking_color")
    if value is None:
        return None
    if not isinstance(value, (list, tuple)):
        value = (value,)
    return tuple(round(float(v), 3) for v in value)


def same_color(a, b, tol=0.012):
    return a is not None and len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b))


@lru_cache(maxsize=None)
def pdf_fonts(path: str):
    out = subprocess.run(["pdffonts", path], capture_output=True, text=True, check=True).stdout
    return tuple(sorted({clean_font(row.split()[0]) for row in out.splitlines()[2:] if row.strip()}))


def link_count(doc):
    if not doc.exists:
        raise Missing(f"{doc.name}.pdf not produced")
    total = 0
    for page in PdfReader(doc.pdf_path).pages:
        for ref in page.get("/Annots") or []:
            if ref.get_object().get("/Subtype") == "/Link":
                total += 1
    return total


def link_targets(doc):
    """[(page of the link, "goto" | "uri", target page number or address)] in annotation order"""
    if not doc.exists:
        raise Missing(f"{doc.name}.pdf not produced")
    reader = PdfReader(doc.pdf_path)
    names = reader.named_destinations
    out = []
    for number, page in enumerate(reader.pages, 1):
        for ref in page.get("/Annots") or []:
            a = ref.get_object()
            if a.get("/Subtype") != "/Link":
                continue
            action = a.get("/A")
            action = action.get_object() if action else {}
            if action.get("/S") == "/URI":
                out.append((number, "uri", str(action.get("/URI"))))
                continue
            dest = names.get(str(a.get("/Dest") or action.get("/D")))
            out.append((number, "goto", reader.get_destination_page_number(dest) + 1 if dest else None))
    return out


def outline_titles(doc):
    if not doc.exists:
        raise Missing(f"{doc.name}.pdf not produced")

    def walk(items):
        for item in items:
            if isinstance(item, list):
                yield from walk(item)
            else:
                yield str(item.title)

    return list(walk(PdfReader(doc.pdf_path).outline))


def media_box(doc):
    box = PdfReader(doc.pdf_path).pages[0].mediabox
    return (round(float(box.width), 1), round(float(box.height), 1))
