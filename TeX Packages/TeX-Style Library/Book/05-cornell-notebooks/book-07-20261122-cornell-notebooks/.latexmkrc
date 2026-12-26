# Cấu hình latexmk chuẩn cho dự án LaTeX Book Styles
$pdf_mode = 4; # 4 = lualatex, 5 = xelatex, 1 = pdflatex
$out_dir = 'build';
$aux_dir = 'build';
$recorder = 1;
$interaction = 'nonstopmode';
$halt_on_error = 1;

# Tự động thêm src/ và các thư mục con vào TEXINPUTS và LUAINPUTS
ensure_path('TEXINPUTS', './src//', './examples//');
ensure_path('LUAINPUTS', './src/lua//', './src//');
