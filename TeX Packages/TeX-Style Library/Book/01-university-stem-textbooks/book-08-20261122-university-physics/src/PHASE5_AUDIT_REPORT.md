> **LỖI THỜI (đánh dấu ngày 2026-11-27, plan-004 Phase 8).** Tài liệu này mô tả mã tại thời điểm viết. Một số kết luận đã bị `reviews/reviews_04_2026-11-27_forensic-qa-audit.md` bác bỏ, và mã đã đổi nhiều sau plan-004. Không dùng để đánh giá trạng thái hiện tại.

# Phase 5 — Final audit report (plan-001)

Scope: the four QG test documents built from the Phase 1–4 style files
(`qg_phase1_test.tex` … `qg_phase4_test.tex`) and the 16 figure files in `figures/`.
Engine: pdfLaTeX (TeX Live 2025). Page: 210 × 275 mm.

## 1. Grid & alignment audit (plan 5.1)

| Check | Result |
|---|---|
| Odd pages: main column left, margin column right, folio top-right | Pass (Phase 1 test p.3; Phase 4 test p.3) |
| Even pages: margin column left, main column right, folio top-left | Pass (Phase 1 test p.2, p.4; Phase 4 test p.4) |
| Column ratio main : margin = 65.5 : 31.0 (tolerance < 0.5 %) | Pass — measured 342.9 pt : 162.3 pt = 2.113 (target 2.113) |
| Full-width span centred on the text area (0 pt error) | Pass — centre 296.6 pt = left margin + textwidth/2 |
| 3-column grid centres | Pass — within 0.6 pt of the computed centres |
| Summary cream background | Pass — pixel (253, 247, 213) ≈ #FDF7D5 |
| Chapter hero height = 42 % of page height | Pass — 115.5 mm measured |

Defect found and fixed: the full-width environment started a paragraph with a
15 pt indent, which pushed it off the grid. Fixed by adding `\noindent` in
`pearson_physics_tokens.sty`.

## 2. Semantic colour audit (plan 5.2)

* 32 `\definecolor` entries exist across the four style files. The plan lists 14
  colours but its own list contains 18 hex values; all 18 are defined, plus
  figure-only colours from the design specs (cricket red, cylinder, map, etc.).
* Every layout colour is a named token. Literal `white` is used only inside
  figures (seams, road centre lines).
* Contrast (WCAG 2.x):

| Pair | Ratio | Note |
|---|---|---|
| Body ink #1A1A1A on white | 17.4 : 1 | pass |
| Body ink on #EBF5F8 / #FDF7D5 / #FDF2F0 | 15.7 / 16.1 / 15.9 : 1 | pass |
| Muted #475569 on white | 7.6 : 1 | pass |
| White on slate #1B5E80 | 7.1 : 1 | pass |
| Navy #0F3D5E on cream | 10.5 : 1 | pass |
| **Vermilion #E03C1F on white** | **4.34 : 1** | **below AA 4.5 : 1 for normal text.** Used for 9.5 pt bold labels (CAUTION, step keywords). Consider a darker vermilion for small text, or keep it for large or bold labels only. |

## 3. Typography & math audit (plan 5.3)

* Errors: 0 in all four builds.
* Overfull hboxes: 0 in all four builds (after the fixes in §1 and in the Phase 1
  probe).
* Underfull hboxes: 2 in the Phase 2 test, both in the sample sidebar text
  (justification of a short name line). Cosmetic, in test content only.
* Fonts are the fallbacks Times/Helvetica (NimbusRomNo9L / NimbusSanL) plus CM math
  fonts. All embedded. Minion Pro / Helvetica Neue are **not** used yet.

## 4. Diagram & callout audit (plan 5.4)

* 16 figure files, all with an explicit bounding box (`\useasboundingbox`), so
  widths are exact by construction. Fig. 1.33 map ground measured at 54.00 mm.
* Arrow styles: base/aux 1.8 pt, results 2.1 pt, Stealth heads (as in plan 3.1).
* Labels: 116 label nodes. Checked visually on rendered pages. Known near-collisions:
  Figure 1.13 (c) labels (B, E) sit close to the arrows; not a hard overlap.
* Figure content is schematic. Figures 1.2 and 1.8 are drawn without photo detail
  and without hands. Figures 1.33–1.38 use placeholder geometry; check values
  against the exercise text.

## 5. Print & export readiness (plan 5.5)

* Page size 595.28 × 779.53 pt = 210 × 275 mm (exact).
* All fonts embedded.
* No raster images in any test PDF, so the 300 DPI requirement is met trivially.
  The final book should still be checked for raster hero photos at 300 DPI when
  real photographs are added.
* No PDF/X profile or colour-managed output yet.

## 6. Deviations from plan-001 (cumulative)

1. Gutter 3.5 % of text width = 18.3 pt, not 16 pt; percentages kept so columns sum to 100 %.
2. Margins 38/40 pt (plan). Design specs list 42 pt; plan value used.
3. Number-tab inner radius clamped to 50 pt (spec 140 pt exceeds the 115 × 130 pt tab).
4. Figure 2.6 sidebar width = margin column (31 %), not 33 %.
5. Hero is inside the text width, not full bleed.
6. Summary background covers the whole page, not only the content area.
7. Summary sketches are limited to 17 mm height so seven rows fit one page.
8. Phase 3 figures are schematic (see §4).
9. Font substitutes Times/Helvetica; Minion Pro / Helvetica Neue still to be applied via xelatex/fontspec.

## 7. Open items before release

* Replace fallback fonts with the specified Minion Pro / Helvetica Neue.
* Fix the vermilion small-text contrast (§2) or restrict it to large or bold labels.
* Add the real book content, the real hero photographs (300 DPI), and the hands in Figure 1.8.
* Verify exercise geometry in Figures 1.33–1.38 against the book.
* Build the full page sequence (vi–xi, pages 1–31) and re-run this audit on it.
