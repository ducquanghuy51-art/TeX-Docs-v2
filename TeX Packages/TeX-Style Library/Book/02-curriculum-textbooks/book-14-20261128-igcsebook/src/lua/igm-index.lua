#!/usr/bin/env texlua
-- igm-index.lua -- turns the .idx file of an igcsebook document into its .ind file
-- (ADR-19, MIC-16, MIC-18, MIC-19, CMP-33..35).
--
--   texlua igm-index.lua job.idx [-o job.ind]
--
-- A record of the .idx file is  \indexentry{{kind}{display}{sort}{extra}}{page}
--   kind    page | begin | end | see | config
--   display the entry, 'main' or 'main!sub'
--   sort    empty, or explicit sort keys, level by level ('main!sub'; one key alone is
--           for the last level)
--   extra   the target of a 'see also'
-- The one 'config' record carries the words ignored at the start of a sub-entry: the list
-- is a token of igm-tokens.sty, so this file holds no copy of it.
--
-- What it does not do: it has no collation for Vietnamese or other letters outside the
-- table below. Such an entry is reported; give it an explicit sort key.

local M = {}

-- ------------------------------------------------------------------ sort keys
-- Latin letters with accents that are sorted as their base letter
local BASE = {}
for base, group in pairs({
  a = 'àáâãäåÀÁÂÃÄÅ', c = 'çÇ', e = 'èéêëÈÉÊË', i = 'ìíîïÌÍÎÏ', n = 'ñÑ',
  o = 'òóôõöøÒÓÔÕÖØ', u = 'ùúûüÙÚÛÜ', y = 'ýÿÝ' }) do
  for _, code in utf8.codes(group) do BASE[code] = base end
end

-- letters this script cannot place (Latin Extended, among them the Vietnamese letters)
local function foreign_letter(code)
  return (code >= 0x100 and code <= 0x24F) or (code >= 0x1E00 and code <= 0x1EFF)
      or code == 0xD0 or code == 0xF0 or code == 0xDE or code == 0xFE or code == 0xDF
      or code == 0xC6 or code == 0xE6
end

-- the words of a TeX string, with commands, math signs and braces taken out
local function plain(text)
  text = text:gsub('\\[%a@]+%s*', ''):gsub('\\.', ''):gsub('[{}$]', ''):gsub('~', ' ')
  return text
end

-- words in round brackets do not count: 'sine (sin) ratio' sorts as 'sine ratio' (read off
-- the sample, where every such pair needs it). An entry that is all brackets keeps them.
local function unbracketed(text)
  local rest = text:gsub('%b()', ' ')
  if plain(rest):match('%w') then return rest end
  return text
end

-- MIC-18: letter by letter; spaces, hyphens, dashes, other signs and case do not count
function M.key(text)
  local out, unknown = {}, false
  for _, code in utf8.codes(plain(unbracketed(text))) do
    if code < 128 then
      local c = string.char(code)
      if c:match('%w') then out[#out + 1] = c:lower() end
    elseif BASE[code] then
      out[#out + 1] = BASE[code]
    elseif foreign_letter(code) then
      unknown = true
    end
  end
  return table.concat(out), unknown
end

-- MIC-19: the words in 'stop' do not count at the start of a sub-entry
function M.subkey(text, stop)
  local words = {}
  for word in plain(unbracketed(text)):gmatch('%S+') do words[#words + 1] = word end
  local first = 1
  while first < #words and stop[words[first]:lower()] do first = first + 1 end
  return M.key(table.concat(words, ' ', first))
end

-- ------------------------------------------------------------------ page numbers
-- MIC-16: the end of a range drops the figures it shares with the start; in the teens of
-- any hundred two figures stay (13-14, 115-17, 310-11, but 127-8 and 105-6)
function M.abbreviate(from, to)
  if not (from:match('^%d+$') and to:match('^%d+$')) then return to end
  if #from ~= #to or tonumber(to) <= tonumber(from) then return to end
  local i = 1
  while i < #to and from:sub(i, i) == to:sub(i, i) do i = i + 1 end
  local last_two = tonumber(to:sub(-2))
  if #to >= 2 and last_two >= 10 and last_two <= 19 then i = math.min(i, #to - 1) end
  return to:sub(i)
end

local ROMAN = { i = 1, v = 5, x = 10, l = 50, c = 100, d = 500, m = 1000 }

-- class (1 roman, 2 arabic, 3 anything else) and value of a page number
function M.page(text)
  if text:match('^%d+$') then return 2, tonumber(text) end
  local lower = text:lower()
  if lower ~= '' and lower:match('^[ivxlcdm]+$') then
    local total, before = 0, 0
    for i = #lower, 1, -1 do
      local v = ROMAN[lower:sub(i, i)]
      if v < before then total = total - v else total = total + v; before = v end
    end
    return 1, total
  end
  return 3, 0
end

local function earlier(a, b)
  if a.class ~= b.class then return a.class < b.class end
  if a.value ~= b.value then return a.value < b.value end
  return a.text < b.text
end

local function mark(text)
  local class, value = M.page(text)
  return { class = class, value = value, text = text }
end

-- the page list of one entry. Ranges come only from 'begin' and 'end' records: pages that
-- merely follow each other stay apart, as in the sample ('10, 11' beside '5-6').
function M.pages(records, warn, name)
  local spans, open = {}, nil
  local function single(m) spans[#spans + 1] = { from = m, to = m } end
  for _, r in ipairs(records) do
    local m = mark(r.page)
    if r.kind == 'begin' then
      if open then warn("a range of '" .. name .. "' is opened twice"); single(open) end
      open = m
    elseif r.kind == 'end' then
      if not open then
        warn("a range of '" .. name .. "' ends without a start"); single(m)
      elseif open.class ~= m.class or earlier(m, open) then
        warn("a range of '" .. name .. "' joins pages that cannot be joined"); single(open); single(m)
      else
        spans[#spans + 1] = { from = open, to = m }
      end
      open = nil
    else
      single(m)
    end
  end
  if open then warn("a range of '" .. name .. "' is never closed"); single(open) end
  table.sort(spans, function(a, b)
    if earlier(a.from, b.from) then return true end
    if earlier(b.from, a.from) then return false end
    return earlier(b.to, a.to)
  end)
  local kept = {}
  for _, s in ipairs(spans) do
    local last = kept[#kept]
    local range = last and (last.from.text ~= last.to.text or s.from.text ~= s.to.text)
    if last and last.from.class == s.from.class and
       ((s.from.text == last.from.text and s.to.text == last.to.text) or
        (range and s.from.class < 3 and s.from.value <= last.to.value)) then
      if earlier(last.to, s.to) then last.to = s.to end
    else
      kept[#kept + 1] = { from = s.from, to = s.to }
    end
  end
  local out = {}
  for _, s in ipairs(kept) do
    if s.from.text == s.to.text then out[#out + 1] = s.from.text
    else out[#out + 1] = s.from.text .. '--' .. M.abbreviate(s.from.text, s.to.text) end
  end
  return table.concat(out, ', ')
end

-- ------------------------------------------------------------------ reading the records
-- the group that starts at position i: its content and the position after it
local function group(s, i)
  if s:sub(i, i) ~= '{' then return nil end
  local depth, j = 0, i
  while j <= #s do
    local c = s:sub(j, j)
    if c == '\\' then j = j + 1
    elseif c == '{' then depth = depth + 1
    elseif c == '}' then
      depth = depth - 1
      if depth == 0 then return s:sub(i + 1, j - 1), j + 1 end
    end
    j = j + 1
  end
  return nil
end

local function trim(s) return (s:gsub('^%s+', ''):gsub('%s+$', ''):gsub('%s+', ' ')) end

-- 'a!b' cut at the exclamation marks that stand outside braces
function M.levels(text)
  local out, depth, from, i = {}, 0, 1, 1
  while i <= #text do
    local c = text:sub(i, i)
    if c == '\\' then i = i + 1
    elseif c == '{' then depth = depth + 1
    elseif c == '}' then depth = depth - 1
    elseif c == '!' and depth == 0 then
      out[#out + 1] = trim(text:sub(from, i - 1)); from = i + 1
    end
    i = i + 1
  end
  out[#out + 1] = trim(text:sub(from))
  return out
end

function M.parse(line)
  local body = line:match('^\\indexentry%s*(.*)$')
  if not body then return nil end
  local payload, after = group(body, 1)
  if not payload then return nil end
  local page = group(body, after)
  if not page then return nil end
  local fields, i = {}, 1
  while i <= #payload do
    local field, j = group(payload, i)
    if not field then return nil end
    fields[#fields + 1] = field
    i = j
  end
  if #fields ~= 4 then return nil end
  return { kind = fields[1], display = fields[2], sort = fields[3], extra = fields[4], page = page }
end

-- ------------------------------------------------------------------ building the index
local function order(a, b)
  if a.key ~= b.key then return a.key < b.key end
  return a.display < b.display
end

local function sorted(map)
  local list = {}
  for _, v in pairs(map) do list[#list + 1] = v end
  table.sort(list, order)
  return list
end

-- lines: the lines of the .idx file. Returns the lines of the .ind file, the warnings and
-- the errors.
function M.build(lines)
  local warnings, errors, records, stop = {}, {}, {}, {}
  local function warn(text) warnings[#warnings + 1] = text end
  for number, line in ipairs(lines) do
    line = line:gsub('\r$', '')
    if line ~= '' then
      local r = M.parse(line)
      if not r then errors[#errors + 1] = 'line ' .. number .. ' is not a record of igm-index'
      elseif r.kind == 'config' then
        for word in r.display:gmatch('[^%s,]+') do stop[word:lower()] = true end
      else records[#records + 1] = r end
    end
  end

  local mains = {}
  local function node(map, display, given, level)
    local entry = map[display]
    if not entry then
      local key, unknown
      if level == 1 then key, unknown = M.key(display) else key, unknown = M.subkey(display, stop) end
      entry = { display = display, key = key, unknown = unknown, records = {}, subs = {}, sees = {} }
      map[display] = entry
    end
    if given and given ~= '' then
      local key = M.key(given)
      if entry.given and entry.given ~= key then warn("'" .. display .. "' has two different sort keys") end
      entry.given, entry.key, entry.unknown = key, key, false
    end
    return entry
  end

  for _, r in ipairs(records) do
    local names = M.levels(r.display)
    local keys = r.sort == '' and {} or M.levels(r.sort)
    if #names > 2 then
      errors[#errors + 1] = "'" .. r.display .. "' has more than two levels (CMP-33)"
    else
      local function given(level)
        if #keys == #names then return keys[level] end
        if #keys == 1 and level == #names then return keys[1] end
        return nil
      end
      local entry = node(mains, names[1], given(1), 1)
      if #names == 2 then entry = node(entry.subs, names[2], given(2), 2) end
      if r.kind == 'see' then
        local target = trim(r.extra)
        entry.sees[target] = { display = target, key = (M.key(target)) }
      else
        entry.records[#entry.records + 1] = r
      end
    end
  end

  local function report(entry)
    if entry.unknown then
      warn("'" .. entry.display .. "' has letters this script cannot sort: give it an explicit sort key")
    elseif entry.key == '' then
      warn("'" .. entry.display .. "' has no letter or figure to sort by")
    end
  end

  local out, heading = { '\\begin{igmindex}' }, nil
  for _, main in ipairs(sorted(mains)) do
    report(main)
    local first = main.key:sub(1, 1)
    local letter = first:match('%a') and first:upper() or '\\igmidxnumbers'
    if letter ~= heading then                       -- only groups with entries exist
      heading = letter
      out[#out + 1] = '\\igmidxletter{' .. letter .. '}'
    end
    out[#out + 1] = '\\igmidxmain{' .. main.display .. '}{' .. M.pages(main.records, warn, main.display) .. '}'
    for _, sub in ipairs(sorted(main.subs)) do
      report(sub)
      out[#out + 1] = '\\igmidxsub{' .. sub.display .. '}{' .. M.pages(sub.records, warn, sub.display) .. '}'
      if next(sub.sees) then warn("'see also' under the sub-entry '" .. sub.display .. "' is not printed") end
    end
    for _, see in ipairs(sorted(main.sees)) do     -- CMP-35: last in the group
      out[#out + 1] = '\\igmidxsee{' .. see.display .. '}'
    end
  end
  out[#out + 1] = '\\end{igmindex}'
  if #records == 0 then out = {} end
  return out, warnings, errors
end

-- ------------------------------------------------------------------ command line
local function main(argv)
  local source, target
  local i = 1
  while i <= #argv do
    if argv[i] == '-o' then target = argv[i + 1]; i = i + 2
    else source = argv[i]; i = i + 1 end
  end
  if not source then
    io.stderr:write('usage: texlua igm-index.lua job.idx [-o job.ind]\n')
    return 2
  end
  target = target or (source:gsub('%.idx$', '') .. '.ind')
  local input = io.open(source, 'rb')
  if not input then io.stderr:write('igm-index: cannot read ' .. source .. '\n'); return 2 end
  local lines = {}
  for line in (input:read('a') .. '\n'):gmatch('(.-)\n') do lines[#lines + 1] = line end
  input:close()
  local out, warnings, errors = M.build(lines)
  for _, w in ipairs(warnings) do print('igm-index warning: ' .. w) end
  for _, e in ipairs(errors) do io.stderr:write('igm-index error: ' .. e .. '\n') end
  if #errors > 0 then return 1 end
  local output = assert(io.open(target, 'wb'))
  output:write(table.concat(out, '\n'), '\n')
  output:close()
  print(string.format('igm-index: %d lines written to %s, %d warnings', #out, target, #warnings))
  return 0
end

-- run as a program, or loaded by the unit tests
if arg and arg[0] and arg[0]:match('igm%-index%.lua$') then os.exit(main(arg)) end
return M
