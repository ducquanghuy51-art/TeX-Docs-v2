-- igm-lines.lua -- extra space around individual paragraph lines (used by igm-text.sty).
-- The body keeps a 12 bp baseline grid; mathematics lines may overlap it slightly. This
-- filter gives a line its extra space, once per line and never cumulatively:
--   above = largest request of the mathematics in the line (attribute igmleadattr, in sp)
--   a line carrying a forced value (attribute igmleadforceattr) uses exactly that value
-- Tall objects are left to TeX itself (\lineskiplimit in igm-text.sty).

igm_lines = igm_lines or {}
local M = igm_lines

local HLIST, VLIST = node.id('hlist'), node.id('vlist')
local LINE
for number, name in pairs(node.subtypes('hlist')) do
  if name == 'line' then LINE = number end
end

local attr_lead, attr_force

local function scan(list, found)
  for n in node.traverse(list) do
    if n.id == HLIST or n.id == VLIST then
      local lead = node.get_attribute(n, attr_lead)
      if lead and lead > found.lead then found.lead = lead end
      local force = node.get_attribute(n, attr_force)
      if force then found.force = math.max(force, found.force or force) end
      scan(n.head, found)
    end
  end
end

local function kern(amount)
  local k = node.new('kern', 'userkern')
  k.kern = amount
  return k
end

local function on_linebreak(head)
  if not attr_lead then return true end
  local lines = {}
  for n in node.traverse_id(HLIST, head) do
    if n.subtype == LINE then lines[#lines + 1] = n end
  end
  for _, line in ipairs(lines) do
    local found = { lead = 0 }
    scan(line.head, found)
    local above = found.force or found.lead
    if above ~= 0 then head = node.insert_before(head, line, kern(above)) end
  end
  return head
end

function M.setup()
  attr_lead = luatexbase.attributes.igmleadattr
  attr_force = luatexbase.attributes.igmleadforceattr
end

luatexbase.add_to_callback('post_linebreak_filter', on_linebreak, 'igm.lines')
