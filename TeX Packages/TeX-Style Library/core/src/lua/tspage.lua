-- tspage.lua — Part of tsbook (TeX-Style Library).
tsbook = tsbook or {}
if tsbook.page then
  return tsbook.page
end

local M = {}
local SP_TO_BP = 72.0 / (72.27 * 65536.0)
local xobj_cache = {}

local function fmt_bp(v)
  if math.abs(v) < 1e-6 then v = 0 end
  return string.format("%.4f", v)
end

local function register_pageresource(res_name, obj_num)
  if not (pdf and pdf.getpageresources and pdf.setpageresources) then return end
  local cur = pdf.getpageresources() or ""
  local entry = res_name .. " " .. tostring(obj_num) .. " 0 R"
  if cur:find(res_name, 1, true) then return end
  if cur:find("/XObject%s*<<") then
    cur = cur:gsub("(/XObject%s*<<)", "%1 " .. entry .. " ", 1)
  else
    cur = cur .. " /XObject << " .. entry .. " >>"
  end
  pdf.setpageresources(cur)
end

function M.get_xobject(key, bbox_bp, stream_str)
  local cached = xobj_cache[key]
  if cached then
    register_pageresource(cached.name, cached.obj)
    return cached.name
  end
  if not (pdf and pdf.immediateobj) then
    return "/TSFm0"
  end
  local attr = string.format(
    "/Type /XObject /Subtype /Form /BBox [%s]", bbox_bp)
  local obj_num = pdf.immediateobj("stream", stream_str, attr)
  local res_name = "/TSFm" .. tostring(obj_num)
  xobj_cache[key] = { name = res_name, obj = obj_num }
  register_pageresource(res_name, obj_num)
  return res_name
end

local function crop_marks_stream(pw, ph, bleed)
  local len = math.min(bleed * 2.5, 12.0)
  local g = "q 0 0 0 1 K 0.35 w "
  local lines = {
    string.format("%s %s m %s %s l S",
      fmt_bp(bleed), fmt_bp(ph), fmt_bp(bleed), fmt_bp(ph - len)),
    string.format("%s %s m %s %s l S",
      fmt_bp(0), fmt_bp(ph - bleed), fmt_bp(len), fmt_bp(ph - bleed)),
    string.format("%s %s m %s %s l S",
      fmt_bp(pw - bleed), fmt_bp(ph), fmt_bp(pw - bleed), fmt_bp(ph - len)),
    string.format("%s %s m %s %s l S",
      fmt_bp(pw), fmt_bp(ph - bleed), fmt_bp(pw - len), fmt_bp(ph - bleed)),
    string.format("%s 0 m %s %s l S",
      fmt_bp(bleed), fmt_bp(bleed), fmt_bp(len)),
    string.format("0 %s m %s %s l S",
      fmt_bp(bleed), fmt_bp(len), fmt_bp(bleed)),
    string.format("%s 0 m %s %s l S",
      fmt_bp(pw - bleed), fmt_bp(pw - bleed), fmt_bp(len)),
    string.format("%s %s m %s %s l S",
      fmt_bp(pw), fmt_bp(bleed), fmt_bp(pw - len), fmt_bp(bleed)),
  }
  return g .. table.concat(lines, " ") .. " Q"
end

local function append_xobj(parts, key, bbox, stream)
  local name = M.get_xobject(key, bbox, stream)
  parts[#parts + 1] = "q " .. name .. " Do Q"
end

function M.shipout_background(page_num, chapter_num, is_empty_page, cfg)
  local pw = tonumber(cfg.pw_bp) or 498.8976
  local ph = tonumber(cfg.ph_bp) or 708.6614
  local bbox = string.format("0 0 %s %s", fmt_bp(pw), fmt_bp(ph))
  local parts = {}

  if cfg.color_mode == "dark" then
    local bg = cfg.canvas_op or "0.0706 0.0863 0.1216 rg"
    append_xobj(parts, "dark:" .. bbox .. bg, bbox,
      string.format("q %s 0 0 %s %s re f Q", bg, fmt_bp(pw), fmt_bp(ph)))
  end
  if cfg.mode == "print" then
    local bleed = tonumber(cfg.bleed_bp) or 8.5039
    append_xobj(parts, "crop:" .. bbox, bbox, crop_marks_stream(pw, ph, bleed))
  end

  if not is_empty_page then
    local odd = (tonumber(page_num) or 1) % 2 == 1
    local acc = cfg.accent_op or "0.1137 0.3059 0.8471 rg"
    local bw = tonumber(cfg.bar_bp) or 8.5039
    local arch = cfg.header_archetype or "clean-rule"
    if arch == "edge-bar" then
      local x = odd and (pw - bw) or 0
      local key = string.format("edge:%s:%s:%s", odd and "o" or "e", bbox, acc)
      append_xobj(parts, key, bbox,
        string.format("q %s %s 0 %s %s re f Q", acc, fmt_bp(x), fmt_bp(bw), fmt_bp(ph)))
    elseif arch == "chapter-tabs" and (tonumber(chapter_num) or 0) > 0 then
      local ch = tonumber(chapter_num) or 1
      local y_top = ph - (51.0 + (ch - 1) * 56.7)
      local x = odd and (pw - bw * 2.2) or 0
      local key = string.format("tab:%d:%s:%s", ch, odd and "o" or "e", acc)
      append_xobj(parts, key, bbox,
        string.format("q %s %s %s %s 34 re f Q",
          acc, fmt_bp(x), fmt_bp(math.max(20, y_top)), fmt_bp(bw * 2.2)))
    elseif arch == "top-band" then
      local key = "topband:" .. bbox .. acc
      append_xobj(parts, key, bbox,
        string.format("q %s 0 %s %s 14 re f Q", acc, fmt_bp(ph - 14), fmt_bp(pw)))
    end
  end

  if #parts == 0 then return "" end
  local body = table.concat(parts, "\n")
  if cfg.tagged then
    return "/Artifact BMC\n" .. body .. "\nEMC"
  end
  return body
end

function M.write_grid_box(kind, lines, width_sp, step_sp, color_op)
  local w_bp = (tonumber(width_sp) or 0) * SP_TO_BP
  local s_bp = (tonumber(step_sp) or 0) * SP_TO_BP
  local n = math.max(1, tonumber(lines) or 1)
  local h_bp = n * s_bp
  if kind == "blank" then
    return string.format("q Q")
  end
  local out = { "q", color_op or "0.7961 0.8353 0.8824 RG", "0.35 w" }
  if kind == "dots" then
    out[#out + 1] = "[0.4 6] 0 d 1 J"
  end
  for i = 1, n do
    local y = -i * s_bp
    out[#out + 1] = string.format("0 %s m %s %s l S",
      fmt_bp(y), fmt_bp(w_bp), fmt_bp(y))
  end
  out[#out + 1] = "Q"
  local key = string.format("grid:%s:%d:%.1f:%.1f:%s",
    kind, n, w_bp, h_bp, color_op or "")
  local bbox = string.format("0 %s %s 0", fmt_bp(-h_bp - 1), fmt_bp(w_bp + 1))
  local name = M.get_xobject(key, bbox, table.concat(out, "\n"))
  return "q " .. name .. " Do Q"
end

tsbook.page = M
return M
