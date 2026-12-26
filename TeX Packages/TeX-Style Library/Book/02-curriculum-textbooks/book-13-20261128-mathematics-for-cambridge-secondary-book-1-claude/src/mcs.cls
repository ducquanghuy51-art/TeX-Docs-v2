% mcs.cls — class sách Toán trung học. Đặc tả: design/master-spec.md.
\NeedsTeXFormat{LaTeX2e}[2022/06/01]
\ProvidesClass{mcs}[2026/11/29 v0.1 mcs textbook class]

\RequirePackage{iftex}
\RequireLuaTeX % ADR-001

% Khổ giấy (ADR-003). 210x275 là khổ làm việc; khổ in thật chưa kiểm chứng.
\newcommand*\mcs@paperw{210mm}
\newcommand*\mcs@paperh{275mm}
\DeclareKeys[mcs/class]{
  trim .choice:,
  trim/210x275 .code:n = {\def\mcs@paperw{210mm}\def\mcs@paperh{275mm}},
  trim/195x255 .code:n = {\def\mcs@paperw{195mm}\def\mcs@paperh{255mm}},
}
\ProcessKeyOptions[mcs/class]

\LoadClass[10pt,twoside,openany]{book}

\setlength\paperwidth{\mcs@paperw}
\setlength\paperheight{\mcs@paperh}

\RequirePackage{mcs-core}

% GEO-TEXT, GEO-BODY. Toạ độ dọc neo từ mép trên.
\RequirePackage{geometry}
\geometry{
  paperwidth=\mcs@paperw, paperheight=\mcs@paperh,
  inner=\mcsD{geo/inner}, outer=\mcsD{geo/outer},
  top=\mcsD{geo/body-top},
  textheight=\dimexpr\mcsD{geo/body-bottom}-\mcsD{geo/body-top}\relax,
  headheight=0pt, headsep=0pt, marginparwidth=0pt, marginparsep=0pt,
}
\setlength\topskip{\dimexpr\mcsD{geo/first-baseline}-\mcsD{geo/body-top}\relax}

\RequirePackage{mcs-pagedeco}
\RequirePackage{mcs-headings}
\RequirePackage{mcs-toc}
\RequirePackage{mcs-lists}
\RequirePackage{mcs-math-figures}
\RequirePackage{mcs-exercises}
\RequirePackage{mcs-boxes}
\RequirePackage{mcs-opener}
\RequirePackage{mcs-index}

\endinput
