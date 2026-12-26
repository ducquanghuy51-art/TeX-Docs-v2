"""Draws the placeholder pictures of the demo (abstract art made here; no third-party images).

    python make_figures.py
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent


def gradient(w, h, top, bottom):
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return im


def waves(name, w, h, top, bottom, ink, rows):
    im = gradient(w, h, top, bottom)
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(rows):
        base = h * (0.35 + 0.65 * k / rows)
        pts = [(x, base + (h / 14) * math.sin(x / (w / (7 + k)) + k * 0.9) * (1 - x / (1.6 * w))) for x in range(w + 1)]
        d.polygon(pts + [(w, h), (0, h)], fill=ink + (38,))
        d.line(pts, fill=(255, 255, 255, 150), width=2)
    im.save(HERE / name, dpi=(300, 300))


def silhouette(name, w, h):
    """A neutral head-and-shoulders shape: deliberately not a likeness of anyone."""
    im = gradient(w, h, (236, 224, 196), (190, 168, 132))
    d = ImageDraw.Draw(im)
    d.ellipse([w * 0.30, h * 0.16, w * 0.70, h * 0.56], fill=(96, 82, 66))
    d.pieslice([w * 0.10, h * 0.58, w * 0.90, h * 1.40], 180, 360, fill=(96, 82, 66))
    im.save(HERE / name, dpi=(300, 300))


waves("chapter-limits.png", 800, 750, (16, 40, 82), (120, 178, 214), (8, 30, 66), 7)
waves("chapter-derivative.png", 800, 750, (92, 30, 40), (232, 170, 108), (66, 14, 24), 6)
waves("margin-bridge.png", 660, 549, (200, 224, 236), (52, 104, 120), (12, 52, 66), 4)
silhouette("portrait.png", 420, 520)
print("4 pictures written to", HERE)
