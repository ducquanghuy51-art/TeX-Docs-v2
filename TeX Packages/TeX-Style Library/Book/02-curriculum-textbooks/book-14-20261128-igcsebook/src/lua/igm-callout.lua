-- igm-callout.lua -- places callouts when a finished page is shipped (CMP-36, T1..T6).
-- At that moment the real positions are known, so one compilation pass is enough:
--   * \calloutanchor and \callout leave invisible marker nodes in the page,
--   * each callout's text box is set beside the margin (or at= a point) so that its first
--     baseline is on the anchor's baseline, plus the shift key,
--   * the leader is drawn as one cubic curve with its first control point on its start,
--     and an open arrowhead along the curve's end tangent.
-- All lengths arrive from the TeX tokens, in bp, measured from the trim's top-left corner.

igm_callout = igm_callout or {}
local M = igm_callout

local HLIST, VLIST = node.id('hlist'), node.id('vlist')
local GLUE, KERN, RULE = node.id('glue'), node.id('kern'), node.id('rule')
local WHATSIT = node.id('whatsit')
local USER = node.subtype('user_defined')
local SP = tex.sp('1bp')
local ANCHOR_ID, CALL_ID = 731001, 731002   -- user_defined whatsit identifiers

local cfg
local anchor_numbers, anchor_names = {}, {}
local calls = {}
local pageinfo

local function warn(text)
  texio.write_nl('term and log', 'Package igm-callout Warning: ' .. text)
  texio.write_nl('term and log', '')
end

local function number_of(name)
  if not anchor_numbers[name] then
    anchor_names[#anchor_names + 1] = name
    anchor_numbers[name] = #anchor_names
  end
  return anchor_numbers[name]
end

local function marker(user_id, value)
  local n = node.new(WHATSIT, USER)
  n.user_id, n.type, n.value = user_id, 100, value   -- type 100: a Lua number
  node.write(n)
end

function M.anchor(name) marker(ANCHOR_ID, number_of(name)) end

-- a callout: its text box and keys; called where \callout stands
function M.call(boxnumber, spec)
  spec.box = node.copy_list(tex.box[boxnumber])
  spec.anchor = number_of(spec.to)
  calls[#calls + 1] = spec
  marker(CALL_ID, #calls)
end

-- ------------------------------------------------------------------ positions on the page
local function walk(box, x, base, found)
  local vertical = box.id == VLIST
  local cy = base - box.height
  -- in a horizontal list TeX itself measures from the start of the line to a node: this
  -- includes what a hand-made sum misses, such as the text held in discretionaries
  local function across(n)
    if n == box.head then return x end
    return x + (node.dimensions(box.glue_set, box.glue_sign, box.glue_order, box.head, n))
  end
  for n in node.traverse(box.head) do
    if n.id == HLIST or n.id == VLIST then
      if vertical then
        cy = cy + n.height
        walk(n, x + n.shift, cy, found)
        cy = cy + n.depth
      else
        walk(n, across(n), base + n.shift, found)
      end
    elseif n.id == WHATSIT and n.subtype == USER then
      local at = { x = vertical and x or across(n), y = vertical and cy or base }
      if n.user_id == ANCHOR_ID then
        found.anchors[n.value] = found.anchors[n.value] or at
      elseif n.user_id == CALL_ID then
        found.calls[#found.calls + 1] = { id = n.value, at = at }
      end
    elseif vertical then
      if n.id == GLUE then cy = cy + node.effective_glue(n, box)
      elseif n.id == KERN then cy = cy + n.kern
      elseif n.id == RULE then cy = cy + n.height + n.depth end
    end
  end
end

-- lines of a callout box: baseline offsets from its first baseline and natural widths (bp)
local function lines_of(box)
  local result, y = {}, -box.height
  for n in node.traverse(box.head) do
    if n.id == HLIST or n.id == VLIST then
      y = y + n.height
      if n.id == HLIST then
        local width = node.dimensions(n.head)
        result[#result + 1] = { base = y / SP, width = width / SP, height = n.height / SP, depth = n.depth / SP }
      end
      y = y + n.depth
    elseif n.id == GLUE then y = y + node.effective_glue(n, box)
    elseif n.id == KERN then y = y + n.kern
    elseif n.id == RULE then y = y + n.height + n.depth end
  end
  return result
end

-- ------------------------------------------------------------------ geometry of the leader
local function unit(dx, dy)
  local n = math.sqrt(dx * dx + dy * dy)
  if n < 1e-6 then return 1, 0 end
  return dx / n, dy / n
end

-- the free handle sits cfg.handle along the chord, 'bend' bp to its side
-- (positive: downwards for an arrow that points to the right)
local function handle_for(tail, tip, bend)
  local ux, uy = unit(tip.x - tail.x, tip.y - tail.y)
  local length = math.sqrt((tip.x - tail.x) ^ 2 + (tip.y - tail.y) ^ 2)
  return { x = tail.x + ux * length * cfg.handle - uy * bend, y = tail.y + uy * length * cfg.handle + ux * bend }
end

-- tip: cfg.tipgap short of the aim point, along the direction in which the curve arrives
local function leader(tail, aim, bend, fixed_tip)
  local tip = fixed_tip or { x = aim.x, y = aim.y }
  if not fixed_tip then
    for _ = 1, 12 do
      local h = handle_for(tail, tip, bend)
      local ux, uy = unit(aim.x - h.x, aim.y - h.y)
      tip = { x = aim.x - ux * cfg.tipgap, y = aim.y - uy * cfg.tipgap }
    end
  end
  local h = handle_for(tail, tip, bend)
  local ux, uy = unit(tip.x - h.x, tip.y - h.y)
  local a = math.rad(cfg.angle)
  local wings = {}
  for i, sign in ipairs({ 1, -1 }) do
    local c, s = math.cos(sign * a), math.sin(sign * a)
    wings[i] = { x = tip.x - cfg.head * (ux * c - uy * s), y = tip.y - cfg.head * (ux * s + uy * c) }
  end
  return { tail = tail, handle = h, tip = tip, wings = wings }
end

local function num(v)
  local s = string.format('%.4f', v)
  return (s:gsub('0+$', ''):gsub('%.$', ''))
end

local function literal_for(info, l)
  local paper = tex.pageheight / SP
  local function p(q) return num(info.trim_x + q.x) .. ' ' .. num(paper - info.trim_y - q.y) end
  return table.concat({
    'q', num(cfg.width_stroke), 'w 1 J 0 j [] 0 d', cfg.colour[1], cfg.colour[2], cfg.colour[3], 'RG',
    p(l.tail), 'm', p(l.tail), p(l.handle), p(l.tip), 'c S',
    p(l.wings[1]), 'm', p(l.tip), 'l', p(l.wings[2]), 'l S Q' }, ' ')
end

local function prepend(head, n)
  if head.head then head.head = node.insert_before(head.head, head.head, n) else head.head = n end
end

-- set 'box' with its first baseline at (x, y) in bp from the trim, without moving anything
local function place(head, info, box, x, y)
  local copy = node.copy_list(box)
  local before, after = node.new('kern', 'userkern'), node.new('kern', 'userkern')
  local dx = math.floor((info.trim_x + x) * SP + 0.5) - (tex.sp('1in') + tex.dimen['hoffset'])
  local dy = math.floor((info.trim_y + y) * SP + 0.5) - (tex.sp('1in') + tex.dimen['voffset'])
  before.kern, after.kern = dx, -dx - copy.width
  copy.shift = dy
  before.next, copy.prev = copy, before
  copy.next, after.prev = after, copy
  local holder = node.new('hlist')
  holder.head = before
  holder.dir = 'TLT' -- a node made in Lua has no direction until it is given one
  holder.width, holder.height, holder.depth = 0, 0, 0
  -- a vertical page box measures from its top: the holder takes no room at all
  prepend(head, holder)
end

local function overlap(a, b)
  return a.x0 < b.x1 - 0.5 and b.x0 < a.x1 - 0.5 and a.y0 < b.y1 - 0.5 and b.y0 < a.y1 - 0.5
end

local function on_shipout(head)
  local info = pageinfo
  pageinfo = nil
  if not (info and cfg) then return true end
  local found = { anchors = {}, calls = {} }
  local left, top = tex.sp('1in') + tex.dimen['hoffset'], tex.sp('1in') + tex.dimen['voffset']
  if head.id == VLIST then walk(head, left, top + head.height, found) else walk(head, left, top + head.height, found) end
  local function trim_point(p) return { x = p.x / SP - info.trim_x, y = p.y / SP - info.trim_y } end
  local taken = {}
  for _, entry in ipairs(found.calls) do
    local spec = calls[entry.id]
    local anchor = found.anchors[spec.anchor] and trim_point(found.anchors[spec.anchor])
    if not anchor then
      warn(string.format("anchor '%s' is not on page %d with its callout; the text is set beside the " ..
                         "\\callout and no line is drawn", spec.to, info.folio))
    end
    local own = trim_point(entry.at)
    -- T1: first baseline on the anchor's baseline (or where the \callout stands), plus shift
    local x = spec.at_x and (info.frame_left + spec.at_x) or info.frame_left
    local y = spec.at_y or ((anchor and anchor.y or own.y) + spec.shift)
    local lines = lines_of(spec.box)
    local last = lines[#lines] or { base = 0, width = 0, depth = 0, height = 0 }
    local rect = { x0 = x, y0 = y - spec.box.height / SP, x1 = x, y1 = y + last.base + last.depth, to = spec.to }
    for _, l in ipairs(lines) do rect.x1 = math.max(rect.x1, x + l.width) end
    for _, other in ipairs(taken) do
      if overlap(rect, other) then
        warn(string.format("the texts of the callouts to '%s' and '%s' overlap on page %d; use shift=",
                           other.to, spec.to, info.folio))
      end
    end
    taken[#taken + 1] = rect
    place(head, info, spec.box, x, y)
    if anchor then
      -- T4: the tail 2 to the right of the end of the last line, half way up its small letters
      local tail = spec.tail_x and { x = info.frame_left + spec.tail_x, y = spec.tail_y }
        or { x = x + last.width + cfg.tailgap, y = y + last.base - cfg.aim }
      local aim = { x = anchor.x, y = anchor.y - cfg.aim }
      local fixed = spec.tip_x and { x = info.frame_left + spec.tip_x, y = spec.tip_y } or nil
      local l = leader(tail, aim, spec.bend, fixed)
      local lit = node.new(WHATSIT, 'pdf_literal')
      lit.mode, lit.data = 1, literal_for(info, l)
      prepend(head, lit)
      texio.write_nl('log', string.format('igm-callout: %s page %d tail %s,%s tip %s,%s anchor %s,%s', spec.to,
        info.folio, num(l.tail.x), num(l.tail.y), num(l.tip.x), num(l.tip.y), num(anchor.x), num(anchor.y)))
    end
  end
  return true
end

function M.setup(values) cfg = values end
function M.page(values) pageinfo = values end

luatexbase.add_to_callback('pre_shipout_filter', on_shipout, 'igm.callout')
