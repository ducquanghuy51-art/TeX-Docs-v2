-- apm-dumptokens.lua -- sổ đăng ký token và xuất tests/ref/spec.json (SSOT).
apm = apm or {}
apm.registry = apm.registry or { order = {}, byname = {} }

local reg = apm.registry

-- Mỗi token được ghi đúng giá trị nguồn (chuỗi), không qua làm tròn của TeX.
function apm.register(name, kind, value, id, status)
  if not reg.byname[name] then
    reg.order[#reg.order + 1] = name
  end
  reg.byname[name] = { kind = kind, value = value, id = id, status = status }
end

local function esc(s)
  s = s:gsub('\\', '\\\\'):gsub('"', '\\"')
  s = s:gsub('%c', function(c) return string.format('\\u%04x', c:byte()) end)
  return s
end

local function quote(s) return '"' .. esc(s) .. '"' end

function apm.dumptokens(path)
  local rows = {}
  for _, name in ipairs(reg.order) do
    local t = reg.byname[name]
    local fields = {
      '"kind": ' .. quote(t.kind),
      '"value": ' .. quote(t.value),
      '"id": ' .. quote(t.id),
      '"status": ' .. quote(t.status),
    }
    -- Giá trị số (bp hoặc thuần) cho script Python.
    local num = t.value:match('^(-?[%d%.]+)bp$') or t.value:match('^(-?[%d%.]+)$')
    if num and t.kind ~= 'color' and t.kind ~= 'cal-text' then
      fields[#fields + 1] = '"number": ' .. string.format('%.6g', tonumber(num))
    end
    rows[#rows + 1] = '    ' .. quote(name) .. ': {' .. table.concat(fields, ', ') .. '}'
  end
  local f, err = io.open(path, 'w')
  if not f then
    tex.error('[APM] cannot write ' .. path .. ': ' .. tostring(err))
    return
  end
  f:write('{\n  "generator": "apm-dumptokens.lua",\n  "unit": "bp",\n  "tokens": {\n')
  f:write(table.concat(rows, ',\n'))
  f:write('\n  }\n}\n')
  f:close()
  texio.write_nl('APM: wrote ' .. #reg.order .. ' tokens to ' .. path)
end
