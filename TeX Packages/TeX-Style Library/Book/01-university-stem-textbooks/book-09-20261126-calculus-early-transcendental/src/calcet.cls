%% calcet.cls -- Calculus: Early Transcendentals 10e (reproduction class)
%% Milestone M1: class frame, options, tokens, fonts.  Engine: LuaLaTeX (XeLaTeX compatible).
\NeedsTeXFormat{LaTeX2e}[2022-11-01]
\ProvidesClass{calcet}[2026/11/26 v0.1.0 calcet class (M1)]

\RequirePackage{etoolbox}
\RequirePackage{iftex}
\ifLuaTeX\else\ifXeTeX\else
  \ClassError{calcet}{LuaLaTeX or XeLaTeX is required}{Compile with lualatex (preferred) or xelatex.}
\fi\fi

%% ---- option store (defaults) ----
\def\calcet@opt@mode{}        % print | screen   (default print)
\def\calcet@opt@draft{off}
\def\calcet@opt@side{two}     % one | two
\def\calcet@opt@solutions{on}
\def\calcet@opt@fonts{libre}  % libre | licensed
\def\calcet@opt@math{termes}  % termes | stix
\def\calcet@opt@lang{english} % english | vietnamese
\def\calcet@opt@grid{off}
\def\calcet@opt@trim{none}    % none | crop
\def\calcet@opt@exset{flow}   % flow | newpage

\newcommand\calcet@setmode[1]{%
  \ifdefempty\calcet@opt@mode{\def\calcet@opt@mode{#1}}{%
    \ifdefstring\calcet@opt@mode{#1}{}{%
      \ClassError{calcet}{Options `print' and `screen' are mutually exclusive}%
        {Use only one of them.}}}}
\DeclareOption{print}{\calcet@setmode{print}}
\DeclareOption{screen}{\calcet@setmode{screen}}
\DeclareOption{draft}{\def\calcet@opt@draft{on}}
\DeclareOption{final}{\def\calcet@opt@draft{off}}
\DeclareOption{oneside}{\def\calcet@opt@side{one}}
\DeclareOption{twoside}{\def\calcet@opt@side{two}}
\DeclareOption{solutions}{\def\calcet@opt@solutions{on}}
\DeclareOption{solutions=on}{\def\calcet@opt@solutions{on}}
\DeclareOption{solutions=off}{\def\calcet@opt@solutions{off}}
\DeclareOption{fonts=libre}{\def\calcet@opt@fonts{libre}}
\DeclareOption{fonts=licensed}{\def\calcet@opt@fonts{licensed}}
\DeclareOption{math=termes}{\def\calcet@opt@math{termes}}
\DeclareOption{math=stix}{\def\calcet@opt@math{stix}}
\DeclareOption{lang=english}{\def\calcet@opt@lang{english}}
\DeclareOption{lang=vietnamese}{\def\calcet@opt@lang{vietnamese}}
\DeclareOption{grid=on}{\def\calcet@opt@grid{on}}
\DeclareOption{grid=off}{\def\calcet@opt@grid{off}}
\DeclareOption{trim=none}{\def\calcet@opt@trim{none}}
\DeclareOption{trim=crop}{\def\calcet@opt@trim{crop}}
\DeclareOption{exset=flow}{\def\calcet@opt@exset{flow}}
\DeclareOption{exset=newpage}{\def\calcet@opt@exset{newpage}}
\DeclareOption*{\ClassWarning{calcet}{Unknown option `\CurrentOption' ignored}}
\ProcessOptions\relax
\ifdefempty\calcet@opt@mode{\def\calcet@opt@mode{print}}{}
%% `draft' is also a global class option that hyperref obeys by switching all links off: keep them (BUG-25)
\ifdefstring\calcet@opt@draft{on}{\PassOptionsToPackage{final}{hyperref}}{}

%% ---- option clashes: pass BEFORE any package is loaded (ADR-22, II.2) ----
\ifdefstring\calcet@opt@mode{screen}{%
  \PassOptionsToPackage{table,rgb}{xcolor}%
  \PassOptionsToPackage{colorlinks,linkcolor=calcet-blue,urlcolor=calcet-blue,citecolor=calcet-blue}{hyperref}%
}{%
  \PassOptionsToPackage{table,cmyk}{xcolor}%
  \PassOptionsToPackage{hidelinks}{hyperref}%
}

%% ---- base class (GR-03: two-sided, new chapters on odd pages) ----
\ifdefstring\calcet@opt@side{one}{%
  \LoadClass[10pt,oneside,openright]{book}%
}{%
  \LoadClass[10pt,twoside,openright]{book}%
}

%% ---- layered modules, in II.2 order ----
\RequirePackage{calcet-tokens}   % L0  SSOT: colours, sizes, typography specs
\RequirePackage{calcet-fonts}    % L0  font families, TYP-* switches, math font
\RequirePackage{calcet-layout}   % L1  geometry, parity, paragraph shape (M2)
\RequirePackage{calcet-primitives}% L1  layer queue, rules, squares, triangles (M2)
\RequirePackage{calcet-pagestyles}% L1  CMP-02/03/24 (M2)
\RequirePackage{calcet-hierarchy}% L2  sections, sub-sections, run-in, bullets (M3)
\RequirePackage{calcet-opener}   % L2  chapter / front-matter openers (M3)
\RequirePackage{calcet-frontmatter}% L2 reviewers, wide paragraphs (M3)
\RequirePackage{calcet-icons}    % L2  STR-06 icons (M4)
\RequirePackage{calcet-toc}      % L2  table of contents (M4)
\RequirePackage{calcet-counters}% L2  counters (M5)
\RequirePackage{calcet-boxes}    % L2  boxes (M5)
\RequirePackage{calcet-math}     % L2  display math (M6)
\RequirePackage{calcet-floats}   % L2  tables / figures (M6)
\RequirePackage{calcet-graphics} % L2  TikZ styles, graphpanel (M6)
\RequirePackage{calcet-exercises} % L3  exercise blocks (M7)
\RequirePackage{calcet-helpers}  % L5  small public API (skeleton in M1)
\RequirePackage{calcet-compat}   % L5  hyperref/bookmark/cleveref (loaded last)
\RequirePackage{calcet-unified-api}% L6 Unified Book* API adapter

\ClassInfo{calcet}{mode=\calcet@opt@mode, side=\calcet@opt@side, fonts=\calcet@opt@fonts,
  math=\calcet@opt@math, lang=\calcet@opt@lang}
\endinput
