\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{pearson-cp1}[2026/11/05 Pearson Edexcel CP1 Document Class]

% Keep book's 10pt foundation; the package owns the exact size ladder.
\DeclareOption{10pt}{\PassOptionsToPackage{fontsize=10}{pearson-cp1}}
\DeclareOption{10.5pt}{\PassOptionsToPackage{fontsize=10.5}{pearson-cp1}}
\DeclareOption{11pt}{\PassOptionsToPackage{fontsize=11}{pearson-cp1}}
\DeclareOption{12pt}{\PassOptionsToPackage{fontsize=12}{pearson-cp1}}
\DeclareOption*{\PassOptionsToPackage{\CurrentOption}{pearson-cp1}}
\ProcessOptions*\relax

\LoadClass[10pt,twoside,openany]{book}
\RequirePackage{pearson-cp1}

\endinput
