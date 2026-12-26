-- tscolor.lua — Part of tsbook (TeX-Style Library).
tsbook = tsbook or {}
if tsbook.color then
  return tsbook.color
end

local M = {}

local function clamp01(x)
  if x < 0.0 then return 0.0 end
  if x > 1.0 then return 1.0 end
  return x
end

local function fmt4(v)
  if math.abs(v) < 1e-6 then v = 0.0 end
  return string.format("%.4f", v)
end

local function cbrt(x)
  if x < 0 then return -((-x) ^ (1.0 / 3.0)) end
  return x ^ (1.0 / 3.0)
end

function M.parse_hex(hex_str)
  local s = tostring(hex_str or ""):gsub("^#+", "")
  if #s ~= 6 then return 0.0, 0.0, 0.0 end
  local r = tonumber(s:sub(1, 2), 16) or 0
  local g = tonumber(s:sub(3, 4), 16) or 0
  local b = tonumber(s:sub(5, 6), 16) or 0
  return r / 255.0, g / 255.0, b / 255.0
end

local function to_hex(r, g, b)
  return string.format("#%02X%02X%02X",
    math.floor(clamp01(r) * 255 + 0.5),
    math.floor(clamp01(g) * 255 + 0.5),
    math.floor(clamp01(b) * 255 + 0.5))
end

local function srgb_to_lin(c)
  if c <= 0.04045 then return c / 12.92 end
  return ((c + 0.055) / 1.055) ^ 2.4
end

local function lin_to_srgb(c)
  c = clamp01(c)
  if c <= 0.0031308 then return 12.92 * c end
  return 1.055 * (c ^ (1.0 / 2.4)) - 0.055
end

function M.rel_luminance(r, g, b)
  return 0.2126 * srgb_to_lin(r)
       + 0.7152 * srgb_to_lin(g)
       + 0.0722 * srgb_to_lin(b)
end

function M.contrast_ratio(hex_a, hex_b)
  local ya = M.rel_luminance(M.parse_hex(hex_a))
  local yb = M.rel_luminance(M.parse_hex(hex_b))
  local hi, lo = ya, yb
  if yb > ya then hi, lo = yb, ya end
  return (hi + 0.05) / (lo + 0.05)
end

function M.srgb_to_oklab(r, g, b)
  local rl, gl, bl = srgb_to_lin(r), srgb_to_lin(g), srgb_to_lin(b)
  local l_ = cbrt(0.4122214708 * rl + 0.5363325363 * gl + 0.0514459929 * bl)
  local m_ = cbrt(0.2119034982 * rl + 0.6806995451 * gl + 0.1073969566 * bl)
  local s_ = cbrt(0.0883024619 * rl + 0.2817188376 * gl + 0.6299787005 * bl)
  local L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
  local a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
  local bk = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
  return L, a, bk
end

function M.oklab_to_srgb(L, a, bk)
  local l_ = L + 0.3963377774 * a + 0.2158037573 * bk
  local m_ = L - 0.1055613458 * a - 0.0638541728 * bk
  local s_ = L - 0.0894841775 * a - 1.2914855480 * bk
  local l, m, s = l_ * l_ * l_, m_ * m_ * m_, s_ * s_ * s_
  local rl = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
  local gl = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
  local bl = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
  return lin_to_srgb(rl), lin_to_srgb(gl), lin_to_srgb(bl)
end

local function blend_hex(hex_a, hex_b, ratio)
  local ra, ga, ba = M.parse_hex(hex_a)
  local rb, gb, bb = M.parse_hex(hex_b)
  return to_hex(
    ra * ratio + rb * (1 - ratio),
    ga * ratio + gb * (1 - ratio),
    ba * ratio + bb * (1 - ratio))
end

local function project_print(r, g, b, role)
  local L, a, bk = M.srgb_to_oklab(r, g, b)
  local chroma = math.sqrt(a * a + bk * bk)
  if role == "ink.primary" or (chroma < 0.008 and L < 0.25) then
    return {
      fill_op = "0 0 0 1 k",
      stroke_op = "0 0 0 1 K",
      xcolor_spec = "{cmyk}{0,0,0,1}",
      xcolor_args = "[cmyk]{0,0,0,1}",
    }
  end
  local max_c = math.max(r, g, b)
  if max_c < 1e-6 then
    return {
      fill_op = "0 0 0 1 k",
      stroke_op = "0 0 0 1 K",
      xcolor_spec = "{cmyk}{0,0,0,1}",
      xcolor_args = "[cmyk]{0,0,0,1}",
    }
  end
  local k = 0.85 * (1.0 - max_c)
  local den = math.max(1.0 - k, 1e-6)
  local c = clamp01((1.0 - r - k) / den)
  local m = clamp01((1.0 - g - k) / den)
  local y = clamp01((1.0 - b - k) / den)
  if c + m + y + k > 2.80 then
    local sc = (2.80 - k) / math.max(c + m + y, 1e-6)
    c, m, y = c * sc, m * sc, y * sc
  end
  return {
    fill_op = fmt4(c) .. " " .. fmt4(m) .. " " .. fmt4(y) .. " " .. fmt4(k) .. " k",
    stroke_op = fmt4(c) .. " " .. fmt4(m) .. " " .. fmt4(y) .. " " .. fmt4(k) .. " K",
    xcolor_spec = string.format("{cmyk}{%s,%s,%s,%s}",
      fmt4(c), fmt4(m), fmt4(y), fmt4(k)),
    xcolor_args = string.format("[cmyk]{%s,%s,%s,%s}",
      fmt4(c), fmt4(m), fmt4(y), fmt4(k)),
  }
end

local DARK_MAP = {
  ["surface.canvas"] = "#12161F",
  ["surface.subtle"] = "#1A202C",
  ["surface.elevated"] = "#222A3A",
  ["ink.primary"] = "#F1F5F9",
  ["ink.secondary"] = "#CBD5E1",
  ["ink.muted"] = "#94A3B8",
}

local function project_dark_rgb(hex_str, role)
  if DARK_MAP[role] then return M.parse_hex(DARK_MAP[role]) end
  if role == "surface.highlight"
      or (type(role) == "string" and role:sub(1, 7) == "custom.") then
    return M.parse_hex(blend_hex(hex_str, "#1A202C", 0.18))
  end
  local r, g, b = M.parse_hex(hex_str)
  if type(role) == "string" and role:sub(1, 7) == "accent." then
    local L, a, bk = M.srgb_to_oklab(r, g, b)
    local Ln = math.max(0.72, 1.05 - 0.45 * L)
    local an, bn = 0.85 * a, 0.85 * bk
    local cr_hex = to_hex(M.oklab_to_srgb(Ln, an, bn))
    while M.contrast_ratio(cr_hex, "#1A202C") < 4.5 and Ln < 0.99 do
      Ln = math.min(0.99, Ln + 0.02)
      cr_hex = to_hex(M.oklab_to_srgb(Ln, an, bn))
    end
    return M.parse_hex(cr_hex)
  end
  return r, g, b
end

function M.project(hex_str, mode, color_mode, role_hint)
  local r, g, b = M.parse_hex(hex_str)
  if color_mode == "gray" then
    local L = M.srgb_to_oklab(r, g, b)
    local gv = lin_to_srgb(L * L * L)
    return {
      fill_op = fmt4(gv) .. " g",
      stroke_op = fmt4(gv) .. " G",
      xcolor_spec = "{gray}{" .. fmt4(gv) .. "}",
      xcolor_args = "[gray]{" .. fmt4(gv) .. "}",
    }
  end
  if color_mode == "dark" then
    r, g, b = project_dark_rgb(hex_str, role_hint or "")
  elseif mode == "print" then
    return project_print(r, g, b, role_hint or "")
  end
  local rgb = fmt4(r) .. " " .. fmt4(g) .. " " .. fmt4(b)
  return {
    fill_op = rgb .. " rg",
    stroke_op = rgb .. " RG",
    xcolor_spec = string.format("{rgb}{%s,%s,%s}", fmt4(r), fmt4(g), fmt4(b)),
    xcolor_args = string.format("[rgb]{%s,%s,%s}", fmt4(r), fmt4(g), fmt4(b)),
  }
end

function M.tint(hex_str, canvas_hex, ratio, mode, color_mode, role_hint)
  local k = tonumber(ratio) or 0.1
  if k < 0 then k = 0 elseif k > 1 then k = 1 end
  return M.project(blend_hex(hex_str, canvas_hex, k), mode, color_mode,
    role_hint)
end

tsbook.color = M
return M
