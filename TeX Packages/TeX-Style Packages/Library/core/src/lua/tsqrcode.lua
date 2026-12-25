-- tsqrcode.lua — Part of tsbook (TeX-Style Library).
-- Byte-mode QR encoder (Version 1..6, ECC level M) over GF(2^8) poly 0x11D.
tsbook = tsbook or {}
if tsbook.qrcode then
  return tsbook.qrcode
end

local M = {}

local GF_EXP = {}
local GF_LOG = {}
do
  local x = 1
  for i = 0, 254 do
    GF_EXP[i] = x
    GF_LOG[x] = i
    x = x << 1
    if x >= 256 then x = x ~ 0x11D end
  end
  for i = 255, 510 do
    GF_EXP[i] = GF_EXP[i - 255]
  end
end

local function gf_mul(a, b)
  if a == 0 or b == 0 then return 0 end
  return GF_EXP[GF_LOG[a] + GF_LOG[b]]
end

local function rs_generator(deg)
  local g = { 1 }
  for i = 0, deg - 1 do
    local nxt = {}
    for j = 1, #g + 1 do nxt[j] = 0 end
    local root = GF_EXP[i]
    for j = 1, #g do
      nxt[j] = nxt[j] ~ g[j]
      nxt[j + 1] = nxt[j + 1] ~ gf_mul(g[j], root)
    end
    g = nxt
  end
  return g
end

local function rs_encode(data, ec_len)
  local gen = rs_generator(ec_len)
  local buf = {}
  for i = 1, #data do buf[i] = data[i] end
  for i = 1, ec_len do buf[#data + i] = 0 end
  for i = 1, #data do
    local coef = buf[i]
    if coef ~= 0 then
      for j = 1, #gen do
        buf[i + j - 1] = buf[i + j - 1] ~ gf_mul(gen[j], coef)
      end
    end
  end
  local ec = {}
  for i = 1, ec_len do ec[i] = buf[#data + i] end
  return ec
end

-- Version table (M level): { total_data_bytes, ec_per_block, align_pos }
local VER_INFO = {
  [1] = { 16, 10, {} },
  [2] = { 28, 16, { 6, 18 } },
  [3] = { 44, 26, { 6, 22 } },
  [4] = { 64, 18, { 6, 26 } },
  [5] = { 86, 24, { 6, 30 } },
  [6] = { 108, 16, { 6, 34 } },
}

local function choose_version(len)
  for v = 1, 6 do
    if len + 2 <= VER_INFO[v][1] then return v end
  end
  return 6
end

local function build_codewords(text, ver)
  local cap = VER_INFO[ver][1]
  local bits = {}
  local function push_bits(val, n)
    for i = n - 1, 0, -1 do
      bits[#bits + 1] = (val >> i) & 1
    end
  end
  local n = math.min(#text, cap - 2)
  push_bits(4, 4) -- Byte mode
  push_bits(n, 8)
  for i = 1, n do push_bits(text:byte(i), 8) end
  local max_bits = cap * 8
  for _ = 1, math.min(4, max_bits - #bits) do bits[#bits + 1] = 0 end
  while #bits % 8 ~= 0 do bits[#bits + 1] = 0 end
  local cw = {}
  for i = 1, #bits, 8 do
    local b = 0
    for j = 0, 7 do b = (b << 1) | bits[i + j] end
    cw[#cw + 1] = b
  end
  local pad = { 0xEC, 0x11 }
  local p = 1
  while #cw < cap do
    cw[#cw + 1] = pad[p]
    p = (p == 1) and 2 or 1
  end
  return cw
end

local function place_finder(mat, r0, c0)
  for r = 0, 6 do
    for c = 0, 6 do
      local dark = (r == 0 or r == 6 or c == 0 or c == 6)
                or (r >= 2 and r <= 4 and c >= 2 and c <= 4)
      mat[r0 + r][c0 + c] = dark and 1 or 0
    end
  end
end

local function make_matrix(size)
  local mat = {}
  for r = 1, size do
    mat[r] = {}
    for c = 1, size do mat[r][c] = -1 end
  end
  return mat
end

function M.encode(text)
  local s = tostring(text or "")
  local ver = choose_version(#s)
  local size = 17 + 4 * ver
  local mat = make_matrix(size)
  place_finder(mat, 1, 1)
  place_finder(mat, 1, size - 6)
  place_finder(mat, size - 6, 1)
  for i = 8, size - 7 do
    local v = (i % 2 == 1) and 1 or 0
    if mat[7][i] == -1 then mat[7][i] = v end
    if mat[i][7] == -1 then mat[i][7] = v end
  end
  local cw = build_codewords(s, ver)
  local ec = rs_encode(cw, VER_INFO[ver][2])
  local all_bits = {}
  for _, byte in ipairs(cw) do
    for i = 7, 0, -1 do all_bits[#all_bits + 1] = (byte >> i) & 1 end
  end
  for _, byte in ipairs(ec) do
    for i = 7, 0, -1 do all_bits[#all_bits + 1] = (byte >> i) & 1 end
  end
  local idx = 1
  for c = size, 1, -2 do
    if c == 7 then c = 6 end
    for r = size, 1, -1 do
      for dx = 0, 1 do
        local cc = c - dx
        if cc >= 1 and mat[r][cc] == -1 then
          local bit = all_bits[idx] or 0
          idx = idx + 1
          if (r + cc) % 2 == 0 then bit = bit ~ 1 end
          mat[r][cc] = bit
        end
      end
    end
  end
  return mat, size, ver
end

function M.pdf_stream(text, size_bp, color_op)
  local mat, n = M.encode(text)
  local cell = (tonumber(size_bp) or 42.0) / (n + 2)
  local rects = { "q", color_op or "0 0 0 rg" }
  for r = 1, n do
    local c = 1
    while c <= n do
      if mat[r][c] == 1 then
        local c0 = c
        while c <= n and mat[r][c] == 1 do c = c + 1 end
        local x = c0 * cell
        local y = (n - r + 1) * cell
        local w = (c - c0) * cell
        rects[#rects + 1] = string.format(
          "%.3f %.3f %.3f %.3f re", x, y, w, cell)
      else
        c = c + 1
      end
    end
  end
  rects[#rects + 1] = "f Q"
  return table.concat(rects, "\n")
end

tsbook.qrcode = M
return M
