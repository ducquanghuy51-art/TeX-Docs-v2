-- build.lua : hoi quy l3build cho vnsolmanual (bo kiem thu chinh la tests\*.ps1; day la phan chay duoc
-- bang `l3build check` o moi nen tang). Chi kiem logic macro chuan hoa/dang ky; ban in hinh anh do tests\visual.ps1.
module       = "vnsolmanual"
sourcefiles  = {"vnsolmanual.sty"}
installfiles = {"vnsolmanual.sty"}
docfiledir   = "."
docfiles     = {"vnsolmanual-doc.tex", "demo_vnsolmanual.tex"}
typesetfiles = {"vnsolmanual-doc.tex"}
checkengines = {"pdftex"}
stdengine    = "pdftex"
checkruns    = 2
-- gioi han: bo qua dong log do font/goi sinh ra (l3build da loc phan lon)
