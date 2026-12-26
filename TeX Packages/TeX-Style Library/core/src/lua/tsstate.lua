-- tsstate.lua — Part of tsbook (TeX-Style Library).
tsbook = tsbook or {}
if tsbook.state then
  return tsbook.state
end

local M = {}

local data = {
  schema_version = 2,
  digest = "",
  toc = {},
  terms = {},
  exams = {},
}
local prev_digest = ""
local deferred = {
  solutions = {},
  hints = {},
  answers = {},
}

local function fnv1a_hex(str)
  local hash = 0x811C9DC5
  for i = 1, #str do
    hash = hash ~ str:byte(i)
    hash = (hash * 0x01000193) & 0xFFFFFFFF
  end
  return string.format("%08x", hash)
end

local function quote(s)
  return string.format("%q", tostring(s or ""))
end

local function serialize_toc()
  local out = { "  toc = {" }
  for _, e in ipairs(data.toc) do
    out[#out + 1] = string.format(
      "    { level = %s, num = %s, title = %s, page = %d, dest = %s },",
      quote(e.level), quote(e.num), quote(e.title),
      tonumber(e.page) or 0, quote(e.dest))
  end
  out[#out + 1] = "  },"
  return table.concat(out, "\n")
end

local function serialize_terms()
  local out = { "  terms = {" }
  for _, t in ipairs(data.terms) do
    local ps = {}
    for _, p in ipairs(t.pages or {}) do ps[#ps + 1] = tostring(p) end
    out[#out + 1] = string.format(
      "    { term = %s, en = %s, def = %s, pages = { %s } },",
      quote(t.term), quote(t.en), quote(t.def), table.concat(ps, ", "))
  end
  out[#out + 1] = "  },"
  return table.concat(out, "\n")
end

local function serialize_exams()
  local keys = {}
  for k in pairs(data.exams) do keys[#keys + 1] = k end
  table.sort(keys)
  local out = { "  exams = {" }
  for _, k in ipairs(keys) do
    local e = data.exams[k]
    out[#out + 1] = string.format(
      "    [%s] = { declared_total = %.4f, "
        .. "computed_total = %.4f, question_count = %d },",
      quote(k), tonumber(e.declared_total) or 0,
      tonumber(e.computed_total) or 0, tonumber(e.question_count) or 0)
  end
  out[#out + 1] = "  },"
  return table.concat(out, "\n")
end

function M.reset()
  data = { schema_version = 2, digest = "", toc = {}, terms = {}, exams = {} }
  deferred = { solutions = {}, hints = {}, answers = {} }
end

function M.load(jobname)
  local path = tostring(jobname) .. ".tsstate.lua"
  local f = loadfile(path, "t", {})
  if not f then
    prev_digest = ""
    return false
  end
  local ok, loaded = pcall(f)
  if ok and type(loaded) == "table" and loaded.schema_version == 2 then
    prev_digest = tostring(loaded.digest or "")
    data.toc = loaded.toc or {}
    data.terms = loaded.terms or {}
    data.exams = loaded.exams or {}
    return true
  end
  prev_digest = ""
  return false
end

function M.record_toc(entry)
  if type(entry) == "table" then
    data.toc[#data.toc + 1] = entry
  end
end

function M.record_term(entry)
  if type(entry) == "table" then
    data.terms[#data.terms + 1] = entry
  end
end

function M.record_exam_score(exam_id, q_score, declared_total)
  local id = tostring(exam_id or "default")
  local rec = data.exams[id]
  if not rec then
    rec = { declared_total = 0.0, computed_total = 0.0, question_count = 0 }
    data.exams[id] = rec
  end
  if declared_total ~= nil then
    rec.declared_total = tonumber(declared_total) or rec.declared_total
  end
  if q_score ~= nil then
    rec.computed_total = rec.computed_total + (tonumber(q_score) or 0.0)
    rec.question_count = rec.question_count + 1
  end
  return rec
end

function M.push_deferred(kind, chapter_num, item_meta, tex_tokens)
  local bucket = deferred[kind]
  if not bucket then
    bucket = {}
    deferred[kind] = bucket
  end
  bucket[#bucket + 1] = {
    chapter = tonumber(chapter_num) or 0,
    meta = item_meta or {},
    tokens = tostring(tex_tokens or ""),
  }
end

function M.pop_deferred(kind, scope, chapter_num)
  local bucket = deferred[kind] or {}
  local ch = tonumber(chapter_num) or 0
  local kept, result = {}, {}
  for _, item in ipairs(bucket) do
    if scope == "all" or item.chapter == ch then
      result[#result + 1] = item
    else
      kept[#kept + 1] = item
    end
  end
  deferred[kind] = kept
  return result
end

function M.get_data()
  return data
end

function M.save(jobname)
  local body = table.concat({
    serialize_toc(),
    serialize_terms(),
    serialize_exams(),
  }, "\n")
  local digest = fnv1a_hex(body)
  data.digest = digest
  local content = "return {\n  schema_version = 2,\n  digest = "
    .. quote(digest) .. ",\n" .. body .. "\n}\n"
  local path = tostring(jobname) .. ".tsstate.lua"
  local fh = io.open(path, "wb")
  if fh then
    fh:write(content)
    fh:close()
  end
  return digest == prev_digest
end

tsbook.state = M
return M
