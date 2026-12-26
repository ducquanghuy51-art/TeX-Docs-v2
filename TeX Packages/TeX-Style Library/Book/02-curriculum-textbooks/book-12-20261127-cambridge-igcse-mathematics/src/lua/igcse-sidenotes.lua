-- igcse-sidenotes.lua -- hang doi hop le (ADR-11, BR-14, BR-24, K-7).
-- Moi hop: (1) dung san thanh mot hbox cao 0, (2) de lai moc "whatsit" trong
-- dong chu neo. Truoc khi xuat trang, duyet cay nut de lay baseline THAT cua
-- dong neo, xep chong, roi tra lenh dat hop cho hook foreground. Mot luot.
local M = {}

local WHATSIT = node.id("whatsit")
local USER = node.subtype("user_defined")
local HLIST, VLIST = node.id("hlist"), node.id("vlist")
local GLUE, KERN, RULE = node.id("glue"), node.id("kern"), node.id("rule")
local mark_id = luatexbase.new_whatsit("igcse_sidenote")

local notes = {}      -- id -> {kind, box, height, offset}
local carried = {}    -- id cho sang trang sau
local placed = {}     -- ket qua cua trang dang xuat
local count = 0
local BP = 65781.76   -- sp trong 1 bp

local function bp(v) return v / BP end

-- luu hop vua dung (tex box so `reg`); height = chieu cao chiem cho (sp)
function M.store(kind, reg, height, offset, at)
  count = count + 1
  notes[count] = { kind = kind, box = node.copy_list(tex.box[reg]),
                   height = height, offset = offset,
                   at = (at and at >= 0) and at or nil }
  return count
end

-- giu cho trong cot le cho phan tu da ve trong dong chu (tieu de Exercise,
-- BR-21): khong ve, khong bi day; hop sau no bat dau tu day vung giu cho
function M.reserve(height, offset)
  count = count + 1
  notes[count] = { kind = "exercise", height = height, offset = offset,
                   fixed = true }
  return count
end

-- vung cot le bi mot khoi toan khung (hop vi du) chiem: khong ve, khong day
-- hang doi; chi buoc hop le ne ra. Moc nam o baseline = dinh khoi.
function M.block(height, after)
  count = count + 1
  notes[count] = { kind = "block", height = height, offset = 0,
                   fixed = true, after = after }
  return count
end

-- vung dau tien ma hop [top, top+height] de len
local function clash(top, height, areas)
  for _, a in ipairs(areas) do
    if top < a.bottom and top + height > a.top then return a end
  end
end

-- ne vung bi chiem. Uu tien NHICH LEN tren vung neu hop van nam canh dong neo
-- (day >= anchor) va khong vuot `floor` (hop truoc / dau khung chu); khong
-- duoc thi day xuong cho toi khi het de.
local function dodge(top, height, areas, anchor, floor, gap)
  local a = clash(top, height, areas)
  if not a then return top end
  local up = a.top - gap - height
  if up >= floor and up + height >= anchor and not clash(up, height, areas) then
    return up
  end
  while a do
    top = a.bottom + a.after
    a = clash(top, height, areas)
  end
  return top
end

function M.placed_by_hand(id)
  tex.sprint(notes[id] and notes[id].at and 1 or 0)
end

function M.mark(id)
  local n = node.new("whatsit", "user_defined")
  n.user_id = mark_id
  n.type = 100 -- so nguyen
  n.value = id
  node.write(n)
end

local walk_v

local function walk_h(box, baseline, found)
  for n in node.traverse(box.head) do
    if n.id == WHATSIT and n.subtype == USER and n.user_id == mark_id then
      found[#found + 1] = { id = n.value, base = baseline }
    elseif n.id == HLIST then
      walk_h(n, baseline + n.shift, found)
    elseif n.id == VLIST then
      walk_v(n, baseline + n.shift - n.height, found)
    end
  end
end

walk_v = function(box, top, found)
  local y = top
  for n in node.traverse(box.head) do
    if n.id == HLIST then
      y = y + n.height
      walk_h(n, y, found)
      y = y + n.depth
    elseif n.id == VLIST then
      walk_v(n, y, found)
      y = y + n.height + n.depth
    elseif n.id == RULE then
      y = y + n.height + n.depth
    elseif n.id == GLUE then
      y = y + node.effective_glue(n, box)
    elseif n.id == KERN then
      y = y + n.kern
    elseif n.id == WHATSIT and n.subtype == USER and n.user_id == mark_id then
      -- moc roi vao danh sach doc (hiem): neo tai vi tri hien tai
      found[#found + 1] = { id = n.value, base = y }
    end
  end
end

-- box: so hop trang; origin: toa do y goc hop; first: dinh hop dau trang cho
-- ghi chu bi day sang; gap, bottom: sp
function M.arrange(reg, origin, first_base, gap, bottom, pageno)
  placed = {}
  local box = tex.box[reg]
  local found = {}
  if box then
    if box.id == VLIST then walk_v(box, origin, found)
    else walk_h(box, origin + box.height, found) end
  end
  table.sort(found, function(a, b)
    if a.base == b.base then return a.id < b.id end
    return a.base < b.base
  end)
  local queue = {}
  for _, id in ipairs(carried) do
    queue[#queue + 1] = { id = id, base = first_base, moved = true }
  end
  carried = {}
  for _, f in ipairs(found) do queue[#queue + 1] = f end

  -- thu truoc moi vung giu cho: hop dung TRUOC trong hang doi cung phai ne
  local areas = {}
  for _, q in ipairs(queue) do
    local note = notes[q.id]
    if note and note.fixed then
      local top = q.base - note.offset
      areas[#areas + 1] = { top = top, bottom = top + note.height,
                            after = note.after or 0 }
    end
  end

  local last, lastgap = nil, gap
  local overflow = false
  for _, q in ipairs(queue) do
    local note = notes[q.id]
    if note and note.fixed then
      local top = q.base - note.offset
      local tag = "IGC-BLOCK"
      if note.kind ~= "block" then
        tag = "IGC-RESERVE"
        if not last or top + note.height > last then
          last, lastgap = top + note.height, 0
        end
      end
      texio.write_nl("log", string.format("%s|%s|%d|top=%.2f|bottom=%.2f",
                     tag, pageno, q.id, bp(top), bp(top + note.height)))
      notes[q.id] = nil
    elseif note then
      local natural = q.base - note.offset
      local top = natural
      if note.at then
        top = note.at
      elseif last and top < last + lastgap then
        top = last + lastgap
      end
      if not note.at then
        local floor = first_base - note.offset
        if last and last + lastgap > floor then floor = last + lastgap end
        top = dodge(top, note.height, areas, q.base, floor, gap)
      end
      local fits = top + note.height <= bottom
      -- khong tach doi; giu thu tu: mot hop tran thi cac hop sau cung sang trang.
      -- Chuyen trang neu o dau trang moi thi vua; hop cao hon ca trang thi
      -- van dat (kem canh bao) de khong bi day mai.
      local fits_fresh = first_base - note.offset + note.height <= bottom
      if overflow or (not fits and (last or fits_fresh)) then
        overflow = true
        carried[#carried + 1] = q.id
        texio.write_nl("log", string.format("IGC-SIDE|%s|%d|%s|carried",
                       pageno, q.id, note.kind))
      else
        if not fits then
          texio.write_nl("term and log",
            "Package igcse-sidenotes Warning: note " .. q.id .. " taller than page.")
        end
        placed[#placed + 1] = { id = q.id, top = top }
        last, lastgap = top + note.height, gap
        texio.write_nl("log", string.format(
          "IGC-SIDE|%s|%d|%s|top=%.2f|bottom=%.2f|natural=%.2f|anchor=%.2f",
          pageno, q.id, note.kind, bp(top), bp(last), bp(natural), bp(q.base)))
      end
    end
  end
end

-- goi trong hook foreground
function M.emit()
  for _, p in ipairs(placed) do
    tex.sprint(string.format("\\igcSidePut{%d}{%dsp}", p.id, math.floor(p.top + 0.5)))
  end
  placed = {}
end

-- chep hop cua ghi chu vao tex box `reg` roi giai phong
function M.load(id, reg)
  local note = notes[id]
  tex.box[reg] = note.box
  notes[id] = nil
end

function M.pending() tex.sprint(#carried) end

return M
