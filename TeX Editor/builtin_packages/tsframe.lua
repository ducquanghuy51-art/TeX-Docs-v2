-- tsframe.lua — Part of tsbook (TeX-Style Library).
tsbook = tsbook or {}
if tsbook.frame then
  return tsbook.frame
end

local M = {}
local SP_TO_BP = 72.0 / (72.27 * 65536.0)
local KAPPA = 0.55228475

local registry = {}
local next_id = 0
local trace_enabled = false
local active_stack = {}
local ATTR_OUTER = nil
local ATTR_INNER = nil

local function fmt_bp(v)
  if math.abs(v) < 1e-6 then v = 0 end
  return string.format("%.4f", v)
end

local function ensure_attrs()
  if ATTR_OUTER == nil and luatexbase and luatexbase.new_attribute then
    ATTR_OUTER = luatexbase.new_attribute("ts_frame_outer")
    ATTR_INNER = luatexbase.new_attribute("ts_frame_inner")
  end
end

function M.set_trace(flag)
  trace_enabled = flag and true or false
end

function M.begin_frame(cfg)
  ensure_attrs()
  next_id = next_id + 1
  local id = next_id
  local rec = {
    id = id,
    archetype = cfg.archetype or "accent-bar",
    bg_op = cfg.bg_op or "0.9569 0.9647 0.9765 rg",
    border_op = cfg.border_op or "0.7961 0.8353 0.8824 RG",
    accent_op = cfg.accent_op or "0.1137 0.3059 0.8471 RG",
    title_bg_op = cfg.title_bg_op or cfg.bg_op or "0.9569 0.9647 0.9765 rg",
    radius_bp = tonumber(cfg.radius_bp) or 2.5,
    border_bp = tonumber(cfg.border_bp) or 0.55,
    accent_bp = tonumber(cfg.accent_bp) or 2.5,
    pad_x_bp = tonumber(cfg.pad_x_bp) or 9.0,
    pad_y_bp = tonumber(cfg.pad_y_bp) or 7.0,
    tagged = cfg.tagged and true or false,
    seen_first = false,
  }
  registry[id] = rec
  active_stack[#active_stack + 1] = id
  local depth = #active_stack
  if tex and ATTR_OUTER then
    if depth == 1 then tex.setattribute(ATTR_OUTER, id)
    elseif depth == 2 then tex.setattribute(ATTR_INNER, id) end
  end
  return id
end

function M.end_frame(depth)
  ensure_attrs()
  local d = depth or #active_stack
  if active_stack[d] then table.remove(active_stack, d) end
  if tex and ATTR_OUTER then
    if d == 1 then tex.setattribute(ATTR_OUTER, -0x7FFFFFFF)
    elseif d == 2 then tex.setattribute(ATTR_INNER, -0x7FFFFFFF) end
  end
end

local function rounded_rect_path(x0, y0, x1, y1, rt, rb)
  local k = KAPPA
  local p = {
    fmt_bp(x0 + rb) .. " " .. fmt_bp(y0) .. " m",
    fmt_bp(x1 - rb) .. " " .. fmt_bp(y0) .. " l",
  }
  if rb > 0 then
    p[#p + 1] = string.format("%s %s %s %s %s %s c",
      fmt_bp(x1 - rb + k * rb), fmt_bp(y0),
      fmt_bp(x1), fmt_bp(y0 + rb - k * rb),
      fmt_bp(x1), fmt_bp(y0 + rb))
  end
  p[#p + 1] = fmt_bp(x1) .. " " .. fmt_bp(y1 - rt) .. " l"
  if rt > 0 then
    p[#p + 1] = string.format("%s %s %s %s %s %s c",
      fmt_bp(x1), fmt_bp(y1 - rt + k * rt),
      fmt_bp(x1 - rt + k * rt), fmt_bp(y1),
      fmt_bp(x1 - rt), fmt_bp(y1))
  end
  p[#p + 1] = fmt_bp(x0 + rt) .. " " .. fmt_bp(y1) .. " l"
  if rt > 0 then
    p[#p + 1] = string.format("%s %s %s %s %s %s c",
      fmt_bp(x0 + rt - k * rt), fmt_bp(y1),
      fmt_bp(x0), fmt_bp(y1 - rt + k * rt),
      fmt_bp(x0), fmt_bp(y1 - rt))
  end
  p[#p + 1] = fmt_bp(x0) .. " " .. fmt_bp(y0 + rb) .. " l"
  if rb > 0 then
    p[#p + 1] = string.format("%s %s %s %s %s %s c",
      fmt_bp(x0), fmt_bp(y0 + rb - k * rb),
      fmt_bp(x0 + rb - k * rb), fmt_bp(y0),
      fmt_bp(x0 + rb), fmt_bp(y0))
  end
  p[#p + 1] = "h"
  return table.concat(p, " ")
end

local function wrap_artifact(stream, tagged)
  if tagged then
    return "/Artifact BMC\n" .. stream .. "\nEMC"
  end
  return stream
end

function M.build_pdf_stream(cfg, x0, y0, x1, y1, slice_state)
  local w, h = x1 - x0, y1 - y0
  local r = math.min(cfg.radius_bp or 2.5, w * 0.5, h * 0.5)
  local rt = (slice_state == "single" or slice_state == "first") and r or 0
  local rb = (slice_state == "single" or slice_state == "last") and r or 0
  local arch = cfg.archetype or "accent-bar"
  local parts = { "q", cfg.bg_op, cfg.border_op, fmt_bp(cfg.border_bp) .. " w 1 j 1 J" }

  local path = rounded_rect_path(x0, y0, x1, y1, rt, rb)
  if arch == "minimal-rule" then
    parts[#parts + 1] = cfg.accent_op .. " " .. fmt_bp(cfg.accent_bp) .. " w"
    parts[#parts + 1] = string.format("%s %s m %s %s l S",
      fmt_bp(x0), fmt_bp(y0), fmt_bp(x0), fmt_bp(y1))
  elseif arch == "accent-bar" then
    parts[#parts + 1] = path .. " f"
    parts[#parts + 1] = cfg.accent_op .. " " .. fmt_bp(cfg.accent_bp) .. " w"
    parts[#parts + 1] = string.format("%s %s m %s %s l S",
      fmt_bp(x0), fmt_bp(y0), fmt_bp(x0), fmt_bp(y1))
  elseif arch == "card-outline" then
    parts[#parts + 1] = path .. (slice_state == "single" and " B" or " f")
    if slice_state ~= "single" then
      parts[#parts + 1] = string.format("%s %s m %s %s l %s %s m %s %s l S",
        fmt_bp(x0), fmt_bp(y0), fmt_bp(x0), fmt_bp(y1),
        fmt_bp(x1), fmt_bp(y0), fmt_bp(x1), fmt_bp(y1))
    end
  elseif arch == "header-band" or arch == "split-banner"
      or arch == "floating-badge" then
    parts[#parts + 1] = path .. " B"
    local band_h = math.min(h, 16.0)
    if slice_state == "single" or slice_state == "first" then
      parts[#parts + 1] = string.format("%s %s %s %s %s re f",
        cfg.title_bg_op, fmt_bp(x0), fmt_bp(y1 - band_h), fmt_bp(w), fmt_bp(band_h))
    end
  else
    parts[#parts + 1] = path .. " B"
  end
  parts[#parts + 1] = "Q"
  if trace_enabled and texio then
    texio.write_nl("log", string.format(
      "tsframe %s %s w=%.1f h=%.1f", arch, slice_state, w, h))
  end
  return wrap_artifact(table.concat(parts, "\n"), cfg.tagged)
end

local ICON_PATHS = {
  check = "2 6 m 5 3 l 10 9 l S",
  star  = "6 11 m 7.5 7 l 11.5 7 l 8.2 4.8 l 9.5 1 l 6 3.5 l "
       .. "2.5 1 l 3.8 4.8 l 0.5 7 l 4.5 7 l h f",
  bulb  = "6 2 m 6 4 l S 3 8 m 9 8 l S 4 5 m 8 5 l S",
  warn  = "6 11 m 11 1.5 l 1 1.5 l h S 6 8 m 6 4.5 l S",
  pen   = "2 2 m 9 9 l 10 8 l 3 1 l h f",
  info  = "6 10 m 6 9 l S 6 7 m 6 2.5 l S",
}

function M.icon_stream(name, size_bp, color_op)
  local s = (tonumber(size_bp) or 10.0) / 12.0
  local body = ICON_PATHS[name] or ICON_PATHS.info
  return string.format("q %s %.4f 0 0 %.4f 0 0 cm 1 w 1 J 1 j %s Q",
    color_op or "0 0 0 RG", s, s, body)
end

function M.choice_circle_stream(filled, fg_op, bg_op)
  local r, k = 5.2, KAPPA * 5.2
  local c = string.format(
    "0 %.3f m %.3f %.3f %.3f %.3f %.3f 0 c "
    .. "%.3f %.3f %.3f %.3f 0 %.3f c "
    .. "%.3f %.3f %.3f %.3f %.3f 0 c "
    .. "%.3f %.3f %.3f %.3f 0 %.3f c h",
    r, k, r, r, k, r,
    r, -k, k, -r, -r,
    -k, -r, -r, -k, -r,
    -r, k, -k, r, r)
  if filled then
    return string.format("q %s %s 0.7 w %s B Q", bg_op or "", fg_op or "", c)
  end
  return string.format("q %s 0.7 w %s S Q", fg_op or "", c)
end

local callback_registered = false

function M.on_pre_output(head)
  ensure_attrs()
  if not head or not ATTR_OUTER or not node then return head end
  local cur = head
  local seen_ids = {}
  local glue_id = node.id and node.id("glue") or 12
  while cur do
    local id = node.has_attribute(cur, ATTR_OUTER)
    if id and registry[id] and not seen_ids[id] then
      seen_ids[id] = true
      local rec = registry[id]
      local state = rec.seen_first and "last" or "single"
      rec.seen_first = true
      local w_sp = cur.width or 0
      local h_sp = 0
      if cur.id == glue_id then
        h_sp = cur.width or 0
      else
        h_sp = (cur.height or 0) + (cur.depth or 0)
      end
      local p = cur.next
      while p and node.has_attribute(p, ATTR_OUTER) == id do
        if p.id == glue_id then
          h_sp = h_sp + (p.width or 0)
        else
          h_sp = h_sp + (p.height or 0) + (p.depth or 0)
          if (p.width or 0) > w_sp then w_sp = p.width end
        end
        p = p.next
      end
      local w_bp = w_sp * SP_TO_BP
      local h_bp = h_sp * SP_TO_BP
      if w_bp <= 0 then w_bp = (tex and tex.hsize or 0) * SP_TO_BP end
      if w_bp <= 0 then w_bp = 100 end
      if h_bp < 12 then h_bp = 12 end
      local stream = M.build_pdf_stream(rec, 0, -h_bp - 2.0, w_bp, 3.0, state)
      local lit = node.new("whatsit", "pdf_literal")
      lit.data = stream
      lit.mode = 0
      head = node.insert_before(head, cur, lit)
    end
    cur = cur.next
  end
  return head
end

function M.register_callback()
  ensure_attrs()
  if callback_registered then return end
  if luatexbase and luatexbase.add_to_callback then
    luatexbase.add_to_callback("pre_output_filter", M.on_pre_output, "tsbook.frame")
    callback_registered = true
  end
end

tsbook.frame = M
return M
