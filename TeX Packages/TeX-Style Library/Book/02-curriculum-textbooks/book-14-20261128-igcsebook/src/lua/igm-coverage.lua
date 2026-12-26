-- igm-coverage.lua -- draws the coverage margin rule from the finished page box.
-- All lengths arrive from the TeX tokens in bp; only unit conversion happens here.
--
-- 1. Walk the page box and collect "units": one per text line (or table cell, picture
--    label) and one per declared art block. A unit has an ink top, an ink bottom and a
--    coverage. Text: top = baseline - cap height, bottom = baseline.
-- 2. Let declared boxes lend their outer edges to the first and last unit inside them.
-- 3. Merge neighbours of the same coverage and place the dots:
--    first dot centre = ink top + inset, last dot centre = ink bottom - inset.
--    The first segment of a page starts at the page top token; the last one runs to the
--    page bottom token, unless the page carries the chapter-end mark.

igm_coverage = igm_coverage or {}
local M = igm_coverage

local SP_PER_BP = tex.sp('1bp')
local CORE, EXTENDED, INHERIT = 1, 2, 3
local MARK_TOP, MARK_BOTTOM, MARK_ART, MARK_END = 1, 2, 3, 4

local HLIST, VLIST, RULE = node.id('hlist'), node.id('vlist'), node.id('rule')
local GLYPH, GLUE, KERN, WHATSIT = node.id('glyph'), node.id('glue'), node.id('kern'), node.id('whatsit')

local function subtype_set(kind, wanted)
  local set = {}
  for number, name in pairs(node.subtypes(kind)) do
    if wanted[name] then set[number] = true end
  end
  return set
end
local TEXT_LINE = subtype_set('hlist', { line = true, equation = true })
local ROW_OR_LINE = subtype_set('hlist', { line = true, alignment = true })
local DRAWING = {}
for number, name in pairs(node.whatsits()) do
  if name == 'pdf_literal' or name == 'pdf_save' or name == 'pdf_setmatrix' then DRAWING[number] = true end
end

local cfg, pageinfo
local attr_cov, attr_blk

local function warn(text)
  texio.write_nl('term and log', 'Package igm-coverage Warning: ' .. text)
  texio.write_nl('term and log', '')
end

-- ------------------------------------------------------------------ inspecting boxes
local function has_direct_glyph(box)
  for n in node.traverse(box.head) do
    if n.id == GLYPH and node.get_attribute(n, attr_cov) then return true end
  end
  return false
end

-- true if the box holds anything that has positions of its own: paragraph lines, table
-- rows, declared blocks or a drawing
local function has_structure(box)
  for n in node.traverse(box.head) do
    if n.id == HLIST or n.id == VLIST then
      if (n.id == HLIST and ROW_OR_LINE[n.subtype]) or node.get_attribute(n, attr_blk)
         or has_structure(n) then
        return true
      end
    elseif n.id == WHATSIT and DRAWING[n.subtype] then
      return true
    end
  end
  return false
end

local function first_glyph(list, deep)
  for n in node.traverse(list) do
    if n.id == GLYPH and node.get_attribute(n, attr_cov) then return n end
    if deep and (n.id == HLIST or n.id == VLIST) then
      local found = first_glyph(n.head, true)
      if found then return found end
    end
  end
end

local function cap_height(glyph, fallback)
  local data = font.getfont(glyph.font)
  local H = data and data.characters and data.characters[72]
  if H and H.height and H.height > 0 then return H.height end
  return fallback
end

-- ------------------------------------------------------------------ walking the page
local walk_h, walk_v

local function add_text_unit(page, box, glyph, x, base)
  local top = base - cap_height(glyph, box.height)
  page.units[#page.units + 1] = { top = top, bottom = base, x = x,
                                  cov = node.get_attribute(glyph, attr_cov) }
end

local function visit(page, box, x, base)
  local mark = node.get_attribute(box, attr_blk)
  if mark == MARK_TOP then
    page.open[#page.open + 1] = { x0 = x, top = base, cov = node.get_attribute(box, attr_cov) }
    return
  elseif mark == MARK_BOTTOM then
    local b = table.remove(page.open)
    if b then
      b.x1, b.bottom = x, base
      page.boxes[#page.boxes + 1] = b
    end
    return
  elseif mark == MARK_END then
    page.chapter_end = true
    return
  elseif mark == MARK_ART then
    local cov = node.get_attribute(box, attr_cov)
    if cov then
      page.units[#page.units + 1] = { top = base - box.height, bottom = base + box.depth, x = x, cov = cov }
    end
    return
  end
  if box.id == VLIST then
    walk_v(page, box, x, base - box.height)
    return
  end
  local direct = has_direct_glyph(box)
  if (direct or TEXT_LINE[box.subtype]) and not has_structure(box) then
    -- one unit per line: superscripts and fraction parts inside it do not count again
    local g = first_glyph(box.head, true)
    if g then add_text_unit(page, box, g, x, base) end
    return
  end
  if direct then add_text_unit(page, box, first_glyph(box.head, false), x, base) end
  walk_h(page, box, x, base)
end

function walk_h(page, box, x, base)
  local cur = x
  for n in node.traverse(box.head) do
    if n.id == HLIST or n.id == VLIST then
      visit(page, n, cur, base + n.shift)
      cur = cur + n.width
    elseif n.id == GLUE then
      cur = cur + node.effective_glue(n, box)
    elseif n.id == KERN then
      cur = cur + n.kern
    elseif n.id == GLYPH or n.id == RULE then
      cur = cur + n.width
    end
  end
end

function walk_v(page, box, x, top)
  local y = top
  for n in node.traverse(box.head) do
    if n.id == HLIST or n.id == VLIST then
      y = y + n.height
      visit(page, n, x + n.shift, y)
      y = y + n.depth
    elseif n.id == GLUE then
      y = y + node.effective_glue(n, box)
    elseif n.id == KERN then
      y = y + n.kern
    elseif n.id == RULE then
      y = y + n.height + n.depth
    end
  end
end

-- ------------------------------------------------------------------ boxes and titles
local function by_position(a, b)
  if a.top ~= b.top then return a.top < b.top end
  return a.bottom < b.bottom
end

local function members_of(units, b)
  local slack = SP_PER_BP
  local found = {}
  for _, u in ipairs(units) do
    if u.top >= b.top - slack and u.bottom <= b.bottom + slack
       and u.x >= b.x0 - slack and u.x <= b.x1 + slack then
      found[#found + 1] = u
    end
  end
  return found
end

local function apply_boxes(page)
  table.sort(page.units, by_position)
  -- inner boxes first, so that outer boxes see their extended extents
  table.sort(page.boxes, function(a, b)
    return (a.bottom - a.top) * (a.x1 - a.x0) < (b.bottom - b.top) * (b.x1 - b.x0)
  end)
  for _, b in ipairs(page.boxes) do
    local inside = members_of(page.units, b)
    -- a title takes the coverage of the first content below it in the same box
    local below
    for i = #inside, 1, -1 do
      if inside[i].cov == INHERIT then inside[i].cov = below or INHERIT else below = inside[i].cov end
    end
  end
  -- titles left alone in a piece take the next content on the page, else the box's coverage
  local below
  for i = #page.units, 1, -1 do
    local u = page.units[i]
    if u.cov == INHERIT then u.cov = below else below = u.cov end
  end
  for i = #page.units, 1, -1 do
    local u = page.units[i]
    if not u.cov then
      for _, b in ipairs(page.boxes) do
        if u.top >= b.top and u.bottom <= b.bottom then u.cov = b.cov end
      end
      u.cov = (u.cov and u.cov ~= INHERIT) and u.cov or CORE
    end
  end
  for _, b in ipairs(page.boxes) do
    local inside = members_of(page.units, b)
    if #inside == 0 then
      if b.cov == CORE or b.cov == EXTENDED then
        page.units[#page.units + 1] = { top = b.top, bottom = b.bottom, x = b.x0, cov = b.cov }
        table.sort(page.units, by_position)
      end
    else
      local first, last = inside[1], inside[1]
      for _, u in ipairs(inside) do
        if u.top < first.top then first = u end
        if u.bottom > last.bottom then last = u end
      end
      first.top = math.min(first.top, b.top)
      last.bottom = math.max(last.bottom, b.bottom)
    end
  end
  table.sort(page.units, by_position)
end

-- ------------------------------------------------------------------ segments
local function merge(units, folio)
  local segments = {}
  for _, u in ipairs(units) do
    local last = segments[#segments]
    if last and last.cov == u.cov then
      last.bottom = math.max(last.bottom, u.bottom)
    else
      local top = u.top
      if last and top < last.bottom - SP_PER_BP then
        warn(string.format('content of different coverage overlaps vertically on page %d; ' ..
                           'the rule changes colour below the upper content', folio))
        top = last.bottom
      end
      segments[#segments + 1] = { cov = u.cov, top = top, bottom = math.max(top, u.bottom) }
    end
  end
  return segments
end

local function number(v)
  local s = string.format('%.4f', v)
  return (s:gsub('0+$', ''):gsub('%.$', ''))
end

-- dots from y0 to y1 (bp from the trim top), spaced by GR-10; page coordinates run upwards
local function dot_literal(info, x, y0, y1, rgb)
  local span, w = y1 - y0, cfg.width
  local count = math.max(1, math.floor(span / (2 * w) + 0.5))
  if span < w then -- no room for two separate dots: one dot in the middle of the ink
    y0, span, count = (y0 + y1) / 2, 0, 0
  end
  local paper = tex.pageheight / SP_PER_BP
  local px = number(info.trim_x + x)
  local parts = { 'q', number(w), 'w 1 J [] 0 d', rgb[1], rgb[2], rgb[3], 'RG' }
  for i = 0, count do
    local py = number(paper - info.trim_y - (y0 + (count > 0 and span * i / count or 0)))
    parts[#parts + 1] = px .. ' ' .. py .. ' m ' .. px .. ' ' .. py .. ' l'
  end
  parts[#parts + 1] = 'S Q'
  return table.concat(parts, ' ')
end

local function draw(head, info, page)
  local segments = merge(page.units, info.folio)
  if #segments == 0 then return end
  -- node positions are measured from the sheet's top-left corner
  local origin = info.trim_y
  local x = info.recto and cfg.x_recto or cfg.x_verso
  for i, s in ipairs(segments) do
    local y0, y1
    if i == 1 then
      y0 = info.style == 'chapopen' and cfg.top_opener or cfg.top
    else
      y0 = s.top / SP_PER_BP - origin + cfg.inset
    end
    if i == #segments and not page.chapter_end then
      y1 = cfg.bottom
    else
      y1 = math.min(s.bottom / SP_PER_BP - origin - cfg.inset, cfg.bottom)
    end
    if y1 - y0 < cfg.width then
      texio.write_nl('log', string.format('igm-coverage: one-dot segment on page %d', info.folio))
    end
    local literal = node.new('whatsit', 'pdf_literal')
    literal.mode = 1 -- page coordinates
    literal.data = dot_literal(info, x, y0, y1, cfg.colour[s.cov])
    -- first in the box: transformations left open by later content cannot move the rule
    if head.head then
      head.head = node.insert_before(head.head, head.head, literal)
    else
      head.head = literal
    end
  end
end

local function on_shipout(head)
  local info = pageinfo
  pageinfo = nil
  if not (cfg and cfg.enabled and info and info.mainmatter) then return true end
  if info.style ~= 'main' and info.style ~= 'chapopen' then return true end
  local page = { units = {}, boxes = {}, open = {}, chapter_end = false }
  -- TeX's output origin is one inch plus the offsets from the sheet's top-left corner
  local left = tex.sp('1in') + tex.dimen['hoffset']
  local top = tex.sp('1in') + tex.dimen['voffset']
  if head.id == VLIST then
    walk_v(page, head, left, top)
  else
    walk_h(page, head, left, top + head.height)
  end
  apply_boxes(page)
  draw(head, info, page)
  return true
end

-- ------------------------------------------------------------------ interface for the .sty
function M.setup(values)
  cfg = values
  attr_cov = luatexbase.attributes.igmcoverageattr
  attr_blk = luatexbase.attributes.igmblockattr
end

function M.page(values)
  pageinfo = values
end

luatexbase.add_to_callback('pre_shipout_filter', on_shipout, 'igm.coverage')
