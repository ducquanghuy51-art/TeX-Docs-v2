"""headermesh.py -- hình học lưới dây của header: MỘT bức vẽ chung cho mọi header.

Mỗi header (cao/thấp, recto/verso) là một cửa sổ cắt từ bức vẽ này.
Điểm điều khiển spline được đặt TAY khi quan sát mẫu phóng to (không dò nét
tự động, không trích dữ liệu vẽ). Đơn vị khi khai báo: nửa bp trên hệ toạ độ
trang của header cao recto; build() đổi sang bp.

Cấu trúc:  vòng xuyến = 3 đường lồng nhau HOLE ⊂ BAND ⊂ RIM
           HOLE..BAND: dải gân dày (vòng nhỏ);  BAND..RIM: lưới hình thoi
           bên trái: các họ đường "loft" giữa hai spline biên, nếp gấp chéo,
           chùm cung góc trên-trái;  bên phải: quạt đường (cho cửa sổ verso).
"""
import math

HOLE = [(880, -30), (852, 0), (838, 28), (848, 44), (878, 56), (920, 63),
        (970, 61), (1030, 50), (1080, 32), (1125, 8), (1165, -30)]
BAND = [(850, -30), (800, 15), (785, 55), (800, 90), (840, 108), (900, 120),
        (970, 120), (1050, 106), (1125, 80), (1190, 42), (1262, -24)]
RIM = [(802, -30), (718, 35), (676, 90), (676, 135), (706, 185), (775, 230),
       (880, 258), (990, 261), (1100, 241), (1205, 207), (1320, 152)]

# búi cuộn: tâm các vòng chạy theo KNOT, bán kính biến thiên
KNOT = [(806, -16), (762, 26), (752, 62), (772, 96), (812, 112), (868, 118)]
# vòng ngoài thứ hai, nằm giữa BAND và RIM ở nửa trái
COIL = [(826, -30), (752, 36), (728, 88), (742, 132), (792, 166), (872, 184),
        (968, 180), (1068, 156), (1158, 114), (1232, 50), (1290, -30)]

# họ đường: (biên 0, biên 1, số đường, đậm, dày)
SHEETS = [
    # dòng chảy võng từ trên-trái xuống vòng xuyến
    ([(190, -20), (300, 25), (430, 55), (560, 68), (680, 79), (790, 74)],
     [(-30, 92), (110, 166), (280, 208), (450, 219), (620, 202), (780, 236)], 15, 0.40, 0.24),
    ([(40, -70), (200, -52), (330, -18), (450, -6), (600, -8), (730, -44)],
     [(190, -20), (300, 25), (430, 55), (560, 68), (680, 79), (790, 74)], 5, 0.30, 0.22),
    # họ cắt ngang, đi từ dưới-trái lên trên-phải
    ([(-30, 238), (90, 200), (220, 128), (310, 58), (420, -20)],
     [(390, 266), (545, 225), (645, 160), (704, 80), (762, -14)], 23, 0.34, 0.22),
    ([(-30, 150), (40, 112), (96, 72), (148, 30), (206, -20)],
     [(-30, 238), (90, 200), (220, 128), (310, 58), (420, -20)], 7, 0.26, 0.20),
    # nếp gấp: vài đường sát nhau
    ([(-30, 238), (90, 200), (220, 128), (310, 58), (420, -20)],
     [(-30, 226), (96, 194), (232, 126), (322, 58), (434, -20)], 5, 0.46, 0.24),
    # chùm cung góc trên-trái
    ([(-30, 44), (14, 26), (52, 0), (78, -26)],
     [(-30, 100), (52, 64), (108, 18), (140, -26)], 11, 0.48, 0.24),
    ([(-30, 62), (22, 44), (74, 6), (96, -26)],
     [(-30, 71), (28, 51), (82, 11), (106, -26)], 5, 0.62, 0.26),
    # quạt bên phải (chỉ lộ khi cửa sổ verso dịch sang phải)
    ([(970, 120), (1106, 102), (1206, 74), (1292, 10), (1385, -62), (1470, -90)],
     [(880, 258), (1012, 261), (1136, 238), (1292, 176), (1435, 104), (1520, 60)],
     17, 0.36, 0.23),
    ([(1196, -40), (1236, 120), (1196, 300)],
     [(1450, -40), (1520, 120), (1500, 300)], 15, 0.22, 0.20),
]


def spline(pts, s):
    """Catmull-Rom, s thuộc [0, 1] chia đều theo đoạn."""
    n = len(pts) - 1
    x = min(max(s, 0.0), 1.0) * n
    i = min(int(x), n - 1)
    t = x - i
    p0, p1, p2, p3 = (pts[min(max(k, 0), n)] for k in (i - 1, i, i + 1, i + 2))
    return tuple(
        0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
               + (3 * b - 3 * c + d - a) * t ** 3)
        for a, b, c, d in zip(p0, p1, p2, p3))


def lerp(p, q, k):
    return p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k


def loft(edge0, edge1, k, steps=70):
    return [lerp(spline(edge0, i / steps), spline(edge1, i / steps), k)
            for i in range(steps + 1)]


def lattice(count, twist, steps=26):
    """Nan chéo BAND -> RIM, phồng nhẹ để mắt lưới cong như mặt xuyến."""
    out = []
    for n in range(-int(abs(twist) * count), count + int(abs(twist) * count) + 1):
        s0, pts = n / count, []
        for i in range(steps + 1):
            t = i / steps
            s = s0 + twist * math.sin(t * math.pi / 2)
            if 0.0 <= s <= 1.0:
                pts.append(lerp(spline(BAND, s), spline(RIM, s),
                                math.sin(t * math.pi / 2) ** 1.15))
        if len(pts) > 1:
            out.append(pts)
    return out


def ribs(count, lead, width, edge0, edge1, first=0.0, last=1.0, steps=34):
    """Dải gân: các vòng mở nối hai đường edge0, edge1."""
    out = []
    for n in range(count):
        s = first + (last - first) * n / (count - 1)
        p, q = edge0(s), edge1(min(s + lead, 1.0))
        cx, cy = lerp(p, q, 0.5)
        ax, ay = (q[0] - p[0]) / 2, (q[1] - p[1]) / 2
        out.append([(cx + ax * math.cos(a) - ay * 2 * width * math.sin(a),
                     cy + ay * math.cos(a) + ax * 2 * width * math.sin(a))
                    for a in (2 * math.pi * i / steps for i in range(steps + 1))])
    return out


def knot(count=24, rx=23.0, ry=11.0, steps=36):
    """Các vòng elip nghiêng xếp dọc KNOT, to dần ở giữa."""
    out = []
    for n in range(count):
        s = n / (count - 1)
        cx, cy = spline(KNOT, s)
        qx, qy = spline(KNOT, min(s + 0.04, 1.0))
        px, py = spline(KNOT, max(s - 0.04, 0.0))
        rot = math.atan2(qy - py, qx - px) + 1.05
        size = 0.55 + 0.45 * math.sin(math.pi * s)
        c, d = math.cos(rot), math.sin(rot)
        out.append([(cx + rx * size * math.cos(a) * c - ry * size * math.sin(a) * d,
                     cy + rx * size * math.cos(a) * d + ry * size * math.sin(a) * c)
                    for a in (2 * math.pi * i / steps for i in range(steps + 1))])
    return out


def build():
    """Danh sách lớp (đường cong theo bp, độ đậm, bề dày)."""
    layers = []
    for edge0, edge1, count, boost, width in SHEETS:
        curves = [loft(edge0, edge1, i / (count - 1)) for i in range(count)]
        layers.append((curves, boost, width))
    layers.append((lattice(48, 0.21), 0.46, 0.24))
    layers.append((lattice(48, -0.18), 0.46, 0.24))
    layers.append(([loft(BAND, RIM, k, 140) for k in (0.56, 0.76)], 0.26, 0.22))
    layers.append(([loft(BAND, RIM, k, 140) for k in (0.94, 1.0)], 0.46, 0.27))
    layers.append(([[spline(COIL, i / 140) for i in range(141)],
                    [lerp(spline(COIL, i / 140), spline(RIM, i / 140), 0.14)
                     for i in range(141)]], 0.24, 0.22))
    # gân thưa, vòng mở: thấy được từng vòng như mẫu
    hole = lambda s: spline(HOLE, s)
    band = lambda s: spline(BAND, s)
    outer_tube = lambda s: lerp(spline(BAND, s), spline(RIM, s), 0.30)
    layers.append((ribs(74, 0.070, 0.30, hole, band), 0.42, 0.21))
    # ống ngoài: vòng dài ở nửa trên bên phải
    layers.append((ribs(34, 0.085, 0.24, band, outer_tube, 0.46, 0.94), 0.34, 0.21))
    layers.append((knot(), 0.36, 0.20))
    layers.append(([loft(HOLE, BAND, k, 140) for k in (0.0,)], 0.52, 0.28))
    layers.append(([loft(HOLE, BAND, k, 140) for k in (0.84, 1.0)], 0.62, 0.30))
    layers.append(([loft(HOLE, BAND, k, 140) for k in (0.72, 0.93, 1.12)], 0.40, 0.22))
    return [([[(x / 2 + 1.35, y / 2 + 1.1) for x, y in c] for c in curves], boost, width)
            for curves, boost, width in layers]
