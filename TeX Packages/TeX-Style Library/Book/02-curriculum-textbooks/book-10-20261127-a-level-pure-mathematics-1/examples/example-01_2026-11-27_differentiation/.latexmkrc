# Chạy trong thư mục ví dụ này:  latexmk differentiation.tex
$pdf_mode = 4;                      # lualatex
$lualatex = 'lualatex -interaction=nonstopmode -halt-on-error %O %S';
$out_dir  = 'build';
ensure_path('TEXINPUTS', '../../alevelpm1/');
ensure_path('TEXINPUTS', '../../alevelpm1/sty//');
ensure_path('LUAINPUTS', '../../alevelpm1/lua//');
