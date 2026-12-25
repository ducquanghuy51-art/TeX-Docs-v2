-- build-common.lua — dùng chung cho core và mọi styles/<tên>
checkengines = { "luatex" }
stdengine    = "luatex"

sourcefiledir = "src"
testfiledir   = "testfiles"
docfiledir    = "src"

installfiles = { "**/*.cls", "**/*.sty", "**/*.lua" }
sourcefiles  = { "*.dtx", "lua/*.lua" }
unpackfiles  = { "*.dtx" }

if usescore then
  checkdeps = { maindir .. "/core" }
  typesetdeps = { maindir .. "/core" }
end
