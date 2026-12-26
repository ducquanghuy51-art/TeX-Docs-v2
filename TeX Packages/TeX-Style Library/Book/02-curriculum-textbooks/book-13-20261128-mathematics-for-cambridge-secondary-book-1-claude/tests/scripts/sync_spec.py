#!/usr/bin/env python3
"""Sinh phụ lục "trị số hiện hành" của design/master-spec.md từ src/def/.

    python tests/scripts/sync_spec.py            # chỉ kiểm: mã 1 nếu phụ lục đã cũ
    python tests/scripts/sync_spec.py --write    # ghi lại phụ lục

Phụ lục nằm giữa hai dòng đánh dấu ở cuối file; phần còn lại của đặc tả không bị động tới.
"""

from __future__ import annotations

import re
import sys

sys.dont_write_bytecode = True

import measure_probes as mp

SPEC = mp.PROJECT / "design" / "master-spec.md"
DEF = mp.PROJECT / "src" / "def"
BEGIN, END = "<!-- sinh-tu-dong:bat-dau -->", "<!-- sinh-tu-dong:ket-thuc -->"


def lines_of(name: str) -> list[str]:
    return (DEF / name).read_text(encoding="utf-8").split("\n")


def appendix() -> str:
    faces, types, colors, themes, metrics = {}, [], [], [], []
    for line in lines_of("mcs-fontprofile-free.def"):
        found = re.match(r"\\mcsDeclareFace\{([^}]+)\}\{([^}]+)\}", line)
        if found:
            faces[found[1]] = found[2]
        found = re.match(r"\\mcsDeclareType" + r"\{([^}]*)\}" * 5, line)
        if found:
            types.append(found.groups())
    for line in lines_of("mcs-colors.def"):
        found = re.match(r"\\definecolor\{mcs-col-(\d+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}\s*(?:%\s*(.*))?", line)
        if found:
            colors.append((found[1], found[2].upper(), (found[3] or "").strip()))
        found = re.match(r"\\mcs@declaretheme\{(\w+)\}\{mcs-col-(\d+)\}\{mcs-col-(\d+)\}", line)
        if found:
            themes.append(found.groups())
    group = ""
    for line in lines_of("mcs-metrics.def"):
        comment = re.match(r"%\s*(.+)", line)
        if comment:
            group = comment[1].strip()
        for key, value in re.findall(r"\\mcsSetMetric\{([^}]+)\}\{([^}]+)\}", re.sub(r"(?<!\\)%.*", "", line)):
            metrics.append((group, key, value))

    out = [BEGIN, "## 18. Phụ lục: trị số hiện hành (sinh từ `src/def/`)", "",
           "Phụ lục này do `tests/scripts/sync_spec.py --write` sinh ra; đừng sửa tay. Khi một trị số ở các mục "
           "trên khác với phụ lục, **phụ lục (tức mã nguồn) là trị số đang dùng**; trị số ở mục trên là số đo "
           "hoặc ước lượng tại thời điểm phân tích. Đơn vị U.", "",
           "### 18.1. Kiểu chữ", "", "| Kiểu | Mặt chữ | Cỡ | Nhịp | Giãn ngang |", "|---|---|---|---|---|"]
    out += [f"| `{name}` | {faces.get(face, face)} | {size} | {lead} | {stretch} |"
            for name, face, size, lead, stretch in types]
    out += ["", "### 18.2. Màu", "", "| Mã | HEX | Ghi chú |", "|---|---|---|"]
    out += [f"| COL-{number} | `#{value}` | {note} |" for number, value, note in colors]
    out += ["", "Bộ màu (base, accent): " + "; ".join(f"`{n}` = COL-{b}, COL-{a}" for n, b, a in themes) + ".",
            "", "### 18.3. Số đo", "", "| Khoá | Trị | Nhóm (ghi chú trong mã) |", "|---|---|---|"]
    out += [f"| `{key}` | {value} | {group.replace('|', '/')} |" for group, key, value in metrics]
    out += ["", f"Tổng: {len(types)} kiểu chữ, {len(colors)} màu, {len(metrics)} số đo.", END]
    if not (types and colors and themes and metrics):
        raise SystemExit("không đọc được src/def/")
    return "\n".join(out)


def current() -> tuple[str, str]:
    """(đặc tả hiện tại, đặc tả với phụ lục mới)."""
    text = SPEC.read_text(encoding="utf-8")
    block = appendix()
    if BEGIN in text:
        head, rest = text.split(BEGIN, 1)
        return text, head + block + rest.split(END, 1)[1]
    return text, text.rstrip("\n") + "\n\n---\n\n" + block + "\n"


def main() -> int:
    old, new = current()
    if "--write" in sys.argv:
        SPEC.write_text(new, encoding="utf-8", newline="\n")
        print("đã ghi phụ lục")
        return mp.EXIT_PASS
    if old != new:
        print("Phụ lục của master-spec đã cũ: chạy sync_spec.py --write")
        return mp.EXIT_FAIL
    print("Phụ lục của master-spec khớp src/def/")
    return mp.EXIT_PASS


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
