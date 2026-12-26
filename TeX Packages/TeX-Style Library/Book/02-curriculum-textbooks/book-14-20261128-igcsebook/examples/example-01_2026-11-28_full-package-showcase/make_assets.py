#!/usr/bin/env python3
"""Draw every picture of this example. All artwork is original: nothing is taken from a book.

Usage: python make_assets.py        (needs Pillow and PyMuPDF; writes into art/)
The "portraits" are emblems, not likenesses of the people named beside them.
"""
import math
import pathlib
import random
import subprocess

import pymupdf
from PIL import Image, ImageDraw, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
ART = HERE / 'art'
ART.mkdir(exist_ok=True)
random.seed(20261128)


def find_font(name):
    return subprocess.run(['kpsewhich', name], capture_output=True, text=True, check=True).stdout.strip()


FONT = find_font('FiraSans-Regular.otf')
BOLD = find_font('FiraSans-Bold.otf')
ITALIC = find_font('FiraSans-Italic.otf')


def gradient(size, top, bottom):
    w, h = size
    strip = Image.new('RGB', (1, h))
    for y in range(h):
        t = y / (h - 1)
        strip.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return strip.resize((w, h))


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


SPREAD = (2268, 1491)      # one picture across two pages: 1088.4 x 715.44 bp at 150 dpi


def spread_primes():
    """An Ulam spiral: the whole numbers wound in a square, the primes shown as discs."""
    image = gradient(SPREAD, (255, 214, 120), (196, 70, 40))
    draw = ImageDraw.Draw(image, 'RGBA')
    x = y = 0
    dx, dy, run, done, turns = 1, 0, 1, 0, 0
    step = 30
    for n in range(1, 5600):
        px, py = SPREAD[0] * 0.56 + x * step, SPREAD[1] * 0.48 + y * step
        if -20 < px < SPREAD[0] + 20 and -20 < py < SPREAD[1] + 20:
            if is_prime(n):
                r = 11
                draw.ellipse((px - r, py - r, px + r, py + r), fill=(80, 20, 30, 215))
            else:
                draw.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(255, 245, 225, 130))
        x, y, done = x + dx, y + dy, done + 1
        if done == run:
            dx, dy, done, turns = -dy, dx, 0, turns + 1
            if turns % 2 == 0:
                run += 1
    image.save(ART / 'sx-spread-primes.png')


def spread_peaks():
    """A mountain range built only from triangles."""
    image = gradient(SPREAD, (150, 205, 240), (245, 232, 205))
    draw = ImageDraw.Draw(image, 'RGBA')
    for layer, (base, height, shade) in enumerate([(900, 520, (110, 140, 175)), (1100, 520, (70, 105, 130)),
                                                    (1350, 470, (45, 75, 80))]):
        x = -250
        while x < SPREAD[0] + 250:
            width = random.randint(340, 620)
            top = (x + width * random.uniform(0.35, 0.65), base - random.randint(height // 2, height))
            foot = (top[0] + random.randint(-60, 60), base + 160)
            light = tuple(min(255, c + 45) for c in shade)
            draw.polygon([(x, base + 160), top, foot], fill=light)
            draw.polygon([foot, top, (x + width, base + 160)], fill=shade)
            x += width * random.uniform(0.45, 0.75)
        draw.rectangle((0, min(base + 158, SPREAD[1] - 1), SPREAD[0], SPREAD[1]), fill=shade)
    draw.ellipse((1720, 150, 1930, 360), fill=(255, 240, 190, 235))
    image.save(ART / 'sx-spread-peaks.png')


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
        6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def die(face, side, colour):
    tile = Image.new('RGBA', (side + 8, side + 8), (0, 0, 0, 0))
    draw = ImageDraw.Draw(tile)
    draw.rounded_rectangle((4, 4, side + 4, side + 4), radius=side // 6, fill=colour)
    for i, j in PIPS[face]:
        cx, cy = side / 2 + 4 + i * side * 0.27, side / 2 + 4 + j * side * 0.27
        r = side * 0.09
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 255))
    return tile


def spread_dice():
    image = gradient(SPREAD, (190, 120, 190), (60, 40, 105)).convert('RGBA')
    colours = [(150, 20, 90, 235), (225, 95, 40, 235), (30, 110, 150, 235), (245, 190, 60, 235)]
    for row in range(5):
        for col in range(8):
            tile = die(random.randint(1, 6), random.randint(110, 190), random.choice(colours))
            tile = tile.rotate(random.uniform(0, 90), expand=True, resample=Image.BICUBIC)
            at = (col * 300 + random.randint(-70, 70), row * 310 + random.randint(-70, 70))
            if row in (2, 3) and col < 3:
                tile = tile.filter(ImageFilter.GaussianBlur(4))
            image.alpha_composite(tile, (max(0, at[0]), max(0, at[1])))
    image.convert('RGB').save(ART / 'sx-spread-dice.png')


EMBLEM = (376, 566)        # 90.14 x 135.7 bp at 300 dpi


def emblem_sieve():
    image = gradient(EMBLEM, (250, 236, 205), (214, 176, 118))
    draw = ImageDraw.Draw(image)
    for n in range(1, 41):
        col, row = (n - 1) % 5, (n - 1) // 5
        x, y = 38 + col * 62, 52 + row * 62
        fill = (130, 55, 35) if is_prime(n) else (246, 230, 200)
        draw.ellipse((x, y, x + 50, y + 50), fill=fill, outline=(100, 70, 40), width=3)
    image.save(ART / 'sx-emblem-sieve.png')


def emblem_horizon():
    image = gradient(EMBLEM, (205, 228, 245), (235, 222, 190))
    draw = ImageDraw.Draw(image)
    draw.ellipse((-330, 330, 705, 1365), fill=(150, 120, 85))
    draw.polygon([(40, 450), (150, 175), (265, 450)], fill=(85, 70, 60))
    draw.line([(150, 175), (355, 262)], fill=(150, 25, 40), width=6)
    draw.line([(150, 175), (355, 175)], fill=(60, 60, 60), width=3)
    draw.arc((90, 115, 230, 235), 0, 23, fill=(150, 25, 40), width=5)
    image.save(ART / 'sx-emblem-horizon.png')


def emblem_die():
    image = gradient(EMBLEM, (225, 215, 240), (150, 130, 185))
    image = image.convert('RGBA')
    for face, at, angle in [(5, (60, 95), 14), (3, (150, 295), -19)]:
        tile = die(face, 165, (85, 30, 110, 255)).rotate(angle, expand=True, resample=Image.BICUBIC)
        image.alpha_composite(tile, at)
    image.convert('RGB').save(ART / 'sx-emblem-die.png')


# ---------------------------------------------------------------- line figures (vector)
def rgb(code):
    return tuple(int(code[i:i + 2], 16) / 255 for i in (0, 2, 4))


INK = (0, 0, 0)
PINK = (rgb('E6007C'), rgb('F8C4DB'))
SKY = (rgb('00A1E5'), rgb('B7E2F8'))
NAVY = (rgb('004E9E'), rgb('CFD3EB'))
LIME = (rgb('D7DB00'), rgb('F3F4C2'))
GOLD = (rgb('F7A200'), rgb('FEE3B8'))
GREEN = (rgb('00A231'), rgb('C9E3BF'))


class Sheet:
    def __init__(self, width, height):
        self.doc = pymupdf.open()
        self.page = self.doc.new_page(width=width, height=height)
        for name, file in (('fr', FONT), ('fb', BOLD), ('fi', ITALIC)):
            self.page.insert_font(fontname=name, fontfile=file)
        self.faces = {'fr': pymupdf.Font(fontfile=FONT), 'fb': pymupdf.Font(fontfile=BOLD),
                      'fi': pymupdf.Font(fontfile=ITALIC)}

    def text(self, x, y, words, size=8, face='fr', colour=INK):
        """centred on x, baseline y"""
        wide = self.faces[face].text_length(words, fontsize=size)
        self.page.insert_text((x - wide / 2, y), words, fontname=face, fontsize=size, color=colour)

    def poly(self, points, pair, width=0.8):
        self.page.draw_polyline(points + [points[0]], color=pair[0], fill=pair[1], width=width, closePath=True)

    def line(self, a, b, colour=INK, width=0.6, dashes=None):
        self.page.draw_line(a, b, color=colour, width=width, dashes=dashes)

    def circle(self, c, r, pair, width=0.8, opacity=1):
        self.page.draw_circle(c, r, color=pair[0], fill=pair[1], width=width, fill_opacity=opacity)

    def corner(self, at, ux, uy, size=7):
        x, y = at
        self.page.draw_polyline([(x + ux * size, y), (x + ux * size, y + uy * size), (x, y + uy * size)],
                                color=INK, width=0.5)

    def save(self, name):
        self.doc.subset_fonts()
        self.doc.save(ART / name, garbage=4, deflate=True)


def fig_sieve():
    s = Sheet(96, 82)
    for n in range(1, 31):
        col, row = (n - 1) % 6, (n - 1) // 6
        x, y = col * 16, row * 16 + 1
        pair = (SKY if is_prime(n) else (SKY[0], (1, 1, 1)))
        s.poly([(x + .5, y), (x + 15.5, y), (x + 15.5, y + 15), (x + .5, y + 15)], pair, 0.5)
        s.text(x + 8, y + 10.5, str(n), 7, 'fb' if is_prime(n) else 'fr')
    s.save('sx-sieve.pdf')


def fig_venn():
    s = Sheet(250, 130)
    s.circle((95, 72), 55, PINK, 1, 0.55)
    s.circle((155, 72), 55, SKY, 1, 0.45)
    s.text(60, 12, 'prime factors of 84', 8)
    s.text(195, 12, 'prime factors of 126', 8)
    s.text(63, 76, '2', 12, 'fb')
    s.text(187, 76, '3', 12, 'fb')
    s.text(125, 56, '2', 12, 'fb')
    s.text(125, 76, '3', 12, 'fb')
    s.text(125, 96, '7', 12, 'fb')
    s.save('sx-venn.pdf')


def fig_bars():
    s = Sheet(96, 62)
    for row, (parts, shaded, pair) in enumerate([(4, 1, GOLD), (8, 3, GREEN), (12, 5, NAVY)]):
        y = 4 + row * 20
        for k in range(parts):
            x = 2 + k * 92 / parts
            fill = pair if k < shaded else (pair[0], (1, 1, 1))
            s.poly([(x, y), (x + 92 / parts, y), (x + 92 / parts, y + 13), (x, y + 13)], fill, 0.57)
    s.save('sx-bars.pdf')


def fig_triangle_margin():
    s = Sheet(104, 88)
    a, b, c = (22, 68), (94, 68), (22, 14)
    s.poly([a, b, c], PINK, 1.0)
    s.corner(a, 1, -1)
    s.text(11, 44, '3 cm', 8)
    s.text(58, 80, '4 cm', 8)
    s.text(66, 36, 'c', 10, 'fi')
    s.save('sx-triangle.pdf')


def fig_ladder():
    s = Sheet(190, 140)
    s.poly([(38, 8), (50, 8), (50, 122), (38, 122)], (NAVY[0], NAVY[1]), 0.57)
    s.line((20, 122), (176, 122), INK, 1)
    s.line((50, 24), (120, 122), GOLD[0], 3)
    s.corner((50, 122), 1, -1)
    s.text(108, 66, '6.5 m', 9)
    s.text(85, 135, '2.5 m', 9)
    s.text(60, 80, 'h', 11, 'fi')
    s.save('sx-ladder.pdf')


def fig_right(name, base, up, slant, pair, flip=False):
    s = Sheet(100, 76)
    a, b, c = (24, 58), (88, 58), (24, 12)
    if flip:
        a, b, c = (76, 58), (14, 58), (76, 12)
    s.poly([a, b, c], pair, 0.57)
    s.corner(a, -1 if flip else 1, -1)
    s.text(89 if flip else 12, 38, up, 8, 'fi' if up == 'x' else 'fr')
    s.text(45 if flip else 56, 70, base, 8, 'fi' if base == 'x' else 'fr')
    s.text(34 if flip else 64, 30, slant, 8, 'fi' if slant == 'x' else 'fr')
    s.save(name)


def fig_box():
    s = Sheet(220, 120)
    front = [(20, 55), (150, 55), (150, 100), (20, 100)]
    dx, dy = 42, -30
    s.poly([(150, 55), (150 + dx, 55 + dy), (150 + dx, 100 + dy), (150, 100)], (NAVY[0], (0.72, 0.75, 0.88)), 0.57)
    s.poly([(20, 55), (20 + dx, 55 + dy), (150 + dx, 55 + dy), (150, 55)], (NAVY[0], (0.89, 0.9, 0.96)), 0.57)
    s.poly(front, NAVY, 0.57)
    s.line((20, 100), (150 + dx, 55 + dy), PINK[0], 1.2, '[4 2] 0')
    s.line((20, 100), (150 + dx, 100 + dy), INK, 0.6, '[2 2] 0')
    s.text(85, 113, '12 cm', 9)
    s.text(11, 80, '3 cm', 8)
    s.text(182, 92, '4 cm', 8)
    s.text(104, 52, 'd', 11, 'fi', PINK[0])
    s.save('sx-box.pdf')


def fig_grid():
    s = Sheet(96, 96)
    for i in range(4):
        for j in range(4):
            x, y = 4 + i * 22, 4 + j * 22
            s.poly([(x, y), (x + 22, y), (x + 22, y + 22), (x, y + 22)], NAVY, 0.57)
    s.poly([(26, 26), (70, 26), (70, 70), (26, 70)], (PINK[0], PINK[1]), 1.4)
    s.save('sx-grid.pdf')


def fig_tree():
    s = Sheet(300, 170)
    root, red, blue = (14, 85), (100, 45), (100, 125)
    leaves = [(205, 20), (205, 66), (205, 106), (205, 152)]
    red_out, blue_out = (113, 45), (113, 125)
    for a, b in [(root, red), (root, blue), (red_out, leaves[0]), (red_out, leaves[1]),
                 (blue_out, leaves[2]), (blue_out, leaves[3])]:
        s.line(a, (b[0] - 12, b[1]), INK, 0.7)
    for x, y, word, colour in [(100, 48, 'R', PINK[0]), (100, 128, 'B', SKY[0]), (205, 23, 'R', PINK[0]),
                               (205, 69, 'B', SKY[0]), (205, 109, 'R', PINK[0]), (205, 155, 'B', SKY[0])]:
        s.text(x, y, word, 11, 'fb', colour)
    for x, y, word in [(40, 58, '3/5'), (40, 118, '2/5'), (140, 24, '2/4'), (140, 66, '2/4'),
                       (140, 107, '3/4'), (140, 151, '1/4')]:
        s.text(x, y, word, 9)
    for (x, y), word in zip(leaves, ['RR', 'RB', 'BR', 'BB']):
        s.text(268, y + 3, 'outcome ' + word, 9)
    s.save('sx-tree.pdf')


def fig_spinner():
    s = Sheet(96, 96)
    colours = [PINK, SKY, GOLD, GREEN, LIME]
    for k in range(5):
        a0, a1 = math.radians(72 * k - 90), math.radians(72 * (k + 1) - 90)
        points = [(48, 48)] + [(48 + 42 * math.cos(a0 + (a1 - a0) * i / 12),
                                48 + 42 * math.sin(a0 + (a1 - a0) * i / 12)) for i in range(13)]
        s.poly(points, colours[k], 0.57)
        mid = (a0 + a1) / 2
        s.text(48 + 27 * math.cos(mid), 51 + 27 * math.sin(mid), str(k + 1), 10, 'fb')
    s.line((48, 48), (70, 25), INK, 2)
    s.circle((48, 48), 3.5, (INK, INK))
    s.save('sx-spinner.pdf')


if __name__ == '__main__':
    spread_primes()
    spread_peaks()
    spread_dice()
    emblem_sieve()
    emblem_horizon()
    emblem_die()
    fig_sieve()
    fig_venn()
    fig_bars()
    fig_triangle_margin()
    fig_ladder()
    fig_right('sx-right-a.pdf', '8 cm', '6 cm', 'x', SKY)
    fig_right('sx-right-b.pdf', '12 cm', 'x', '13 cm', GOLD, flip=True)
    fig_right('sx-right-c.pdf', '24 cm', '7 cm', 'x', GREEN)
    fig_right('sx-right-d.pdf', 'x', '9 cm', '15 cm', PINK, flip=True)
    fig_box()
    fig_grid()
    fig_tree()
    fig_spinner()
    print(len(list(ART.iterdir())), 'pictures written to', ART)
