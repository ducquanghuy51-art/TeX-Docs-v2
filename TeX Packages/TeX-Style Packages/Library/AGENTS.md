# Quy tắc `TeX-Style Library` (`tsbook` v2)

- Đặc tả kiến trúc bất biến: [`docs/design/design-002_tex-style-library.md`](../../../docs/design/design-002_tex-style-library.md).
- Kế hoạch thi công: [`docs/plans/plan-012_tex-style-rebuild.md`](../../../docs/plans/plan-012_tex-style-rebuild.md).
- Tiến độ duy nhất: [`docs/plans/plan-012/status.md`](../../../docs/plans/plan-012/status.md).

## Luật làm việc
1. Chỉ dùng `LuaLaTeX` và `expl3` thuần khiết (cấm `\ExplSyntaxOff`, `\def`, `\let`, `\newcommand`).
2. Không dùng các gói bị cấm (`tcolorbox`, `tikz`, `titlesec`, `fancyhdr`, `emptypage`, `zref-savepos`, `qrcode`, `etoolbox`, `kvoptions`...).
3. Toàn bộ 15 style sinh 100% từ `styles/<tên>/style.toml` qua `python3 tools/tsgen.py`.
4. Chạy `python3 tools/tscheck.py fast` (phải `0 lỗi — ĐẠT`) trước mọi commit.
5. Không chạy `l3build`, `lualatex`, `tscheck.py full`, `tsbench.py`, `tsvisual.py` trên máy cục bộ; mọi kiểm thử nặng chạy trên GitHub Actions.
