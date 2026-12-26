#!/usr/bin/env bash
# Hồi quy toàn bộ M1-M7. Chạy từ thư mục gốc alevelpm1/:
#   bash tests/py/run_all.sh
# Mã thoát 0 chỉ khi MỌI bước đạt (kể cả so pixel của demo).
set -u
cd "$(dirname "$0")/../.." || exit 2
mkdir -p build
fail=0
summary=()

step() {  # step "tên" lệnh...
  local name="$1"; shift
  local out="build/run_all.step.txt"
  if "$@" >"$out" 2>&1; then
    summary+=("ĐẠT    $name :: $(grep -E 'Kết quả|TONG' "$out" | tail -1)")
  else
    fail=1
    summary+=("TRƯỢT  $name :: $(grep -E 'Kết quả|TONG' "$out" | tail -1)")
    grep -E '^(SAI|!)' "$out" | head -12
  fi
}

# Biên dịch một file test: 0 lỗi, 0 Overfull/Underfull.
build_tex() {
  latexmk -g "tests/$1.tex" >build/stdout.txt 2>&1 || { tail -20 build/stdout.txt; return 1; }
  ! grep -E '^(Over|Under)full|^!' "build/$1.log"
}

# test-m4 tự đo: đọc dòng TONG vì latexmk vẫn trả 0 khi có mục SAI.
check_m4() {
  local line
  line=$(grep -a 'APM-M4 TONG' build/test-m4-math.log)
  echo "$line"
  echo "$line" | grep -Eq 'TONG: ([0-9]+)/\1 dat'
}

# test-m1 sinh tests/ref/spec.json: phải chạy đầu tiên.
for t in test-m1-tokens test-m2-page test-m3-opener test-m4-math test-m5-boxes \
         test-m6-exercises test-m6-checklist test-m7-toc test-m7-integration apm-demo; do
  step "biên dịch $t" build_tex "$t"
done

step "M1 hiệu chuẩn 21 chuỗi CAL" python tests/py/calibrate_fonts.py
step "M2 khổ trang, header, tab"   python tests/py/measure_drawings.py
step "M3 trang mở chương"          python tests/py/pixel_diff.py
step "M4 toán, hình"               check_m4
step "M5 hộp"                      python tests/py/measure_drawings.py m5
step "M6 bài tập, checklist"       python tests/py/measure_drawings.py m6
step "M7 mục lục"                  python tests/py/measure_spans.py toc
step "M7 tích hợp, 4 tổ hợp"       python tests/py/measure_spans.py integration
step "M7 demo 13 trang + pixel"    python tests/py/measure_spans.py demo
step "M7 SSOT"                     python tests/py/measure_spans.py ssot

rm -f build/run_all.step.txt
echo
echo "================ TỔNG KẾT ================"
printf '%s\n' "${summary[@]}"
exit $fail
