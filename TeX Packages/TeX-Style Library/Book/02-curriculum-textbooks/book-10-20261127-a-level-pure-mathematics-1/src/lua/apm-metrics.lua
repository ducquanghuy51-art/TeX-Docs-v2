-- apm-metrics.lua -- đo độ rộng chuỗi hiệu chuẩn CAL (GR-15).
apm = apm or {}
apm.metrics = apm.metrics or { order = {}, rows = {} }

local sp_per_bp = 65536 * 72.27 / 72
local m = apm.metrics

function m.record(id, boxnumber)
  local width = tex.box[boxnumber].width / sp_per_bp
  if not m.rows[id] then m.order[#m.order + 1] = id end
  m.rows[id] = width
  return width
end

function m.format(width) tex.sprint(string.format('%.2f', width)) end

function m.dump(path, fontset)
  local lines = {}
  for _, id in ipairs(m.order) do
    lines[#lines + 1] = string.format('    "%s": %.4f', id, m.rows[id])
  end
  local fh, err = io.open(path, 'w')
  if not fh then
    tex.error('[APM] cannot write ' .. path .. ': ' .. tostring(err))
    return
  end
  fh:write('{\n  "fonts": "' .. fontset .. '",\n  "widths_bp": {\n')
  fh:write(table.concat(lines, ',\n'))
  fh:write('\n  }\n}\n')
  fh:close()
end
