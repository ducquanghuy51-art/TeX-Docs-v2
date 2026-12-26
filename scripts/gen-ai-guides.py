#!/usr/bin/env python3
"""Sinh và kiểm tra bộ hướng dẫn siêu gọn cho AI tại docs/ai-guides/.

Nguồn chân lý:
  - TeX Packages/TeX-Compute Library/{keys.toml,*/package.toml}
  - TeX Packages/TeX-Style Library/{components,keys,fonts,tokens}.toml, styles/*/style.toml

Sử dụng:
  python3 scripts/gen-ai-guides.py           # cập nhật các vùng <!-- AUTO:BEGIN --> ... <!-- AUTO:END -->
  python3 scripts/gen-ai-guides.py --check   # kiểm tra Zero-Drift, ngân sách token & liên kết
"""
from __future__ import annotations

import argparse
import math
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPUTE_LIB = ROOT / "TeX Packages" / "TeX-Compute Library"
STYLE_LIB = ROOT / "TeX Packages" / "TeX-Style Library"
GUIDES_DIR = ROOT / "docs" / "ai-guides"

AUTO_BEGIN = "<!-- AUTO:BEGIN -->"
AUTO_END = "<!-- AUTO:END -->"
AUTO_RE = re.compile(
    re.escape(AUTO_BEGIN) + r".*?" + re.escape(AUTO_END),
    re.DOTALL,
)
LINK_RE = re.compile(r"\]\((?!https?://|mailto:|#|file://)([^)#]+)(?:#[^)]+)?\)")

# Ngân sách token cứng (ước lượng ceil(chars / 3.5))
BUDGETS: dict[str, int] = {
    "INDEX.md": 750,
    "tex-style-core.md": 2400,
    "tex-compute-core.md": 1300,
    "style-catalog.md": 1600,
}
COMPUTE_CARD_BUDGET = 950
RECIPE_BUDGET = 700

STYLE_GROUPS: list[tuple[str, list[str]]] = [
    ("Cấu hình & Đầu sách", ["BookSetup", "BookCover", "BookTitlePage", "BookFrontMatter", "BookBackCover"]),
    ("Phân mục", ["BookPart", "BookChapter", "BookSection", "BookSubsection"]),
    ("Lý thuyết & Phương pháp", [
        "BookObjectives", "BookItem", "BookConcept", "BookTheorem", "BookProof",
        "BookExample", "BookSolution", "BookMethod", "BookNote",
    ]),
    ("Bài tập & Đề thi", [
        "BookExercise", "BookChoices", "BookTrueFalse", "BookShortAnswer",
        "BookHint", "BookAnswer", "BookScore", "BookAnswerSheet", "BookSummary", "BookChecklist",
    ]),
    ("Lề, Hình, Bảng & Cornell", [
        "BookMarginNote", "BookMarginFigure", "BookSidenote", "BookFigure", "BookTable",
        "BookCueLayout", "BookCue", "BookFlashcard", "BookWriteSpace", "BookDiagram",
    ]),
]


def estimate_tokens(text: str) -> int:
    """Ước lượng bảo thủ số token cho nội dung Markdown/TeX song ngữ."""
    return math.ceil(len(text) / 3.5)


def load_toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def load_compute_packages() -> list[tuple[str, dict]]:
    items: list[tuple[str, dict]] = []
    for pkg_dir in sorted(COMPUTE_LIB.iterdir()):
        toml_path = pkg_dir / "package.toml"
        if not pkg_dir.is_dir() or not toml_path.is_file():
            continue
        data = load_toml(toml_path)
        name = data.get("name", "")
        if name in {"tccore", "fastsample"}:
            continue
        items.append((pkg_dir.name, data))
    items.sort(key=lambda pair: pair[1]["name"])
    return items


def fmt_form(form: str, name: str) -> str:
    if form == "env":
        return f"`\\begin{{{name}}}[...]`"
    if form == "cmd0_opt":
        return f"`\\{name}[...]`"
    if form == "cmd0_brace":
        return f"`\\{name}{{...}}`"
    if form == "cmd1":
        return f"`\\{name}[...]{{...}}`"
    if form == "cmd2":
        return f"`\\{name}{{...}}{{...}}`"
    if form == "cmd1_opt":
        return f"`\\{name}[...]{{...}}`"
    return f"`\\{name}` ({form})"


def build_style_core_auto() -> str:
    comps = load_toml(STYLE_LIB / "components.toml").get("components", {})
    keys_data = load_toml(STYLE_LIB / "keys.toml")
    class_opts = keys_data.get("class_options", {})

    lines: list[str] = []
    lines.append("## 1. Tùy chọn lớp (`\\documentclass[...]{tsbook}`)")
    lines.append("")
    lines.append("| Tùy chọn | Kiểu / Giá trị | Mặc định | Ý nghĩa |")
    lines.append("| :--- | :--- | :--- | :--- |")
    for k, meta in class_opts.items():
        if "choices" in meta:
            vals = "`" + "`, `".join(str(c) for c in meta["choices"]) + "`"
        else:
            vals = f"`{meta.get('type', 'text')}`"
        default = f"`{meta.get('default', '')}`" if meta.get("default", "") != "" else "—"
        lines.append(f"| `{k}` | {vals} | {default} | {meta.get('meaning', '')} |")

    lines.append("")
    lines.append("## 2. Toàn bộ thành phần `\\Book...` (sinh từ `components.toml`)")
    seen: set[str] = set()
    groups: list[tuple[str, list[str]]] = list(STYLE_GROUPS)
    leftovers = [name for name in comps if all(name not in names for _, names in groups)]
    if leftovers:
        groups.append(("Điều hướng, Tham chiếu & Khác", leftovers))

    for title, names in groups:
        present = [n for n in names if n in comps and n not in seen]
        if not present:
            continue
        lines.append("")
        lines.append(f"### {title} ({len(present)})")
        lines.append("| Thành phần | Khóa tùy chọn | Ghi chú |")
        lines.append("| :--- | :--- | :--- |")
        for n in present:
            seen.add(n)
            m = comps[n]
            sig = fmt_form(m.get("form", ""), n)
            k_list = m.get("keys", [])
            k_str = ", ".join(f"`{k}`" for k in k_list) if k_list else "—"
            notes: list[str] = []
            if m.get("kinds"):
                dk = m.get("default_kind", "")
                k_opts = "/".join(m["kinds"])
                notes.append(f"kind: `{k_opts}`" + (f" (mđ `{dk}`)" if dk else ""))
            if m.get("counter"):
                notes.append(f"đếm `{m['counter']}`")
            lines.append(f"| {sig} | {k_str} | {'; '.join(notes) or '—'} |")

    return f"{AUTO_BEGIN}\n" + "\n".join(lines) + f"\n{AUTO_END}"


def build_style_catalog_auto() -> str:
    fonts = load_toml(STYLE_LIB / "fonts.toml").get("presets", {})
    tokens = load_toml(STYLE_LIB / "tokens.toml").get("tokens", {})
    lines: list[str] = []

    lines.append("## 1. 15 Style (`style=<tên>`)")
    lines.append("|Style|Nhóm|Bố cục|Font|Chương|Màu|")
    lines.append("|:---|:---|:---|:---|:---|:---|")
    styles_dir = STYLE_LIB / "styles"
    for sdir in sorted(styles_dir.iterdir()):
        st_toml = sdir / "style.toml"
        if not sdir.is_dir() or not st_toml.is_file():
            continue
        d = load_toml(st_toml)
        sid = d.get("name", sdir.name)
        cat = d.get("category", "—")
        layout = d.get("layout", "—")
        font = d.get("font_preset", "—")
        chap_meta = d.get("headings", {}).get("chapter", {})
        chap = chap_meta.get("archetype", "—") if isinstance(chap_meta, dict) else str(chap_meta)
        accent = d.get("tokens", {}).get("accent.primary", "—")
        lines.append(f"|`{sid}`|{cat}|{layout}|{font}|{chap}|{accent}|")

    lines.append("")
    lines.append("## 2. 9 Font preset (`fonts.toml`)")
    lines.append("|Preset|Serif|Sans|Mono|")
    lines.append("|:---|:---|:---|:---|")
    for pname, pm in fonts.items():
        serif = pm.get("main", pm.get("serif", "—"))
        sans = pm.get("sans", "—")
        mono = pm.get("mono", "—")
        lines.append(f"|`{pname}`|{serif}|{sans}|{mono}|")

    lines.append("")
    lines.append(f"## 3. {len(tokens)} Token (`style.toml`)")
    items = [f"{tname}={tm.get('default', '')}" for tname, tm in tokens.items()]
    lines.append("` " + " | ".join(items) + " `")

    return f"{AUTO_BEGIN}\n" + "\n".join(lines) + f"\n{AUTO_END}"


def build_compute_core_auto() -> str:
    pkgs = load_compute_packages()
    lines: list[str] = []
    lines.append("## Bảng 9 gói tính toán (`TeX-Compute Library`)")
    lines.append("")
    lines.append("| Gói (`\\usepackage`) | Prefix | `compute=` trong `tsbook` | Đối tượng (`Object`) | Mô tả |")
    lines.append("| :--- | :--- | :--- | :--- | :--- |")
    for _dirname, d in pkgs:
        name = d["name"]
        short = name.removeprefix("fast")
        prefix = d["prefix"]
        objs = ", ".join(f"`{o}`" for o in d.get("objects", {}))
        meaning = d.get("meaning", "")
        lines.append(f"| `{name}` | `{prefix}` | `{short}` | {objs} | {meaning} |")
    return f"{AUTO_BEGIN}\n" + "\n".join(lines) + f"\n{AUTO_END}"


def build_compute_card_auto(data: dict) -> str:
    prefix = data["prefix"]
    lines: list[str] = []
    lines.append("## Bảng đối tượng & khóa (sinh từ `package.toml`)")
    lines.append("")
    lines.append("| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |")
    lines.append("| :--- | :--- | :--- | :---: | :--- |")
    for obj_name, om in data.get("objects", {}).items():
        inp = ", ".join(f"`{k}`" for k in om.get("input", [])) or "—"
        solve = om.get("solve", {})
        fields_dict = solve.get("fields", {})
        fields = ", ".join(f"`{f}`" for f in fields_dict) or "—"
        draw_flag = "Có" if om.get("draw") is not None else "—"
        ex = om.get("order_example", {})
        ex_parts = [f"id=o1"] + [f"{k}={v}" for k, v in ex.items()]
        ex_cmd = f"`\\{prefix}Solve{obj_name}{{{', '.join(ex_parts)}}}`"
        lines.append(f"| `{obj_name}` | {inp} | {fields} | {draw_flag} | {ex_cmd} |")
    return f"{AUTO_BEGIN}\n" + "\n".join(lines) + f"\n{AUTO_END}"


def apply_auto_block(path: Path, auto_block: str, check: bool, stale: list[str]) -> None:
    if not path.is_file():
        if check:
            stale.append(f"Thiếu tệp: {path.relative_to(ROOT)}")
            return
        raise FileNotFoundError(f"Thiếu tệp khung: {path}")
    text = path.read_text(encoding="utf-8")
    if not AUTO_RE.search(text):
        stale.append(f"Thiếu cặp thẻ AUTO:BEGIN/END trong {path.relative_to(ROOT)}")
        return
    updated = AUTO_RE.sub(lambda _m: auto_block, text, count=1)
    if updated != text:
        if check:
            stale.append(f"Lệch TOML (chưa chạy gen-ai-guides.py): {path.relative_to(ROOT)}")
        else:
            path.write_text(updated, encoding="utf-8")


def check_links(path: Path, errors: list[str]) -> None:
    if path.suffix != ".md":
        return
    text = path.read_text(encoding="utf-8")
    for m in LINK_RE.finditer(text):
        rel = m.group(1).strip()
        if not rel:
            continue
        target = (path.parent / rel).resolve()
        if not target.exists():
            errors.append(f"Link hỏng trong {path.relative_to(ROOT)}: {rel}")


def check_recipes(path: Path, comps: dict, errors: list[str]) -> None:
    if path.suffix != ".tex":
        return
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    for m in re.finditer(r"\\(begin\{)?(Book[A-Za-z]+)\}?", text):
        is_env = bool(m.group(1))
        name = m.group(2)
        if name not in comps:
            errors.append(f"Lệnh không có trong components.toml tại {rel}: {m.group(0)}")
            continue
        form = comps[name].get("form", "")
        if form == "env" and not is_env:
            errors.append(f"Sai cú pháp tại {rel}: `{name}` là môi trường (`\\begin{{{name}}}`), không phải lệnh.")
        elif form != "env" and is_env:
            errors.append(f"Sai cú pháp tại {rel}: `{name}` là lệnh (`{form}`), không phải môi trường.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sinh và kiểm tra bộ hướng dẫn AI docs/ai-guides/.")
    parser.add_argument("--check", action="store_true", help="Chỉ kiểm tra Zero-Drift, ngân sách token và link.")
    args = parser.parse_args()

    errors: list[str] = []
    comps = load_toml(STYLE_LIB / "components.toml").get("components", {})

    targets: list[tuple[Path, str]] = [
        (GUIDES_DIR / "tex-style-core.md", build_style_core_auto()),
        (GUIDES_DIR / "style-catalog.md", build_style_catalog_auto()),
        (GUIDES_DIR / "tex-compute-core.md", build_compute_core_auto()),
    ]
    for _dirname, pdata in load_compute_packages():
        targets.append((GUIDES_DIR / "compute" / f"{pdata['name']}.md", build_compute_card_auto(pdata)))

    for path, block in targets:
        apply_auto_block(path, block, check=args.check, stale=errors)

    # Kiểm tra ngân sách token, liên kết và cú pháp recipes
    if GUIDES_DIR.is_dir():
        for path in sorted(GUIDES_DIR.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(GUIDES_DIR).as_posix()
            text = path.read_text(encoding="utf-8")
            toks = estimate_tokens(text)
            if rel in BUDGETS:
                budget = BUDGETS[rel]
            elif rel.startswith("compute/") and rel.endswith(".md"):
                budget = COMPUTE_CARD_BUDGET
            elif rel.startswith("recipes/") and rel.endswith(".tex"):
                budget = RECIPE_BUDGET
            else:
                budget = 0
            status = "OK"
            if budget and toks > budget:
                status = f"VƯỢT ({toks}>{budget})"
                errors.append(f"Vượt ngân sách token: docs/ai-guides/{rel} ({toks} > {budget})")
            print(f"  {rel:34s} {toks:4d} tok" + (f" / {budget:4d}  [{status}]" if budget else ""))
            check_links(path, errors)
            if rel.startswith("recipes/"):
                check_recipes(path, comps, errors)

    if errors:
        print("\nLỖI:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("\nĐẠT: Không lệch TOML, trong ngân sách token, liên kết & recipe hợp lệ.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
