% ib-physics.cls -- Giai doan 1-12: core, colors, fonts, geometry, pagestyle,
% spacing, headings, lists, margin, captions, boxes, math,
% tables, figures, plots, openers, toc, exam, refmatter, answers, compat
\NeedsTeXFormat{LaTeX2e}[2022-06-01]
\ProvidesClass{ib-physics}[2026-11-28 v1.0 IB Physics (phase 12)]

% tuy chon cua IB chuyen sang ibp-core; phan con lai sang book
\DeclareOption{compat-source}{\PassOptionsToPackage{compat-source}{ibp-core}}
\DeclareOption{draftgrid}{\PassOptionsToPackage{draftgrid}{ibp-core}}
\DeclareOption*{%
  \expandafter\ib@splitopt\CurrentOption=\@nil}
\def\ib@splitopt#1=#2\@nil{%
  \def\ib@key{#1}\def\ib@rest{#2}%
  \ifx\ib@rest\@empty
    \PassOptionsToClass{\CurrentOption}{book}%
  \else
    \PassOptionsToPackage{\CurrentOption}{ibp-core}%
  \fi}
\ProcessOptions\relax

% openany: GR-13
\PassOptionsToPackage{fleqn}{amsmath}
\LoadClass[twoside,openany]{book}

\RequirePackage{ibp-core}
\RequirePackage{ibp-colors}
\RequirePackage{ibp-geometry}
\RequirePackage{ibp-fonts}
\RequirePackage{ibp-pagestyle}
\RequirePackage{ibp-spacing}
\RequirePackage{ibp-headings}
\RequirePackage{ibp-lists}
\RequirePackage{ibp-margin}
\RequirePackage{ibp-captions}
\RequirePackage{ibp-boxes}
\RequirePackage{ibp-math}
\RequirePackage{ibp-tables}
\RequirePackage{ibp-figures}
\RequirePackage{ibp-plots}
\RequirePackage{ibp-openers}
\RequirePackage{ibp-toc}
\RequirePackage{ibp-exam}
\RequirePackage{ibp-refmatter}
\RequirePackage{ibp-answers}
\RequirePackage{ibp-compat}

\pagestyle{ibmain}
\AtBeginDocument{\normalfont\normalsize\ibRagged}
\endinput
