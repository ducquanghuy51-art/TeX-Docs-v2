-- build-common.lua — dùng chung cho core và mọi styles/<tên>
checkengines = { "luatex" }
stdengine    = "luatex"
unpackexe    = "luatex"
typesetexe   = "lualatex"
typesetfiles = {}

sourcefiledir = "src"
testfiledir   = "testfiles"
docfiledir    = "src"

installfiles = { "*.cls", "*.sty", "*.lua" }
sourcefiles  = { "*.dtx", "lua/*.lua" }
unpackfiles  = { "*.ins" }

local function read_version()
  local f = assert(io.open(maindir .. "/VERSION", "r"))
  local ver, dt = f:read("a"):match("^(%S+)%s+(%d%d%d%d%-%d%d%-%d%d)")
  f:close()
  assert(ver, "VERSION must be '<semver> <YYYY-MM-DD>'")
  return ver, dt
end

packageversion, packagedate = read_version()

local function write_ins(dtxfiles)
  local lines = {
    "\\input docstrip.tex",
    "\\keepsilent",
    "\\askforoverwritefalse",
    "\\preamble",
    "Generated file. Edit the .dtx source instead.",
    "\\endpreamble",
    "\\generate{",
  }
  for _, dtx in ipairs(dtxfiles) do
    local stem = dtx:gsub("%.dtx$", "")
    local ext = (stem == "tsbook") and ".cls" or ".sty"
    lines[#lines + 1] = "  \\file{" .. stem .. ext .. "}{\\from{" .. dtx .. "}{code}}"
  end
  lines[#lines + 1] = "}"
  lines[#lines + 1] = "\\endbatchfile"
  local f = assert(io.open(unpackdir .. "/" .. module .. ".ins", "wb"))
  f:write(table.concat(lines, "\n"), "\n")
  f:close()
end

local function stamp_version()
  for _, glob in ipairs({ "*.cls", "*.sty" }) do
    for _, name in ipairs(filelist(unpackdir, glob)) do
      local path = unpackdir .. "/" .. name
      local f = assert(io.open(path, "rb"))
      local text = f:read("a")
      f:close()
      text = text:gsub("@VERSION@", packageversion):gsub("@DATE@", packagedate)
      f = assert(io.open(path, "wb"))
      f:write(text)
      f:close()
    end
  end
end

local default_unpack = bundleunpack
function bundleunpack(sourcedirs, sources)
  local saved = unpackfiles
  unpackfiles = {}
  local err = default_unpack(sourcedirs, sources)
  unpackfiles = saved
  if err ~= 0 then return err end
  local dtxfiles = filelist(unpackdir, "*.dtx")
  table.sort(dtxfiles)
  write_ins(dtxfiles)
  err = run(unpackdir, unpackexe .. " -interaction=batchmode " .. module .. ".ins > " .. os_null)
  if err ~= 0 then return err end
  stamp_version()
  if direxists(sourcefiledir .. "/lua") then
    err = cp("*.lua", sourcefiledir .. "/lua", unpackdir)
    if err ~= 0 then return err end
  end
  return 0
end

if usescore then
  local coredir = maindir .. "/core"
  checkdeps = { coredir }
  typesetdeps = { coredir }
  function checkinit_hook()
    for _, glob in ipairs(installfiles) do
      local err = cp(glob, coredir .. "/build/unpacked", testdir)
      if err ~= 0 then return err end
    end
    return 0
  end
else
  local plaindir = maindir .. "/styles/plain"
  function checkinit_hook()
    if direxists(sourcefiledir .. "/lua") then
      local err = cp("*.lua", sourcefiledir .. "/lua", testdir)
      if err ~= 0 then return err end
    end
    if direxists(plaindir .. "/build/unpacked") then
      local err = cp("*.sty", plaindir .. "/build/unpacked", testdir)
      if err ~= 0 then return err end
    end
    return 0
  end
end
