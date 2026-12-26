# IMPLEMENTATION PLAN: `pearson-cp1.sty`

**Goal:** LaTeX class/package replicating the exact visual layout of *Pearson Edexcel AS/A Level Further Maths Core Pure Book 1*.
**Audience:** a coding AI. This is a technical blueprint only (no full implementations). Follow the phases in §6 in order.
**Compiler:** LuaLaTeX (preferred) or XeLaTeX, run **twice** (tikzmark / zref-savepos need a second pass). pdfLaTeX only if `fontspec` is dropped.

---

## 0. Visual Specification Summary (source of truth)

### 0.1 Page geometry and headers
- Size: 195mm x 265mm (or A4 scaled via option). Single full-width main column (`\textwidth`); **no** permanent wide margin column.
- **Verso:** `CHAPTER X` top-left; `[Blue Tab: Page#]` bottom-left.
- **Recto:** `[Section Title]` top-right; `[Blue Tab: Page#]` bottom-right.

### 0.2 Color palette

| Name | HEX | Use |
|---|---|---|
| `cpBlue` | `#0072BC` | Chapter/Section/Example/Exercise badges, rules |
| `cpLightBlue` | `#EDF6FC` | Example box fill, Chapter Objectives fill |
| `cpOrange` | `#F39200` | Callout pill-badges (Links, Notation, Watch out, Hint, Problem-solving), Method headers, annotation connector lines |
| `cpCream` | `#FFF7D6` | Key point box and inline callout fill |
| `cpPurple` | `#7030A0` | Challenge box badge and border |
| `cpPurpleFill` | `#F4EEF8` | Challenge box fill |
| `cpReviewOrange` | `#E35205` | Review Exercise header and P/E/E-P left-margin badges |

### 0.3 Components to build
1. `ChapterOpener`: top half white (Title left, huge `cpBlue` chapter number right, Objectives box with overlapping top-left pill and inline `-> page X` links). Bottom half full-bleed background image with 2 floating white cards: left "Real-world context", right "Prior knowledge check" (pill badge, `<- Pure Year 1` back-links).
2. `SectionHeader`: solid `cpBlue` rectangle, white section number (e.g. `1.1`) + bold title.
3. `KeyPointBox`: full-width `cpCream`, top and bottom 1pt `cpOrange` rules only (no side borders), square bullets (`\blacksquare`).
4. `InlineCallout` (Links, Notation, Watch out, Hint, Problem-solving): right-floated (~42% width) beside text or exercise items; `cpCream` fill, thin `cpOrange` border, overlapping top-left rounded `cpOrange` pill.
5. `WorkedExample`: full-width `cpLightBlue`, top/bottom `cpBlue` rules, top-left `Example N` rectangular badge. Inside: white rounded solution box with 2 columns (left 60% math steps; right 40% `cpCream` annotation boxes joined to math lines by horizontal `cpOrange` lines ending in a solid dot `•───`). Supports 2-column `Method 1` / `Method 2` blocks with `cpOrange` header bars.
6. `ExerciseEnv`: `Exercise 1A` `cpBlue` badge + optional `\noCalculator` icon banner; multi-column sub-items (`tasks`); left-margin protruding rounded badges (`\llap`) for `P`, `E`, `E/P`; right-aligned `(N marks)`.
7. `ChallengeBox`: full-width `cpPurple` theme with overlapping top-left pill badge.

---

## 1. Module Breakdown and Dependencies

### 1.1 File tree
```
pearson-cp1/
├── pearson-cp1.cls            % class: loads base + .sty, sets geometry/fonts
├── pearson-cp1.sty            % entry point: \RequirePackage of all modules, in order
├── modules/
│   ├── cp-core.sty            % dependencies, colors, length tokens, counters, fonts
│   ├── cp-pagestyle.sty       % fancyhdr headers/footers, blue page tab, recto/verso logic
│   ├── cp-badges.sty          % pill badge, rect badge, dot connector primitives
│   ├── cp-chapter.sty         % ChapterOpener + \chapter/\section redefinitions
│   ├── cp-boxes.sty           % KeyPointBox, InlineCallout, ChallengeBox
│   ├── cp-example.sty         % WorkedExample, annotation system, Method blocks
│   ├── cp-exercise.sty        % ExerciseEnv, P/E/E-P badges, marks, noCalculator
│   └── cp-review.sty          % Review Exercise (orange theme variant)
├── assets/
│   ├── nocalc.pdf             % crossed-calculator icon (or TikZ-drawn fallback)
│   └── opener-bg-*.jpg        % per-chapter background images
└── test/
    └── sample.tex             % one instance of each component
```

### 1.2 Package dependencies (load order matters)

| Package | Purpose | Options / notes |
|---|---|---|
| `geometry` | page size and margins | `paperwidth=195mm,paperheight=265mm` |
| `xcolor` | palette | `[table,dvipsnames]` |
| `fontspec` or `lmodern` | font stack | see 1.3 |
| `amsmath, amssymb, mathtools` | math, `\blacksquare` | |
| `fancyhdr` | headers and footers | |
| `tikz` | drawing | libs: `calc, positioning, shapes.misc, decorations.pathmorphing, tikzmark`; use `remember picture, overlay` |
| `tcolorbox` | boxes | `\tcbuselibrary{skins,breakable,xparse,hooks}` (+ `most` if needed) |
| `tasks` | multi-column sub-items | |
| `enumitem` | list control | |
| `titlesec` | section header restyling | `[explicit]` |
| `environ` | body capture for `WorkedExample` | |
| `wrapfig` | inline callouts (alt: tcolorbox `sidebyside`) | see 3.4 |
| `eso-pic` | full-bleed chapter background | |
| `etoolbox, xparse, xfp` | patching, argument parsing, arithmetic | |
| `adjustbox, graphicx` | images | |
| `pgfmath` | positioning math | |
| `needspace` | keep heading with content | |
| `zref-savepos` | measure y-positions for annotations | |
| `microtype` | typography | |
| `kvoptions` | package options | see 4.8 |

### 1.3 Font stack
- Body: Times-like serif, 10.5/13pt (`TeX Gyre Termes` or `STIX Two Text`).
- Headings and badges: bold sans (`TeX Gyre Heros` or `Arimo`).
- Math: `newtxmath` or `STIX Two Math`.

---

## 2. Tokens

### 2.1 Colors
```latex
\definecolor{cpBlue}{HTML}{0072BC}
\definecolor{cpLightBlue}{HTML}{EDF6FC}
\definecolor{cpOrange}{HTML}{F39200}
\definecolor{cpCream}{HTML}{FFF7D6}
\definecolor{cpPurple}{HTML}{7030A0}
\definecolor{cpPurpleFill}{HTML}{F4EEF8}
\definecolor{cpReviewOrange}{HTML}{E35205}
```

### 2.2 Dimension tokens (`\newlength` + `\setlength`)

| Token | Value | Use |
|---|---|---|
| `\cpPageW` / `\cpPageH` | 195mm / 265mm | geometry |
| `\cpMarginIn` / `\cpMarginOut` / `\cpMarginTop` / `\cpMarginBot` | 18mm / 15mm / 22mm / 24mm | geometry (tune to match PDF) |
| `\cpRuleThick` | 1pt | box rules |
| `\cpBoxPad` | 4mm | inner padding |
| `\cpBoxSep` | 3mm | vertical skip between boxes |
| `\cpPillH` | 5.5mm | pill badge height |
| `\cpPillRad` | 2.75mm | pill corner radius |
| `\cpRectBadgeH` | 6.5mm | Example/Exercise/Section badge height |
| `\cpCalloutW` | `0.42\textwidth` | inline callout width |
| `\cpExLeftW` / `\cpExRightW` | 0.60 / 0.40 of inner width | Example columns |
| `\cpDotR` | 0.9mm | connector dot radius |
| `\cpPEEIndent` | 8mm | left-margin badge protrusion |
| `\cpTabW` / `\cpTabH` | 12mm / 7mm | page-number tab |
| `\cpOpenerSplit` | 0.5\paperheight | chapter-opener top/bottom split |

### 2.3 Counters
- `chapter`, `section` (shown as `\thechapter.\thesection`)
- `cpexample` (resets per section)
- `cpexercise` (letter A, B, C... per chapter, formatted `\thechapter\Alph{cpexercise}`)
- `cpquestion` (resets per exercise)
- `cpannot` (annotation id within an example)
- `cpmethod`

### 2.4 Style registry
Define `tcbset{cp/...}` styles, one per component. All inherit `cp/base`: `enhanced, breakable, boxrule=0pt, sharp corners, left=0pt, right=0pt`.

---

## 3. Macro / Environment Signatures and Layout Logic

### 3.0 Primitives (`cp-badges.sty`)

```
\cpPill[<color=cpOrange>]{<text>}      % rounded pill, white bold sans text; returns an \hbox
\cpRectBadge[<color=cpBlue>]{<text>}   % square-corner badge, white bold sans text
\cpPillOverlay[<color>]{<text>}        % tcolorbox overlay
\cpTab{<number>}                       % blue page-number tab
\cpDot                                 % solid circle, radius \cpDotR, color cpOrange
```

- **Overlay pill:** tcolorbox `overlay` key places a TikZ node at `frame.north west`, `anchor=west, xshift=4mm, yshift=0`, so the pill is vertically centered on the top edge and half protrudes above the box.
- **Reserve space** for the protruding pill: `before skip=\dimexpr\cpBoxSep+0.5\cpPillH\relax`.
- **Shared style:** `cp/pill-overlay/.style n args={2}{...}` with `#1=color, #2=text`.

### 3.1 PageStyle (`cp-pagestyle.sty`)

**Geometry**
```
\geometry{paperwidth=195mm, paperheight=265mm,
  inner=\cpMarginIn, outer=\cpMarginOut,
  top=\cpMarginTop, bottom=\cpMarginBot,
  headheight=14pt, headsep=6mm, footskip=10mm,
  twoside}
```
`\textwidth` = full single column; no margin column.

**Page style `cpmain` (fancyhdr)**

| Element | Verso (even) | Recto (odd) |
|---|---|---|
| Header | left: `\cpHeadChap` = `CHAPTER \thechapter` (bold sans, small caps, cpBlue) | right: `\rightmark` = section title (italic or bold sans, cpBlue) |
| Footer | left: `\cpTab{\thepage}` | right: `\cpTab{\thepage}` |

- Use `\fancyhead[LE]`, `[RO]` and `\fancyfoot[LE]`, `[RO]`; clear `[CE,CO,RE,LO]` slots.
- `\sectionmark` -> `\markright{\thesection\ #1}`.
- `\chaptermark` -> `\markboth{CHAPTER \thechapter}{}`.
- `\headrulewidth` = 0pt (or a hairline cpBlue rule if the PDF shows one).
- **`\cpTab`:** `\tikz[baseline=(t.base)]\node[fill=cpBlue,text=white,minimum width=\cpTabW,minimum height=\cpTabH,font=\bfseries\sffamily](t){#1};`
  - Odd pages: shift right so the tab touches the outer margin / page edge.
  - Even pages: shift left likewise.
  - Use `\hspace*{-\cpMarginOut}` or a TikZ overlay with `current page.south west/east`.
- **`plain` page style:** chapter-opener pages show no header; footer tab still present.

### 3.2 ChapterOpener and Sectioning (`cp-chapter.sty`)

**Signature (environment form)**
```
\begin{ChapterOpener}{<chapter-title>}{<bg-image-path>}
  \cpObjectives{<\item list, optional \cpLink{page}>}
  \cpContext{<text>}
  \cpPrior{<text with \cpBack{ref}>}
\end{ChapterOpener}
```

**Preferred key-value form** (avoids verbatim-like argument problems; use `\NewDocumentCommand` + `\pgfkeys`):
```
\cpChapterOpener[
  title={...}, image={...},
  objectives={...}, context={...}, prior={...}
]
```

**Link macros**
```
\cpLink{<page>}    % renders "-> page X" in cpBlue, bold, small
\cpBack{<label>}   % renders "<- Pure Year 1" in cpBlue
```

**Layout logic**
1. Start with `\cleardoublepage` (recto). `\thispagestyle{empty}`, then add the tab manually via overlay.
2. Wrap everything in one `tikzpicture[remember picture, overlay]` anchored on `current page.north west`. Page split at `y_split = \cpOpenerSplit`.
3. **Top half (white)**
   - Title node: anchor `north west` at `(\cpMarginIn, -22mm)`, ~26pt bold sans, black or cpBlue, width ~0.55\paperwidth, ragged right.
   - Big chapter number: anchor `north east` at `(\paperwidth-\cpMarginOut, -12mm)`, ~140-160pt bold sans, cpBlue (`\fontsize{150}{150}\selectfont`).
   - Objectives box: `tcolorbox` (fill cpLightBlue, no border), width ~0.62\paperwidth, under the title. Pill ("In this chapter you will learn how to:" / "Objectives") overlaps top-left via `cp/pill-overlay`. Items use cpBlue square bullets with `\cpLink` right-aligned via `\hfill`.
4. **Bottom half**
   - Full-bleed image: `\node[anchor=south west,inner sep=0] at (current page.south west){\includegraphics[width=\paperwidth,height=\dimexpr.5\paperheight\relax]{#bg}};` with `clip`/`trim` or `keepaspectratio=false`.
   - Two floating white cards (tcolorbox nodes in the same TikZ picture), anchored `north west` / `north east` just below the split (overlapping the split by ~10mm). White fill, thin or no border, `\cpBoxPad` padding.
     - Left card: pill "Real-world context".
     - Right card: pill "Prior knowledge check" + `\cpBack` links.
   - Widths: left 0.44\textwidth, right 0.50\textwidth, gutter 6mm.
5. **Bookkeeping:** `\refstepcounter{chapter}`, `\addcontentsline`, `\chaptermark{#1}`, reset `cpexercise` and `cpexample`.
6. **Sectioning**
   - `\section` via titlesec:
     ```
     \titleformat{\section}[block]{}{}{0pt}{\cpSectionHeader{\thesection}{#1}}
     ```
   - `\cpSectionHeader{<num>}{<title>}`: tcolorbox, `colback=cpBlue, coltext=white, sharp corners, width=\textwidth`; content = number (bold sans 13pt) + `\hspace{3mm}` + title (bold sans 13pt).
   - `\titlespacing*{\section}{0pt}{6mm}{3mm}` + `\needspace{4\baselineskip}`.
   - `\subsection`: bold cpBlue sans, 11pt, unnumbered, optional thin cpBlue rule below.

### 3.3 KeyPointBox (`cp-boxes.sty`)

**Signature**
```
\begin{KeyPoint}[<optional title override>]
  ...
\end{KeyPoint}
```

**Style `cp/keypoint`**
```
enhanced, breakable, colback=cpCream, colframe=cpOrange,
boxrule=0pt, frame hidden, sharp corners,
borderline north={1pt}{0pt}{cpOrange},
borderline south={1pt}{0pt}{cpOrange},
left=\cpBoxPad, right=\cpBoxPad, top=3mm, bottom=3mm,
before skip=\cpBoxSep, after skip=\cpBoxSep,
width=\textwidth
```
- Top and bottom rules only; no side borders.
- Bullets: `\begin{itemize}[label=\raisebox{0.15ex}{\scriptsize$\blacksquare$}, leftmargin=*, itemsep=2pt]`; bullet color cpOrange or black per PDF.
- `\cpKeyTerm{}`: bold run-in text (optional cpBlue).
- Optional `\cpKeyLabel` pill if the PDF shows a "Key point" label.

### 3.4 InlineCallout (`cp-boxes.sty`)

**Signature**
```
\begin{cpCallout}{<Type>}   % Type in {Links, Notation, Watch out, Hint, Problem-solving}
  ...
\end{cpCallout}
```
Aliases: `\begin{Links}`, `\begin{Notation}`, `\begin{WatchOut}`, `\begin{Hint}`, `\begin{ProblemSolving}`.

**Style `cp/callout`**
```
enhanced, colback=cpCream, colframe=cpOrange, boxrule=0.5pt,
arc=2mm, width=\cpCalloutW,
left=3mm, right=3mm, top=4mm, bottom=2.5mm,
overlay={\node[anchor=west, xshift=3mm, ...] at (frame.north west){\cpPill{#Type}};}
```
Text `\small`/`\footnotesize`, ragged right.

**Placement strategies (implement all three)**
1. **Floating beside body text (default):** `wrapfigure`.
   - `\begin{wrapfigure}{r}{\cpCalloutW}`, with `\vspace{-\baselineskip}` or `[<lines>]` to control overhang.
   - Optional first arg `<nlines>` passes to `wrapfigure[nlines]`.
   - Place before the paragraph it sits beside.
   - Caveat: `wrapfigure` fails inside tcolorbox and near page breaks -> fall back to (2).
2. **Side by side with an exercise/text block:** tcolorbox `sidebyside` with `sidebyside align=top, lefthand width=\dimexpr\textwidth-\cpCalloutW-4mm\relax`; right-hand = callout; wrap in an outer `blanker` tcolorbox.
   - Macro: `\cpSideBySide{<left content>}{<callout type>}{<callout content>}`.
3. **Inside tasks/exercise items:** `minipage` pair (0.56 / 0.42) in `\parbox`; use `\raggedleft`.

Pill clearance: `\vspace{0.5\cpPillH}` before the box.

### 3.5 WorkedExample (`cp-example.sty`)

**Signature**
```
\begin{WorkedExample}[<opt: title text>]{<label>}
  \begin{ExProblem}  ...  \end{ExProblem}          % problem statement (above white solution box)
  \begin{ExSolution}                               % white rounded box
     \exstep{<math line>}{<annotation or empty>}   % per-line step, optional annotation
     ...
  \end{ExSolution}
\end{WorkedExample}
```

**Method blocks**
```
\begin{ExMethods}
  \exmethod{<Method 1 title>}{<content>}
  \exmethod{<Method 2 title>}{<content>}
\end{ExMethods}
```
Alternative: `\begin{ExMethodPair}` (two minipages, 49% / 49%).

**Outer box style `cp/example`**
```
enhanced, breakable, colback=cpLightBlue, colframe=cpBlue,
boxrule=0pt, frame hidden, sharp corners,
borderline north={1pt}{0pt}{cpBlue},
borderline south={1pt}{0pt}{cpBlue},
left=\cpBoxPad, right=\cpBoxPad, top=6mm, bottom=3mm,
overlay={\node[anchor=north west, fill=cpBlue, text=white,
   minimum height=\cpRectBadgeH, inner xsep=3mm, font=\bfseries\sffamily]
   at (frame.north west){Example~\thecpexample};}
```
- `\refstepcounter{cpexample}` at start; `\label{#2}`.
- Badge sits flush on the top-left corner (not overlapping), so extra `top=` padding is required.

**Solution box style `cp/solution`** (nested tcolorbox): `colback=white, boxrule=0pt, arc=2mm, left=3mm, right=3mm, top=2mm, bottom=2mm`.

**Two-column annotation layout**
- Left (0.60 of inner width): math steps, `\raggedright`, `aligned`-style rows.
- Right (0.40): annotation boxes in `cpCream` (thin border optional), `\footnotesize`.

**Recommended implementation: row-based with `tikzmark` / `zref-savepos` anchors**

`\exstep{<math>}{<annotation>}`:
1. Create a unique id via `\stepcounter{cpannot}`.
2. Left cell: `\parbox[t]{\cpExLeftW}{$\displaystyle <math>$\tikzmark{m-\thecpexample-\thecpannot}}`.
3. If `<annotation>` is non-empty, right cell: `\parbox[t]{\cpExRightW}{\cpAnnotBox{\tikzmark{a-\thecpexample-\thecpannot}<annotation>}}`.
4. Place the two cells in a `\par\noindent` row with `\hfill` or fixed `\hspace`, then `\vspace{2pt}`.
5. Draw the connector after the row:
   ```
   \begin{tikzpicture}[remember picture, overlay]
     \draw[cpOrange, line width=0.6pt]
       ([yshift=0.5ex]pic cs:m-N) -- ([yshift=0.5ex]pic cs:a-N);
     \fill[cpOrange] ([yshift=0.5ex]pic cs:m-N) circle (\cpDotR);
   \end{tikzpicture}
   ```
   - Dot at the math end (`•───`); line runs from the math line's right end to the annotation box's left edge.
   - To force a horizontal line, use the same y for both endpoints: `let \p1=(pic cs:m-N) in (\x1,\y1) -- (pic cs:a-N |- 0,\y1)`.
6. Needs `\usetikzlibrary{tikzmark}`; compile twice.

**Multiline math:** wrap in `aligned` inside the left parbox. For several annotated lines, call `\exstep` once per math line; group with `\exstepcont` (no vertical gap).

**Method headers:** `\cpMethodHeader{<text>}` = full-width cpOrange bar, white bold sans text, 5.5mm high, atop each method column. `ExMethodPair` = two `minipage`s at 0.485\linewidth with `\hfill`.

**Page breaks:** outer box `breakable`. Annotated rows unbreakable (`\parbox`/`\vbox`), with `\needspace` before.

### 3.6 ExerciseEnv (`cp-exercise.sty`)

**Signature**
```
\begin{ExerciseSet}[<opts>]{<title or empty>}   % opts: nocalc (bool)
  \begin{cpQuestions}
    \Q   <question text> \marks{<N>}
    \QP  <problem-solving question>     % P badge
    \QE  <question>                     % E badge
    \QEP <question>                     % E/P badge
    ...
  \end{cpQuestions}
\end{ExerciseSet}
```

**Heading:** `\cpExerciseHeader{\thechapter\Alph{cpexercise}}` = `\cpRectBadge` reading "Exercise 1A" (cpBlue) + full-width cpBlue underline rule (1pt).
- `\refstepcounter{cpexercise}`; `\setcounter{cpquestion}{0}`.
- Option `nocalc` adds banner `\cpNoCalc`: small TikZ crossed-calculator icon (`assets/nocalc.pdf` or drawn paths) + "In this exercise you should not use a calculator." in a cpBlue-outlined strip.

**Question numbering:** bold sans `\thecpquestion` in a `\hangindent=8mm` paragraph.

**Sub-items (`tasks`)**
```
\begin{tasks}[label=\alph*), label-width=1.2em, column-sep=4mm](2)
  \task ...
\end{tasks}
```
- Wrapper `\cpTasks{<cols>}{<content>}` sets the options (cols = 1, 2 or 3).
- Preset: `\settasks{counter-format=(tsk[a]), label-format=\bfseries}`.

**Margin badges (P / E / E/P)**
```
\cpMarginBadge{P}   % \llap{\cpPill[cpReviewOrange]{P}\hspace{2mm}}
```
- `\llap{<badge>\hspace{\cpPEEIndent}}` protrudes left of the text block, aligned to the first-line baseline via `\raisebox{-0.3ex}`.
- Badge colour: `cpReviewOrange` in review exercises; `cpBlue`/`cpOrange` in standard exercises as in the PDF.
- Shape: rounded rectangle `arc=1.5mm`, 6x5mm, white bold sans text.

**Marks:** `\marks{N}` = `\hfill\textbf{(N~mark\ifnum N>1 s\fi)}`, right-aligned, bold sans `\small`. For multi-part questions, `\marks` follows each `\task` (`\hfill` inside `tasks`, or `\ifcpmarks` logic).

**Callouts inside exercises:** use `\cpSideBySide` (§3.4 option 2).

### 3.7 ChallengeBox (`cp-boxes.sty`)

**Signature**
```
\begin{Challenge}[<optional n>]
  ...
\end{Challenge}
```

**Style `cp/challenge`**
```
enhanced, breakable, colback=cpPurpleFill, colframe=cpPurple,
boxrule=0.8pt, arc=1.5mm (or sharp, per PDF), width=\textwidth,
left=\cpBoxPad, right=\cpBoxPad, top=5mm, bottom=3mm,
overlay={\node[anchor=west, xshift=4mm, fill=cpPurple, text=white,
   rounded corners=\cpPillRad, minimum height=\cpPillH, inner xsep=3mm,
   font=\bfseries\sffamily\small] at (frame.north west){Challenge};}
```
Reuse `\cpPill[cpPurple]{Challenge}` so there is a single pill implementation.

### 3.8 Review Exercise (`cp-review.sty`)

```
\begin{ReviewExercise}{<chapter-range or number>}
```
- Header: `\cpRectBadge[cpReviewOrange]{Review exercise \thechapter}`.
- P/E/E-P margin badges use `cpReviewOrange` fill.
- Reuses `cpQuestions` machinery with `\cpSetBadgeColor{cpReviewOrange}`.

---

## 4. Cross-Cutting Implementation Rules

1. **Namespace:** internals use `\cp@` or `cp/` prefix; public API uses `cp` prefix.
2. **Build:** LuaLaTeX, two passes.
3. **tikzmark uniqueness:** ids always include both counters (`m-\thecpexample-\thecpannot`).
4. **Page-break safety**
   - `breakable` on example, key-point and challenge boxes.
   - `\vbox`/`\parbox` around each annotated row.
   - `\needspace{6\baselineskip}` before badge-bearing boxes.
5. **Overlay clipping:** use `overlay unbroken and first=...` (plus `overlay middle/last` where needed) so badges draw only on the first fragment of a broken box.
6. **Performance:** load TikZ libraries once in `cp-core.sty`; `\tcbuselibrary{skins,breakable,hooks}`; avoid `external`.
7. **Debug toggles:** package options `[debug]` (draws frames and tikzmarks), `[draft]` (disables images).
8. **Package options (`kvoptions`):** `chapterimage=<path>`, `nocalc=true|false`, `reviewcolor=<color>`, `a4=true|false` (A4 scaled geometry).
9. **Math defaults:** `\everymath{\displaystyle}` is NOT global; apply only inside `ExSolution` and exercise displays.
10. **Spacing contract:** all vertical gaps between components come from `\cpBoxSep`; components set no other `\vspace` except pill clearance.

---

## 5. Acceptance Criteria (global)
- Compiles with LuaLaTeX (two passes) with no errors and no overfull boxes inside components.
- Page size is 195x265mm; single full-width column.
- Verso/recto headers and blue tabs mirror correctly.
- Badges clear box edges by 0.5 x pill height; pills overlap box tops as specified.
- Worked-example connector lines are horizontal and end in a dot at the math side.
- Callouts wrap beside text (or fall back to side-by-side) without breaking layout.
- Colors match the HEX palette exactly.

---

## 6. Phased Hand-Off Prompts for the Coding AI

Execute in order; each phase must compile before moving on.

### Phase 1: Core
> Write `modules/cp-core.sty`. Load all packages listed in §1.2 in the given order. Define the 7 colors (§2.1), all `\newlength` tokens (§2.2), counters (§2.3), and the font setup (§1.3: LuaLaTeX with `fontspec`; fall back to `lmodern` under pdfLaTeX via `\ifluatex`/`\ifxetex`). Add `kvoptions` handling for the options in §4.8. Output only the `.sty` code. Test: compiles an empty document with correct page geometry (195x265mm).

### Phase 2: Badges
> Write `modules/cp-badges.sty`. Implement `\cpPill`, `\cpRectBadge`, `\cpTab`, `\cpDot`, and the tcolorbox style `cp/pill-overlay` (parameters: color, text), per §3.0. Pills must be rounded rectangles with white bold sans-serif text. Include a test file showing each primitive on a white page.

### Phase 3: Page styles
> Write `modules/cp-pagestyle.sty` per §3.1: the `cpmain` and `plain` fancyhdr styles; verso header `CHAPTER X`, recto header section title; blue page tabs at the outer-bottom corners, flush with the page edge. Redefine `\chaptermark` and `\sectionmark`. Verify with a 4-page test document.

### Phase 4: Sectioning and ChapterOpener
> Write `modules/cp-chapter.sty` per §3.2: `\cpSectionHeader` plus the titlesec redefinition of `\section` and `\subsection`; then `\cpChapterOpener` (key-value API) with the top half (title, huge chapter number, Objectives box with overlapping pill and `\cpLink`) and bottom half (full-bleed image, two floating white cards with pills and `\cpBack`). Everything is positioned in one `tikzpicture[remember picture, overlay]` relative to `current page`. Chapter counter and header marks must be updated.

### Phase 5: Boxes
> Write `modules/cp-boxes.sty` per §3.3, §3.4 and §3.7: `KeyPoint` (cream fill, top and bottom orange 1pt rules only, `\blacksquare` bullets), `cpCallout` with its five aliases (pill overlay, ~42% width) plus the `\cpSideBySide` helper and a `wrapfigure`-based placement mode, and `Challenge` (purple theme).

### Phase 6: WorkedExample
> Write `modules/cp-example.sty` per §3.5. Required: the outer `WorkedExample` box with the `Example N` badge, the nested white `ExSolution` box, the `\exstep{math}{annotation}` row macro that sets math at 60% and the cream annotation at 40% and draws the horizontal cpOrange `•───` connector using `tikzmark` + `tikzpicture[remember picture, overlay]` with matching y coordinates, and `ExMethodPair` with `\cpMethodHeader` bars. All tikzmark ids must be unique per example and step. Test with a 3-step example, one step without annotation, and one Method 1 / Method 2 pair.

### Phase 7: Exercises and Review
> Write `modules/cp-exercise.sty` and `modules/cp-review.sty` per §3.6 and §3.8: `ExerciseSet` (badge header, optional `nocalc` banner with a TikZ-drawn crossed-calculator icon), the `cpQuestions` environment with `\Q`, `\QP`, `\QE`, `\QEP` (left-margin `\llap` badges), `\cpTasks{cols}{...}` wrapping `tasks`, `\marks{N}`, and the `ReviewExercise` variant in `cpReviewOrange`.

### Phase 8: Integration and QA
> Write `pearson-cp1.sty` (loads the modules in order), `pearson-cp1.cls` (base `book`, `twoside`, `openany` off), and `test/sample.tex` containing one of each component: a chapter opener, 2 sections, a key point, 2 callouts, a worked example with annotations and a method pair, an exercise with P/E/E-P items and marks, and a challenge box. Compile with LuaLaTeX twice. List any deviations from the visual spec and fix them. Verify the §5 acceptance criteria.
