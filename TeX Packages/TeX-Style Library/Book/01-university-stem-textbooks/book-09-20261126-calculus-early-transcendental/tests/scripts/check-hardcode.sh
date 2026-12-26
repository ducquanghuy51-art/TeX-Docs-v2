#!/bin/sh
# Gate: no literal length outside calcet-tokens.sty and the declared places (see check_hardcode.py). Exit 1 if any.
# Usage: tests/check-hardcode.sh [project dir]
here=$(dirname "$0")
PY=$(command -v python3 || command -v python)
exec "$PY" -X utf8 "$here/check_hardcode.py" "${1:-$here/..}"
