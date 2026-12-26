#!/usr/bin/env python3
"""Kiểm tra độ phủ lệnh và phân tích log kiểm định cho TeX-Compute Library (plan-014).

Sử dụng:
  python3 scripts/audit-compute.py --check-coverage
  python3 scripts/audit-compute.py --analyze <build-dir> --out <AUDIT-REPORT.md> --json <audit-results.json>
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPUTE_LIB = ROOT / "TeX Packages" / "TeX-Compute Library"
AUDIT_DIR = ROOT / "docs" / "compute-audit"

GLOBAL_TC_CMDS = [
    "TCDefinePreset",
    "TCShow",
    "TCDefineTheme",
    "TCTheme",
    "TCStyle",
    "TCSetRenderer",
    "TCToken",
]
COMMON_VERBS = ["Setup", "Get", "Print", "Val", "Clear", "Show", "Export"]
GEOM_PRIMS = {
    "axes", "grid", "point", "segment", "line", "path", "polygon",
    "curve", "circle", "arc", "label", "node", "edge", "bar", "legend",
}
REQUIRED_THEMES = ("audit-academic", "audit-blueprint", "audit-chalkboard")

CHECK_RE = re.compile(
    r"^AUDIT-CHECK\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*GOT=(.*?)\s*\|\s*EXPECT=(.*)$"
)
DRAW_BEGIN_RE = re.compile(r"^AUDIT-DRAW-BEGIN\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*$")
DRAW_END_RE = re.compile(r"^AUDIT-DRAW-END\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*$")
ERR_BEGIN_RE = re.compile(r"^AUDIT-EXPECT-ERR-BEGIN\s*\|\s*(.+?)\s*$")
ERR_END_RE = re.compile(r"^AUDIT-EXPECT-ERR-END\s*\|\s*(.+?)\s*$")
DRAW_TRACE_RE = re.compile(r"^draw\s+(\S+)\s+(\S+)(?:\s+(.*))?$")
TRIPLET_RE = re.compile(r"\\AuditDrawTriplet\s*\{\s*([A-Za-z][A-Za-z0-9]*)\s*\}")


def norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def collect_expected_api(compute_lib: Path = COMPUTE_LIB) -> dict:
    """Thu thập đủ 230 lệnh người dùng từ các tệp package.toml của TeX-Compute Library."""
    packages = []
    cmds: list[str] = list(GLOBAL_TC_CMDS)
    draw_cmds: list[str] = []
    envs: list[str] = []

    for pkg_dir in sorted(compute_lib.iterdir()):
        toml_path = pkg_dir / "package.toml"
        if not pkg_dir.is_dir() or not toml_path.is_file():
            continue
        data = tomllib.loads(toml_path.read_text(encoding="utf-8"))
        if data.get("name") == "tccore":
            continue
        prefix = data["prefix"]
        pkg_cmds = []
        pkg_draws = []
        for verb in COMMON_VERBS:
            c = f"{prefix}{verb}"
            cmds.append(c)
            pkg_cmds.append(c)
        env = f"{prefix}Scope"
        envs.append(env)
        for obj_name, obj_meta in data.get("objects", {}).items():
            for verb in ("Define", "Solve"):
                c = f"{prefix}{verb}{obj_name}"
                cmds.append(c)
                pkg_cmds.append(c)
            if obj_meta.get("draw") is not None:
                c = f"{prefix}Draw{obj_name}"
                cmds.append(c)
                draw_cmds.append(c)
                pkg_cmds.append(c)
                pkg_draws.append(c)
        packages.append({
            "dir": pkg_dir.name,
            "name": data["name"],
            "prefix": prefix,
            "objects": len(data.get("objects", {})),
            "commands": pkg_cmds,
            "draw_commands": pkg_draws,
            "env": env,
        })

    return {
        "global_commands": list(GLOBAL_TC_CMDS),
        "commands": cmds,
        "envs": envs,
        "draw_commands": draw_cmds,
        "packages": packages,
        "total": len(cmds) + len(envs),
    }


def check_coverage(audit_dir: Path = AUDIT_DIR, compute_lib: Path = COMPUTE_LIB) -> tuple[bool, list[str], dict]:
    api = collect_expected_api(compute_lib)
    tex_files = sorted(audit_dir.glob("*.tex"))
    combined = "\n".join(p.read_text(encoding="utf-8") for p in tex_files)
    # Bỏ chú thích % để không đếm giả
    no_comments_lines = []
    for p in tex_files:
        for line in p.read_text(encoding="utf-8").splitlines():
            stripped = re.sub(r"(?<!\\)%.*$", "", line)
            no_comments_lines.append(stripped)
    body = "\n".join(no_comments_lines)

    errors: list[str] = []
    found_cmds = 0
    missing_cmds = []
    for cmd in api["commands"]:
        if re.search(rf"\\{re.escape(cmd)}(?![A-Za-z])", body):
            found_cmds += 1
        else:
            missing_cmds.append(cmd)

    found_envs = 0
    missing_envs = []
    for env in api["envs"]:
        if re.search(rf"\\begin\s*\{{\s*{re.escape(env)}\s*\}}", body):
            found_envs += 1
        else:
            missing_envs.append(f"\\begin{{{env}}}")

    triplet_draws = set(TRIPLET_RE.findall(body))
    missing_triplets = [d for d in api["draw_commands"] if d not in triplet_draws]

    missing_themes = [t for t in REQUIRED_THEMES if t not in combined]

    if missing_cmds:
        errors.append(f"Thiếu {len(missing_cmds)} lệnh: {', '.join(missing_cmds)}")
    if missing_envs:
        errors.append(f"Thiếu {len(missing_envs)} môi trường: {', '.join(missing_envs)}")
    if missing_triplets:
        errors.append(f"Thiếu {len(missing_triplets)} lệnh vẽ trong \\AuditDrawTriplet: {', '.join(missing_triplets)}")
    if missing_themes:
        errors.append(f"Thiếu định nghĩa theme: {', '.join(missing_themes)}")

    stats = {
        "total_expected": api["total"],
        "found_commands": found_cmds,
        "found_envs": found_envs,
        "found_total": found_cmds + found_envs,
        "expected_draws": len(api["draw_commands"]),
        "found_triplet_draws": len(api["draw_commands"]) - len(missing_triplets),
        "tex_files": [p.name for p in tex_files],
    }
    return len(errors) == 0, errors, stats


def evaluate_check(got: str, expected: str) -> str:
    got_n = norm_ws(got)
    exp_raw = expected.strip()
    if exp_raw.startswith("NONEMPTY:"):
        return "PASS" if got_n else "EMPTY"
    if exp_raw.startswith("CONTAINS:"):
        needle = norm_ws(exp_raw[len("CONTAINS:"):])
        if not got_n:
            return "EMPTY"
        return "PASS" if needle in got_n else "MISMATCH"
    exp_n = norm_ws(exp_raw)
    if not got_n and exp_n:
        return "EMPTY"
    return "PASS" if got_n == exp_n else "MISMATCH"


def classify_draw_group(blocks: list[dict]) -> dict:
    """Phân loại Anti-Stub cho một nhóm kịch bản (A, B, C) của 1 lệnh vẽ."""
    if not blocks:
        return {"status": "NO_DRAW_OUTPUT", "distinct_geom": 0, "distinct_begin": 0, "blocks": []}
    geom_sigs = [tuple(b["geom"]) for b in blocks]
    begin_sigs = [tuple(b["begin"]) for b in blocks]
    if all(len(g) == 0 for g in geom_sigs):
        status = "NO_DRAW_OUTPUT"
    elif len(set(geom_sigs)) == 1:
        status = "HARDCODED_STUB" if len(set(begin_sigs)) == 1 else "PARTIAL_STUB"
    else:
        status = "DATA_DRIVEN"
    return {
        "status": status,
        "scenarios": len(blocks),
        "distinct_geom": len(set(geom_sigs)),
        "distinct_begin": len(set(begin_sigs)),
        "geom_counts": [len(b["geom"]) for b in blocks],
        "has_axes": [any(p.startswith("axes ") for p in b["geom"]) for b in blocks],
        "themes": [b["theme"] for b in blocks],
        "sample_geom": [b["geom"][:4] for b in blocks],
    }


def parse_log_content(stem: str, text: str) -> dict:
    checks = []
    draw_groups: dict[str, list[dict]] = defaultdict(list)
    active_draw: dict | None = None
    in_expect_err: str | None = None
    latex_errors = []
    tccore_errors = []
    tccore_warnings = []
    expected_err_hits = []
    show_commands = 0
    show_objects = 0
    unknown_id_in_expected = 0

    for line in text.splitlines():
        m_eb = ERR_BEGIN_RE.match(line)
        if m_eb:
            in_expect_err = m_eb.group(1)
            continue
        m_ee = ERR_END_RE.match(line)
        if m_ee:
            in_expect_err = None
            continue

        m_chk = CHECK_RE.match(line)
        if m_chk:
            pkg, obj, scen, field, got, expected = m_chk.groups()
            status = evaluate_check(got, expected)
            checks.append({
                "file": stem,
                "pkg": pkg.strip(),
                "obj": obj.strip(),
                "scen": scen.strip(),
                "field": field.strip(),
                "got": got.strip(),
                "expected": expected.strip(),
                "status": status,
            })
            continue

        m_db = DRAW_BEGIN_RE.match(line)
        if m_db:
            active_draw = {
                "cmd": m_db.group(1).strip(),
                "scen": m_db.group(2).strip(),
                "theme": m_db.group(3).strip(),
                "begin": [],
                "geom": [],
            }
            continue
        m_de = DRAW_END_RE.match(line)
        if m_de and active_draw is not None:
            draw_groups[active_draw["cmd"]].append(active_draw)
            active_draw = None
            continue

        if active_draw is not None:
            m_tr = DRAW_TRACE_RE.match(line)
            if m_tr:
                prim, role, args = m_tr.group(1), m_tr.group(2), (m_tr.group(3) or "").strip()
                entry = f"{prim} {role} {args}".strip()
                if prim == "begin":
                    active_draw["begin"].append(entry)
                elif prim in GEOM_PRIMS:
                    active_draw["geom"].append(entry)
                continue

        if line.startswith("command "):
            show_commands += 1
        elif line.startswith("object "):
            show_objects += 1

        if in_expect_err:
            if "Package tccore Warning:" in line or "Package tccore Error:" in line or line.startswith("! "):
                expected_err_hits.append(f"[{in_expect_err}] {line.strip()}")
            if (
                "unknown-id" in line
                or "Không tìm thấy id" in line
                or "Không có đối tượng" in line
                or "Unknown id" in line
                or "No object" in line
            ):
                unknown_id_in_expected += 1
            continue

        if line.startswith("! "):
            latex_errors.append(line.strip())
        elif "Package tccore Error:" in line:
            tccore_errors.append(line.strip())
        elif "Package tccore Warning:" in line:
            tccore_warnings.append(line.strip())

    draws = {cmd: classify_draw_group(blocks) for cmd, blocks in sorted(draw_groups.items())}
    return {
        "stem": stem,
        "checks": checks,
        "draws": draws,
        "latex_errors": latex_errors,
        "tccore_errors": tccore_errors,
        "tccore_warnings": tccore_warnings,
        "expected_err_hits": expected_err_hits,
        "show_commands": show_commands,
        "show_objects": show_objects,
        "unknown_id_in_expected": unknown_id_in_expected,
    }


def pdf_pages(pdf_path: Path) -> int:
    if not pdf_path.is_file():
        return 0
    try:
        out = subprocess.check_output(["pdfinfo", str(pdf_path)], text=True, stderr=subprocess.DEVNULL)
        m = re.search(r"^Pages:\s*(\d+)", out, re.M)
        return int(m.group(1)) if m else 0
    except Exception:
        return -1


def analyze_build(build_dir: Path, out_md: Path, out_json: Path) -> int:
    api = collect_expected_api()
    log_files = sorted(build_dir.glob("*.log"))
    results = []
    all_checks = []
    all_draws: dict[str, dict] = {}

    for log_path in log_files:
        stem = log_path.stem
        text = log_path.read_text(encoding="utf-8", errors="replace")
        parsed = parse_log_content(stem, text)
        exit_file = build_dir / f"{stem}.exit"
        parsed["exit_code"] = int(exit_file.read_text().strip()) if exit_file.is_file() else -1
        pdf_path = build_dir / f"{stem}.pdf"
        parsed["pdf_exists"] = pdf_path.is_file()
        parsed["pages"] = pdf_pages(pdf_path)
        pngs = sorted(build_dir.glob(f"{stem}-*.png"))
        if not pngs and (build_dir / stem).is_dir():
            pngs = sorted((build_dir / stem).glob("page-*.png"))
        parsed["png_count"] = len(pngs)
        results.append(parsed)
        all_checks.extend(parsed["checks"])
        all_draws.update(parsed["draws"])

    total_pass = sum(1 for c in all_checks if c["status"] == "PASS")
    total_empty = sum(1 for c in all_checks if c["status"] == "EMPTY")
    total_mis = sum(1 for c in all_checks if c["status"] == "MISMATCH")

    api_draw_set = set(api["draw_commands"])
    api_draws = {k: v for k, v in all_draws.items() if k in api_draw_set}
    demo_draws = {k: v for k, v in all_draws.items() if k not in api_draw_set}

    draw_counts = defaultdict(int)
    for info in api_draws.values():
        draw_counts[info["status"]] += 1

    any_axes = sum(1 for info in api_draws.values() if any(info.get("has_axes", [])))

    summary = {
        "api_expected_total": api["total"],
        "api_expected_draws": len(api["draw_commands"]),
        "files_analyzed": len(results),
        "checks_total": len(all_checks),
        "checks_pass": total_pass,
        "checks_empty": total_empty,
        "checks_mismatch": total_mis,
        "draws_analyzed": len(api_draws),
        "draws_by_status": dict(draw_counts),
        "draws_with_axes": any_axes,
        "files": results,
        "draws": api_draws,
        "demo_draws": demo_draws,
    }
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# Báo cáo Kiểm định Toàn diện `TeX-Compute Library` (Giai đoạn A · `plan-014`)",
        "",
        f"- **Tổng số lệnh người dùng trong API:** {api['total']} (lệnh vẽ: {len(api['draw_commands'])})",
        f"- **Tổng số tệp biên dịch:** {len(results)}",
        f"- **AUDIT-CHECK:** {len(all_checks)} kiểm tra — **{total_pass} PASS**, **{total_empty} EMPTY**, **{total_mis} MISMATCH**",
        f"- **Anti-Stub Draw Audit ({len(api_draws)}/{len(api['draw_commands'])} lệnh vẽ chính thức):** "
        f"**{draw_counts['DATA_DRIVEN']} DATA_DRIVEN**, "
        f"**{draw_counts['PARTIAL_STUB']} PARTIAL_STUB**, "
        f"**{draw_counts['HARDCODED_STUB']} HARDCODED_STUB**, "
        f"**{draw_counts['NO_DRAW_OUTPUT']} NO_DRAW_OUTPUT**",
        f"- **Số lệnh vẽ xuất hiện `axes` trong trace:** {any_axes}/{len(api_draws)}",
        f"- **Số ô demo theme/override (`00-core-and-themes`):** {len(demo_draws)}",
        "",
        "## 1. Tổng hợp theo từng tệp kiểm định",
        "",
        "| Tệp | Exit | Trang | PNG | CHECK (P/E/M) | DRAW (DD/PS/HS/NO) | Lỗi TeX | Lỗi/Cảnh báo tccore | Show (cmd/obj) | Clear-hit (unk) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in results:
        cp = sum(1 for c in r["checks"] if c["status"] == "PASS")
        ce = sum(1 for c in r["checks"] if c["status"] == "EMPTY")
        cm = sum(1 for c in r["checks"] if c["status"] == "MISMATCH")
        r_api_draws = {k: v for k, v in r["draws"].items() if k in api_draw_set}
        dd = sum(1 for d in r_api_draws.values() if d["status"] == "DATA_DRIVEN")
        ps = sum(1 for d in r_api_draws.values() if d["status"] == "PARTIAL_STUB")
        hs = sum(1 for d in r_api_draws.values() if d["status"] == "HARDCODED_STUB")
        no = sum(1 for d in r_api_draws.values() if d["status"] == "NO_DRAW_OUTPUT")
        lines.append(
            f"| `{r['stem']}` | {r['exit_code']} | {r['pages']} | {r['png_count']} "
            f"| {cp}/{ce}/{cm} | {dd}/{ps}/{hs}/{no} "
            f"| {len(r['latex_errors'])} | {len(r['tccore_errors'])}/{len(r['tccore_warnings'])} "
            f"| {r['show_commands']}/{r['show_objects']} | {r['unknown_id_in_expected']} |"
        )

    lines += ["", f"## 2. Bảng Anti-Stub cho {len(api_draws)}/{len(api['draw_commands'])} lệnh vẽ chính thức", ""]
    lines += [
        "| Lệnh vẽ | Trạng thái | Geom khác nhau | Begin khác nhau | Số primitive (A/B/C) | Có `axes` (A/B/C) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for cmd, info in sorted(api_draws.items()):
        gc = "/".join(str(x) for x in info.get("geom_counts", []))
        ax = "/".join("Y" if x else "N" for x in info.get("has_axes", []))
        lines.append(
            f"| `\\{cmd}` | **{info['status']}** | {info['distinct_geom']}/{info['scenarios']} "
            f"| {info['distinct_begin']}/{info['scenarios']} | {gc} | {ax} |"
        )

    if demo_draws:
        lines += ["", "## 2b. Demo Theme & Override (`00-core-and-themes`, không tính vào 43 lệnh vẽ)", ""]
        lines += [
            "| Ô demo | Số primitive | Có `axes` | Primitive mẫu |",
            "| :--- | :---: | :---: | :--- |",
        ]
        for cmd, info in sorted(demo_draws.items()):
            gc = "/".join(str(x) for x in info.get("geom_counts", []))
            ax = "/".join("Y" if x else "N" for x in info.get("has_axes", []))
            sample = "; ".join(info.get("sample_geom", [[]])[0][:3]).replace("|", "\\|")
            lines.append(f"| `{cmd}` | {gc} | {ax} | `{sample}` |")

    bad_checks = [c for c in all_checks if c["status"] != "PASS"]
    lines += ["", f"## 3. Chi tiết `EMPTY` & `MISMATCH` ({len(bad_checks)} mục)", ""]
    if bad_checks:
        lines += ["| Tệp | Đối tượng.Trường (Kịch bản) | Trạng thái | GOT | EXPECT |", "| :--- | :--- | :---: | :--- | :--- |"]
        for c in bad_checks:
            got_s = c["got"].replace("|", "\\|")[:80]
            exp_s = c["expected"].replace("|", "\\|")[:80]
            lines.append(f"| `{c['file']}` | `{c['obj']}.{c['field']}` ({c['scen']}) | **{c['status']}** | `{got_s}` | `{exp_s}` |")
    else:
        lines.append("Không có mục nào lỗi.")

    err_lines = []
    for r in results:
        for e in r["latex_errors"]:
            err_lines.append(f"- `{r['stem']}` [LaTeX]: `{e}`")
        for e in r["tccore_errors"]:
            err_lines.append(f"- `{r['stem']}` [tccore Error]: `{e}`")
        for w in r["tccore_warnings"]:
            err_lines.append(f"- `{r['stem']}` [tccore Warning]: `{w}`")
    lines += ["", f"## 4. Lỗi / Cảnh báo ngoài vùng `AUDIT-EXPECT-ERR` ({len(err_lines)} mục)", ""]
    lines.extend(err_lines if err_lines else ["Không có lỗi/cảnh báo ngoài dự kiến."])

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:20]))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra độ phủ & phân tích log kiểm định TeX-Compute Library.")
    parser.add_argument("--check-coverage", action="store_true", help="Kiểm tra đủ 230/230 lệnh và 43/43 triplet vẽ.")
    parser.add_argument("--analyze", type=Path, help="Thư mục chứa *.log/*.pdf/*.png cần phân tích.")
    parser.add_argument("--out", type=Path, default=Path("AUDIT-REPORT.md"), help="Tệp báo cáo Markdown đầu ra.")
    parser.add_argument("--json", type=Path, default=Path("audit-results.json"), help="Tệp JSON đầu ra.")
    args = parser.parse_args()

    if args.check_coverage:
        ok, errs, stats = check_coverage()
        print(
            f"Coverage: {stats['found_total']}/{stats['total_expected']} lệnh/môi trường "
            f"(commands={stats['found_commands']}, envs={stats['found_envs']}), "
            f"draw triplets={stats['found_triplet_draws']}/{stats['expected_draws']}, "
            f"files={len(stats['tex_files'])}"
        )
        if not ok:
            for e in errs:
                print(f"LỖI: {e}", file=sys.stderr)
            return 1
        print("ĐẠT: Phủ 100% lệnh người dùng & 100% lệnh vẽ (3 kịch bản x 3 theme).")
        return 0

    if args.analyze:
        return analyze_build(args.analyze, args.out, args.json)

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
