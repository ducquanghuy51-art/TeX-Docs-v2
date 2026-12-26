-- igm-exercise.lua -- the "Exercise c.k (cont)" label (ADR-16, CMP-21).
-- Decided when a finished page is shipped, so no second run is needed:
--   the page shows lines of exercise k, its first line (with the plain label) is not on it,
--   and the page is a left-hand one (the reader had to turn over)
--   => a copy of the prepared "(cont)" label is set beside the first such line.
-- A key on the exercise can force the label on any continuation page, or forbid it.

igm_exercise = igm_exercise or {}
local M = igm_exercise

local HLIST, VLIST = node.id('hlist'), node.id('vlist')
local GLYPH, GLUE, KERN, RULE = node.id('glyph'), node.id('glue'), node.id('kern'), node.id('rule')
local LINE
for number, name in pairs(node.subtypes('hlist')) do
  if name == 'line' then LINE = number end
end
local SP_PER_BP = tex.sp('1bp')

local attr_ex, attr_row, attr_start
local labels = {}   -- exercise id -> { box = node list, mode = 'auto' | 'always' | 'never' }
local pageinfo

local function walk(box, x, found)
  local is_vertical = box.id == VLIST
  local cur = x
  for n in node.traverse(box.head) do
    if n.id == HLIST or n.id == VLIST then
      local nx = is_vertical and (x + n.shift) or cur
      local started = node.get_attribute(n, attr_start)
      if started then found.started[started] = true end
      -- a body line of an exercise: a paragraph line, or a row of the parts grid
      local id = node.get_attribute(n, attr_ex)
      if id and n.id == HLIST and (n.subtype == LINE or node.get_attribute(n, attr_row)) then
        if not found.first[id] then
          found.first[id] = { line = n, x = nx }
          found.order[#found.order + 1] = id
        end
      end
      walk(n, nx, found)
      if not is_vertical then cur = cur + n.width end
    elseif not is_vertical then
      if n.id == GLUE then cur = cur + node.effective_glue(n, box)
      elseif n.id == KERN then cur = cur + n.kern
      elseif n.id == GLYPH or n.id == RULE then cur = cur + n.width end
    end
  end
end

local function kern(amount)
  local k = node.new('kern', 'userkern')
  k.kern = amount
  return k
end

-- put the label into the line itself, right edge at target_x, without changing its width
local function attach(line, line_x, label, target_x)
  local copy = node.copy_list(label)
  local before = kern(target_x - copy.width - line_x)
  local after = kern(line_x - target_x)
  before.next, copy.prev = copy, before
  copy.next, after.prev = after, copy
  local head = line.head
  after.next = head
  if head then head.prev = after end
  line.head = before
end

local function on_shipout(head)
  local info = pageinfo
  pageinfo = nil
  if not (info and attr_ex) then return true end
  local found = { first = {}, order = {}, started = {} }
  walk(head, tex.sp('1in') + tex.dimen['hoffset'], found)
  local target = math.floor((info.trim_x + info.label_right) * SP_PER_BP + 0.5)
  for _, id in ipairs(found.order) do
    local label = labels[id]
    if label and not found.started[id] then
      if label.mode == 'always' or (label.mode == 'auto' and not info.recto) then
        local hit = found.first[id]
        attach(hit.line, hit.x, label.box, target)
        texio.write_nl('log', string.format('igm-exercise: continuation label %d on page %d', id, info.folio))
      end
    end
  end
  return true
end

function M.setup()
  attr_ex = luatexbase.attributes.igmexerciseattr
  attr_row = luatexbase.attributes.igmexrowattr
  attr_start = luatexbase.attributes.igmexstartattr
end

function M.store(id, boxnumber, mode)
  labels[id] = { box = node.copy_list(tex.box[boxnumber]), mode = mode }
end

function M.page(values)
  pageinfo = values
end

luatexbase.add_to_callback('pre_shipout_filter', on_shipout, 'igm.exercise')
