"""artlib.py -- phần dùng chung của gen_header.py / gen_corner.py.

Ghi PDF vector DeviceCMYK thuần Python (không cần thư viện ngoài).
Kích thước đọc từ igcse-tokens.sty, màu đọc từ igcse-colors.sty (một nguồn).
Tọa độ trong các script: gốc ở góc TRÊN-trái, y tăng xuống dưới, đơn vị bp.
"""
import re
import zlib
from pathlib import Path

ASSETS = Path(__file__).resolve().parent
ROOT = ASSETS.parent
OUT = ASSETS / "out"


def token(name):
    text = (ROOT / "igcse-tokens.sty").read_text(encoding="utf-8")
    m = re.search(r"(?<![\w.])%s=(-?[\d.]+)bp" % re.escape(name), text)
    if not m:
        raise KeyError(f"không thấy token {name}")
    return float(m.group(1))


def cmyk(name):
    text = (ROOT / "igcse-colors.sty").read_text(encoding="utf-8")
    m = re.search(r"\\definecolor\{%s\}\{cmyk\}\{([^}]*)\}" % name, text)
    if not m:
        raise KeyError(f"không thấy màu {name}")
    return tuple(float(v) for v in m.group(1).split(","))


def interp(grid, u, v):
    """Nội suy song tuyến trên lưới grid[hàng][cột], u, v trong [0, 1]."""
    rows, cols = len(grid), len(grid[0])
    x = min(max(u, 0.0), 1.0) * (cols - 1)
    y = min(max(v, 0.0), 1.0) * (rows - 1)
    i, j = min(int(x), cols - 2), min(int(y), rows - 2)
    a, b = x - i, y - j
    top = grid[j][i] * (1 - a) + grid[j][i + 1] * a
    low = grid[j + 1][i] * (1 - a) + grid[j + 1][i + 1] * a
    return top * (1 - b) + low * b


def mirror(grid):
    return [row[::-1] for row in grid]


def mesh_shading(grid, base, w, h, nx=48, ny=20):
    """Lưới tam giác Gouraud (ShadingType 5): nền chuyển tông base*t -> trắng."""
    data = bytearray()
    for j in range(ny + 1):
        for i in range(nx + 1):
            u, v = i / nx, j / ny
            t = min(max(interp(grid, u, v), 0.0), 1.0)
            x = int(round(u * 65535))
            y = int(round((1 - v) * 65535))
            data += x.to_bytes(2, "big") + y.to_bytes(2, "big")
            data += bytes(int(round(c * t * 255)) for c in base)
    head = ("/ShadingType 5 /ColorSpace /DeviceCMYK /BitsPerCoordinate 16 "
            "/BitsPerComponent 8 /VerticesPerRow %d "
            "/Decode [0 %.3f 0 %.3f 0 1 0 1 0 1 0 1]" % (nx + 1, w, h))
    return head, bytes(data)


def stroke_curves(curves, grid, base, w, h, line_w, boost, levels=40):
    """Vẽ họ đường cong; độ đậm theo nền tại chỗ + boost, tắt dần xuống đáy."""
    buckets = {}
    for pts in curves:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            u, v = (x0 + x1) / 2 / w, (y0 + y1) / 2 / h
            # chỉ bỏ đoạn nằm HẲN ngoài khung; đoạn cắt mép phải được giữ,
            # nếu không asset hẹp (ART-HL) bị hở nét ở mép
            if (max(x0, x1) < -1 or min(x0, x1) > w + 1
                    or max(y0, y1) < -1 or min(y0, y1) > h + 1):
                continue
            bg = interp(grid, u, v)
            fade = min(max((1.04 - v) / 0.62, 0.0), 1.0)
            t = min(bg + boost * fade, 1.0)
            k = int(round(t * levels))
            if k:
                buckets.setdefault(k, []).append((x0, h - y0, x1, h - y1))
    ops = ["%.3f w 1 J 1 j" % line_w]
    for k in sorted(buckets):
        t = k / levels
        ops.append("%.4f %.4f %.4f %.4f K" % tuple(c * t for c in base))
        ops += ["%.2f %.2f m %.2f %.2f l" % s for s in buckets[k]]
        ops.append("S")
    return "\n".join(ops)


def write_pdf(path, w, h, shading, drawing):
    """Một trang w x h: vẽ shading rồi vẽ nét, cắt theo khung trang."""
    def stream(head, raw):
        comp = zlib.compress(raw, 9)
        return (b"<< %s /Length %d /Filter /FlateDecode >>\nstream\n"
                % (head.encode(), len(comp))) + comp + b"\nendstream"

    content = "q 0 0 %.3f %.3f re W n\nq /Sh0 sh Q\n%s\nQ\n" % (w, h, drawing)
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        ("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.3f %.3f] "
         "/Resources << /Shading << /Sh0 5 0 R >> >> /Contents 4 0 R >>" % (w, h)).encode(),
        stream("", content.encode()),
        stream(*shading),
    ]
    pdf = bytearray(b"%PDF-1.5\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for n, body in enumerate(objs, 1):
        offsets.append(len(pdf))
        pdf += b"%d 0 obj\n" % n + body + b"\nendobj\n"
    xref = len(pdf)
    pdf += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    pdf += b"".join(b"%010d 00000 n \n" % o for o in offsets)
    pdf += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(bytes(pdf))
