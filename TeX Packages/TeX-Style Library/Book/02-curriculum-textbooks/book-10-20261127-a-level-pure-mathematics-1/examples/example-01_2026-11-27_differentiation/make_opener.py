"""Sinh ảnh mở chương (opener.jpg): một đường bậc ba và các tiếp tuyến của nó.

Chạy trong thư mục này:  python make_opener.py   (cần Pillow)
"""
from PIL import Image, ImageDraw

W, H = 2659, 3332
TOP, BOTTOM = (8, 32, 52), (20, 112, 128)

img = Image.new('RGB', (W, H))
draw = ImageDraw.Draw(img)
for row in range(H):
    t = row / (H - 1)
    draw.line([(0, row), (W, row)],
              fill=tuple(round(a + (b - a) * t) for a, b in zip(TOP, BOTTOM)))

layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
pen = ImageDraw.Draw(layer)
for x in range(0, W, 166):
    pen.line([(x, 0), (x, H)], fill=(255, 255, 255, 22), width=3)
for y in range(0, H, 166):
    pen.line([(0, y), (W, y)], fill=(255, 255, 255, 22), width=3)


def f(u):
    return u ** 3 - 3 * u


def df(u):
    return 3 * u ** 2 - 3


def to_px(u, v):
    return W / 2 + u * 560, H * 0.22 - v * 200


for k in range(25):                      # họ tiếp tuyến
    a = -2.0 + k / 6
    p, q = (to_px(a + d, f(a) + df(a) * d) for d in (-0.75, 0.75))
    pen.line([p, q], fill=(120, 214, 224, 105), width=5)

pen.line([to_px(u / 200, f(u / 200)) for u in range(-440, 441)],
         fill=(255, 255, 255, 255), width=16, joint='curve')

for a in (-1, 1):                        # hai điểm dừng
    x, y = to_px(a, f(a))
    pen.line([(x - 300, y), (x + 300, y)], fill=(244, 160, 40, 255), width=10)
    pen.ellipse([x - 28, y - 28, x + 28, y + 28], fill=(244, 160, 40, 255))

Image.alpha_composite(img.convert('RGBA'), layer).convert('RGB').save(
    'opener.jpg', quality=88)
print('opener.jpg', W, H)
