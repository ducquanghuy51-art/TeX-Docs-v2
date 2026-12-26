-- apm-noff.lua -- GR-24 / ADR-07: chỉ giữ ghép fi, fl; tắt ff (kéo theo ffi, ffl).
-- Cơ chế: xoá nhánh (f, f) khỏi mọi bảng GSUB ligature ngay khi nạp font.
-- Văn bản đầu vào không bị sửa: tên lệnh, URL, tên tệp, bookmark và lớp text
-- của PDF giữ nguyên (không chèn U+200C). "ffi" thành "f" + ghép "fi".
apm = apm or {}
apm.noff = apm.noff or { patched = 0 }

local f_code = 0x66

local function patch(tfmdata)
  local resources = tfmdata.resources
  local sequences = resources and resources.sequences
  if not sequences then return end
  local unicodes = resources.unicodes
  local f = (unicodes and unicodes['f']) or f_code
  for _, seq in ipairs(sequences) do
    if seq.type == 'gsub_ligature' and seq.steps then
      for _, step in ipairs(seq.steps) do
        local first = step.coverage and step.coverage[f]
        if type(first) == 'table' and first[f] then
          first[f] = nil
          apm.noff.patched = apm.noff.patched + 1
        end
      end
    end
  end
end

luatexbase.add_to_callback('luaotfload.patch_font', patch, 'apm.noff')

-- Tự kiểm: số glyph sau khi shaping trong hộp số n (đếm cả danh sách lồng).
local glyph_id = node.id('glyph')
local hlist_id = node.id('hlist')

local function count(head)
  local n = 0
  for item in node.traverse(head) do
    if item.id == glyph_id then
      n = n + 1
    elseif item.id == hlist_id then
      n = n + count(item.head)
    end
  end
  return n
end

function apm.noff.countglyphs(boxnumber)
  return count(tex.box[boxnumber].head)
end
