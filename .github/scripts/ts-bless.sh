#!/usr/bin/env bash
# Sinh tệp .tlg hoặc figures.md5 cho TeX-Style Library (tsbook v2).
# Thông điệp commit chứa:
#   [bless luatex <core|style1,style2> <test1 ... | all>]
#   [bless images <style1,style2>]
# Kết quả được report.sh đẩy lên nhánh ci-report: bless/<nhánh>/<mục-tiêu>/.
set -eu
line="$(printf '%s' "$MESSAGE" | grep -o '\[bless [A-Za-z0-9 _,.-]*\]' | head -1 | tr -d '[]')"
[ -n "$line" ] || exit 0
read -r _ mode targets names <<<"$line"
lib="TeX Packages/TeX-Style Packages/Library"
mkdir -p "${RUNNER_TEMP}/bless"

IFS=',' read -ra target_list <<<"$targets"
for target in "${target_list[@]}"; do
  if [ "$target" = "core" ]; then
    tdir="$lib/core"
  else
    tdir="$lib/styles/$target"
  fi
  [ -d "$tdir" ] || { echo "không có mục tiêu $target"; exit 1; }
  out="${RUNNER_TEMP}/bless/$target"
  mkdir -p "$out"

  if [ "$mode" = "images" ]; then
    echo "=== IMAGES $target ==="
    (cd "$lib/core" && l3build unpack)
    if [ "$target" != "core" ]; then
      (cd "$tdir" && l3build unpack)
    fi
    find "$lib" -maxdepth 4 \( -name "tsbook.cls" -o -name "tsstyle-plain.sty" \) || true
    if python3 "$lib/tools/tsvisual.py" --style "$target" --update --out-dir "$out"; then
      [ -f "$tdir/testfiles/figures.md5" ] && cp "$tdir/testfiles/figures.md5" "$out/"
    else
      echo "IMAGES_FAILED=$target"
    fi
    continue
  fi

  if [ "$mode" != "luatex" ]; then
    echo "tsbook v2 chỉ hỗ trợ engine luatex (nhận: $mode)"
    exit 1
  fi
  (
    if [ "$target" = "core" ] && [ -d "$lib/styles/plain" ]; then
      (cd "$lib/core" && l3build unpack)
      (cd "$lib/styles/plain" && l3build unpack)
    fi
    cd "$tdir"
    if [ "$names" = "all" ]; then
      tlist="$(ls testfiles/*.lvt | xargs -n1 basename | sed 's/\.lvt$//' | tr '\n' ' ')"
    else
      tlist="$names"
    fi
    echo "=== Blessing $target (luatex): $tlist ==="
    l3build save -e luatex $tlist
    for n in $tlist; do
      if [ -f "testfiles/$n.luatex.tlg" ]; then
        cp "testfiles/$n.luatex.tlg" "$out/"
      elif [ -f "testfiles/$n.tlg" ]; then
        cp "testfiles/$n.tlg" "$out/"
      fi
    done
  )
done
echo "BLESS_DIR=${RUNNER_TEMP}/bless" >> "$GITHUB_ENV"
