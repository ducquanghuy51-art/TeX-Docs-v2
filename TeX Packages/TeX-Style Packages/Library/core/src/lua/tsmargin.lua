-- tsmargin.lua — Part of tsbook (TeX-Style Library).
tsbook = tsbook or {}
if tsbook.margin then
  return tsbook.margin
end

local M = {}

local queue = {}
local spillover = {}

function M.reset()
  queue = {}
  spillover = {}
end

function M.enqueue(box_num, anchor_y_sp)
  local bx = tex and tex.box and tex.box[box_num] or nil
  if not bx then return false end
  local h_sp = (bx.height or 0) + (bx.depth or 0)
  queue[#queue + 1] = {
    list = node.copy_list(bx.list),
    height = h_sp,
    y0 = tonumber(anchor_y_sp) or 0,
  }
  return true
end

function M.solve_1d(items, y_max, gap)
  local n = #items
  if n == 0 then return {}, {} end
  local sorted = {}
  for i = 1, n do sorted[i] = items[i] end
  table.sort(sorted, function(a, b) return a.y0 > b.y0 end)

  local y = {}
  y[1] = math.min(sorted[1].y0, y_max)
  for i = 2, n do
    local limit = y[i - 1] - sorted[i - 1].height - gap
    y[i] = math.min(sorted[i].y0, limit)
  end

  if y[n] - sorted[n].height < 0 then
    y[n] = sorted[n].height
    for i = n - 1, 1, -1 do
      local need = y[i + 1] + sorted[i].height + gap
      if y[i] < need then y[i] = need end
    end
  end

  local placed, overflow = {}, {}
  for i = 1, n do
    if y[i] <= y_max and (y[i] - sorted[i].height) >= -1 then
      placed[#placed + 1] = {
        item = sorted[i],
        y = y[i],
      }
    else
      overflow[#overflow + 1] = sorted[i]
    end
  end
  return placed, overflow
end

function M.flush_page(y_max_sp, gap_sp)
  local combined = {}
  for _, it in ipairs(spillover) do
    it.y0 = y_max_sp
    combined[#combined + 1] = it
  end
  for _, it in ipairs(queue) do
    combined[#combined + 1] = it
  end
  queue = {}
  local placed, ov = M.solve_1d(combined, y_max_sp, gap_sp)
  spillover = ov
  if #ov > 0 and texio then
    texio.write_nl("log", string.format(
      "tsmargin spillover count=%d", #ov))
  end
  return placed, ov
end

function M.pending_count()
  return #queue + #spillover
end

tsbook.margin = M
return M
