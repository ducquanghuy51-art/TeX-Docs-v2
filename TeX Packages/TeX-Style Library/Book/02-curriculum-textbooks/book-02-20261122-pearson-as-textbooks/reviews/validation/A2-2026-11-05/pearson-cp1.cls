\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{pearson-cp1}[2026/11/05 Pearson Edexcel CP1 Document Class]

\DeclareOption*{\PassOptionsToPackage{\CurrentOption}{pearson-cp1}}
\ProcessOptions\relax

\LoadClass[10pt,twoside,openany]{book}
\RequirePackage{pearson-cp1}

\endinput
