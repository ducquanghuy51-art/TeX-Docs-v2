"""Ghi tung phep SO VOI TRANG GOC de report.py lap bao cao sai lech tung trang.

Moi script so goi rec() / rec_iou() ngay tai cho no quyet dinh dat hay truot,
nen bao cao lay dung so lieu da dung de nghiem thu. Moi script ghi mot tep rieng,
tep duoc tao lai moi lan chay.
"""
import atexit
import json
import numbers
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent / "build" / "report"
_rows = []
_name = pathlib.Path(sys.argv[0]).stem or "unknown"


def _num(v):
    return isinstance(v, numbers.Real) and not isinstance(v, bool)


def rec(pdf, label, got, want, ok, exc=None):
    """pdf: so trang trong PDF sach goc. got/want: so do (ban dung / goc).
    exc: ly do ngoai le nguon (chuoi trong KNOWN cua script goi)."""
    dev = float(got - want) if _num(got) and _num(want) else None
    _rows.append(dict(pdf=int(pdf), label=str(label), dev=dev, ok=bool(ok),
                      exc=bool(exc and not ok), why=exc if exc and not ok else None))


def rec_iou(pdf, label, value, ok, exc=None):
    _rows.append(dict(pdf=int(pdf), label=str(label), iou=float(value), dev=None,
                      ok=bool(ok), exc=bool(exc and not ok),
                      why=exc if exc and not ok else None))


def rec_skip(pdf, label):
    """Phep do CO CHU Y khong thuc hien (vung trang thu khong dung lai)."""
    _rows.append(dict(pdf=int(pdf), label=str(label), dev=None, ok=True,
                      exc=False, why=None, skip=True))


@atexit.register
def _dump():
    if _rows:
        DIR.mkdir(parents=True, exist_ok=True)
        (DIR / f"{_name}.jsonl").write_text(
            "".join(json.dumps(r) + "\n" for r in _rows), encoding="utf-8")
