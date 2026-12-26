#!/usr/bin/env texlua
-- test-m6-sort.lua -- unit tests of tools/igm-index.lua (blueprint III-M6: sorting data and
-- the table of range cases).   texlua test-m6-sort.lua path/to/igm-index.lua
local M = dofile(arg[1])
local passed, total = 0, 0
local function check(name, ok, detail)
  total = total + 1
  if ok then passed = passed + 1 end
  print((ok and '[PASS] ' or '[FAIL] ') .. name .. (detail and ('  -- ' .. detail) or ''))
end

-- ------------------------------------------------------------------ MIC-16: ranges
for _, c in ipairs({
  { '13', '14', '14' }, { '115', '117', '17' }, { '310', '311', '11' }, { '127', '128', '8' },
  { '105', '106', '6' }, { '98', '102', '102' }, { '185', '186', '6' }, { '257', '263', '63' },
  { '4', '5', '5' }, { '19', '21', '21' }, { '119', '120', '20' }, { '112', '113', '13' },
  { '21', '22', '2' }, { '1008', '1013', '13' }, { '8', '9', '9' }, { 'iv', 'v', 'v' },
}) do
  local got = M.abbreviate(c[1], c[2])
  check('range ' .. c[1] .. '-' .. c[2] .. ' ends as ' .. c[3], got == c[3], got)
end

local function list(spec)
  local records, warnings = {}, {}
  for token in spec:gmatch('%S+') do
    local kind, page = token:match('^(%a+):(.+)$')
    records[#records + 1] = { kind = kind or 'page', page = page or token }
  end
  return M.pages(records, function(w) warnings[#warnings + 1] = w end, 'x'), #warnings
end
for _, c in ipairs({
  { 'following pages stay apart', '10 11', '10, 11', 0 },
  { 'a marked range is abbreviated', 'begin:115 end:117 163', '115--17, 163', 0 },
  { 'pages are put in order and repeats dropped', '37 5 37 5', '5, 37', 0 },
  { 'a page inside a range is absorbed', '5 begin:4 end:8 6', '4--8', 0 },
  { 'overlapping ranges join', 'begin:4 end:6 begin:5 end:9', '4--9', 0 },
  { 'a page next to a range stays', 'begin:4 end:5 6', '4--5, 6', 0 },
  { 'a range on one page is one page', 'begin:7 end:7', '7', 0 },
  { 'roman pages come first', '3 v iv', 'iv, v, 3', 0 },
  { 'no range joins roman and arabic', 'begin:v end:3', 'v, 3', 1 },
  { 'a range never closed is a page, with a warning', 'begin:12', '12', 1 },
  { 'an end without a start is a page, with a warning', 'end:12', '12', 1 },
}) do
  local got, warned = list(c[2])
  check(c[1], got == c[3] and warned == c[4], got .. ' / ' .. warned .. ' warnings')
end

-- ------------------------------------------------------------------ MIC-18: main entries
local STOP = {}
for w in ('of in a an the between at by with from within'):gmatch('%S+') do STOP[w] = true end
local function in_order(name, items, key)
  local copy = {}
  for i = #items, 1, -1 do copy[#copy + 1] = items[i] end
  table.sort(copy, function(a, b) return key(a) < key(b) end)
  check(name, table.concat(copy, ' | ') == table.concat(items, ' | '), table.concat(copy, ' | '))
end
local function main_key(s) return (M.key(s)) end
local function sub_key(s) return (M.subkey(s, STOP)) end
in_order('blueprint test 3: right-angled triangles, hypotenuse rule, right angles',
  { 'right-angled triangles', 'right angle–hypotenuse–side', 'right angles' }, main_key)
in_order('blueprint test 3: acute-angled before acute angles',
  { 'acute-angled triangles', 'acute angles' }, main_key)
in_order('words in brackets do not count', { 'sine curve', 'sine (sin) ratio', 'sine rule' },
  function(s) return (M.key(s)) end)
in_order('case, spaces and TeX commands do not count',
  { 'nth term', '\\textit{n}th triangle number', 'Number line', 'numbers' }, main_key)
in_order('maths signs do not count', { '$x$-axis', 'xylem' }, main_key)
in_order('MIC-19: leading prepositions and articles of sub-entries are passed over',
  { 'in a triangle', 'of a turn', 'between two walls', 'at the zoo' },
  function(s) return (M.subkey(s, STOP)) end)
check('a sub-entry that is only a listed word keeps it', sub_key('within') == 'within', sub_key('within'))
check('an entry that is all in brackets keeps its letters', main_key('(pi)') == 'pi', main_key('(pi)'))
check('Latin accents sort as the plain letter', main_key('Poincaré') == 'poincare', main_key('Poincaré'))
local _, unknown = M.key('đường thẳng')
check('Vietnamese is reported as not sortable', unknown == true)

-- ------------------------------------------------------------------ the whole step
local function record(kind, display, sort, extra, page)
  return '\\indexentry{{' .. kind .. '}{' .. display .. '}{' .. (sort or '') .. '}{' .. (extra or '') .. '}}{' .. page .. '}'
end
local lines = {
  record('config', 'of in a an the between at by with from within', '', '', '0'),
  record('see', 'area', '', 'surface area', '9'),
  record('page', 'area!of a circle', '', '', '290'),
  record('page', 'area', '', '', '285'),
  record('page', 'area!between curves', '', '', '12'),
  record('page', '2-D shapes', '', '', '3'),
  record('page', 'zero', '', '', '1'),
  record('page', '$\\pi$ (pi)', 'pi', '', '286'),
  record('page', 'Gauss, Carl Friedrich', '', '', '503'),
}
local out, warnings, errors = M.build(lines)
local want = table.concat({
  '\\begin{igmindex}',
  '\\igmidxletter{\\igmidxnumbers}', '\\igmidxmain{2-D shapes}{3}',
  '\\igmidxletter{A}', '\\igmidxmain{area}{285}', '\\igmidxsub{of a circle}{290}',
  '\\igmidxsub{between curves}{12}', '\\igmidxsee{surface area}',
  '\\igmidxletter{G}', '\\igmidxmain{Gauss, Carl Friedrich}{503}',
  '\\igmidxletter{P}', '\\igmidxmain{$\\pi$ (pi)}{286}',
  '\\igmidxletter{Z}', '\\igmidxmain{zero}{1}',
  '\\end{igmindex}' }, '\n')
check('groups: Numbers first, empty letters left out, see-also last in its group',
  table.concat(out, '\n') == want and #warnings == 0 and #errors == 0,
  table.concat(out, ' / ') .. ' ' .. table.concat(warnings, ';') .. table.concat(errors, ';'))
local again = M.build({ lines[1], lines[9], lines[8], lines[7], lines[6], lines[5], lines[4], lines[3], lines[2] })
check('the output does not depend on the order of the records', table.concat(again, '\n') == want)
local _, _, three = M.build({ record('page', 'a!b!c', '', '', '1') })
check('three levels are an error', #three == 1)
local _, _, bad = M.build({ '\\indexentry{plain}{3}' })
check('a record of another form is an error', #bad == 1)
local _, foreign = M.build({ record('page', 'đường thẳng', '', '', '1') })
check('an unsortable entry gives a warning', #foreign == 1, table.concat(foreign, ';'))
local keyed, none = M.build({ record('page', 'đường thẳng', 'duong thang', '', '1') })
check('with a sort key the warning goes, the entry stands under its letter',
  #none == 0 and keyed[2] == '\\igmidxletter{D}', keyed[2])
local empty = M.build({ lines[1] })
check('no entries: an empty file', #empty == 0)

print(string.format('\nunit: %d/%d passed', passed, total))
os.exit(passed == total and 0 or 1)
