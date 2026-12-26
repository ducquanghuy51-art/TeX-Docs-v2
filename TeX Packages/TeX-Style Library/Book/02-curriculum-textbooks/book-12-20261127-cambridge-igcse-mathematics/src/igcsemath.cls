%% igcsemath.cls -- Milestone 1 (khung lop, options, thu tu nap). Khong chua thong so.
%%
%% GIA DINH (M1):
%%  A1. "pt" trong ho so dac ta la don vi PDF (1/72 in) = TeX `bp`.
%%  A2. ADR-05 = A (fallback neu thieu font ky hieu); ADR-26 = A (toan la chu van ban,
%%      KHONG nap unicode-math). Ca hai con cho nguoi dung duyet.
%%  A3. Duong dan font: dinh nghia \igcFontPath TRUOC \documentclass (mac dinh ./fonts/).
%%  A4. Kernel >= 2022-06 (dung \DeclareKeys/\ProcessKeyOptions), tuc TeX Live >= 2022.
\NeedsTeXFormat{LaTeX2e}[2022-06-01]
\ProvidesClass{igcsemath}[2026-11-27 v0.1 IGCSE mathematics coursebook (M1)]

\RequirePackage{iftex}
\ifluatex\else
  \ClassError{igcsemath}{LuaLaTeX is required}
    {Compile this document with lualatex.}%
  \expandafter\stop
\fi
\RequirePackage{etoolbox}

% --- options (M1: khai bao; phan lon duoc dung o M2..M7) ---
\newcommand\igc@badoption[1]{%
  \ClassWarningNoLine{igcsemath}{Option `#1' ignored: sizes come from TYP tokens}}
\newcommand\igc@nosupport[1]{%
  \ClassError{igcsemath}{Option `#1' is not supported}
    {The design is two-sided and has no draft mode.}}
\DeclareKeys[igcsemath]{
  proof        .if    = igc@proof,
  debuggrid    .if    = igc@debuggrid,
  links        .if    = igc@links,
  lrhbold      .if    = igc@lrhbold,
  wecolumn     .if    = igc@wecolumn,
  chaptercolor .store = \igc@opt@chaptercolor,
  examtint     .store = \igc@opt@examtint,
  10pt         .code  = \igc@badoption{10pt},
  11pt         .code  = \igc@badoption{11pt},
  12pt         .code  = \igc@badoption{12pt},
  oneside      .code  = \igc@nosupport{oneside},
  draft        .code  = \igc@nosupport{draft},
}
\providecommand\igc@opt@chaptercolor{}
\providecommand\igc@opt@examtint{}
\ProcessKeyOptions[igcsemath]

% --- lop co so (ADR-25): khong truyen tuy chon co chu ---
\PassOptionsToPackage{cmyk}{xcolor}
\LoadClass[twoside,openany]{book}

% --- thu tu nap co dinh (II.2) ---
\RequirePackage{igcse-tokens}
\RequirePackage{igcse-colors}
\RequirePackage{igcse-fonts}
\RequirePackage{igcse-geometry}
\RequirePackage{igcse-art}
\RequirePackage{igcse-pagestyles}
\RequirePackage{igcse-body}
\RequirePackage{igcse-lists}
\RequirePackage{igcse-sidenotes}
\RequirePackage{igcse-counters}
\RequirePackage{igcse-frontmatter}
\RequirePackage{igcse-headings}
\RequirePackage{igcse-boxes}
\RequirePackage{igcse-figures}
\RequirePackage{igcse-math}
\RequirePackage{igcse-questions}
\RequirePackage{igcse-boxes-we}
\RequirePackage{igcse-endchapter}

% hyperref CUOI CUNG va chi khi co option `links' (ADR-21); khong bookmark,
% khong khung quanh lien ket
\ifigc@links
  \RequirePackage[bookmarks=false,pdfborder={0 0 0}]{hyperref}
\fi

% ADR-15 (duyet, phuong an mac dinh): nen Exam luon la COL33
\ifdefempty\igc@opt@examtint{}{%
  \ClassWarningNoLine{igcsemath}{Option `examtint' has no effect: ADR-15
    keeps COL33 for every chapter}}

\endinput
