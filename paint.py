#!/usr/bin/env python3
"""Paint the news26 entry2 digest: Thursday 26 November 2026, 36 stories.
Drawn entirely in code with Pillow; no external images, no network.
Run: python3 paint.py  -> writes entry.png (1024x1024) beside this file.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1024
H = 1024
INK = (20, 20, 22)
PAPER = (247, 242, 231)
NAVY = (16, 32, 64)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
TEAL = (14, 110, 110)

SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading if leading is not None else int(fnt.size * 1.18)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def sky(d, box, top, bottom):
    d.rectangle(box, fill=top)
    x0, y0, x1, y1 = box
    steps = 8
    for i in range(steps):
        t = i / steps
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        d.rectangle([x0, y0 + (y1 - y0) * i // steps, x1, y0 + (y1 - y0) * (i + 1) // steps], fill=(r, g, b))


def building(d, x, ybase, w, h, body, lit):
    d.rectangle([x, ybase - h, x + w, ybase], fill=body)
    d.rectangle([x, ybase - h, x + w, ybase - h + 3], fill=(40, 40, 44))
    cols = max(1, w // 11)
    rows = max(1, h // 14)
    for c in range(cols):
        for r in range(rows):
            wx = x + 3 + c * 11
            wy = ybase - h + 6 + r * 14
            if wx + 5 > x + w - 2 or wy + 7 > ybase - 3:
                continue
            on = ((c * 7 + r * 3 + w) % 5) < 3
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=lit if on else (52, 58, 66))


def flame(d, cx, cy, s, palette):
    for i, col in enumerate(palette):
        k = s * (1 - i * 0.28)
        d.polygon([(cx - k, cy), (cx - k * 0.45, cy - k * 1.5), (cx, cy - k * 2.0),
                   (cx + k * 0.45, cy - k * 1.5), (cx + k, cy)], fill=col)


def burst(d, cx, cy, r, cols):
    for i in range(12):
        ang = i * math.pi / 6
        x2 = cx + math.cos(ang) * r
        y2 = cy + math.sin(ang) * r
        d.line([cx, cy, x2, y2], fill=cols[i % len(cols)], width=3)
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=cols[0])


def smoke(d, cx, cy, r, col):
    for dx, dy, rr in [(-r, -r * 0.4, r * 0.7), (0, -r, r * 0.9), (r * 0.9, -r * 0.5, r * 0.65),
                       (-r * 0.4, -r * 1.6, r * 0.8), (r * 0.5, -r * 1.7, r * 0.7)]:
        d.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr], fill=col)


def stars(d, box, n, seed):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x = rnd.randint(x0 + 2, x1 - 2)
        y = rnd.randint(y0 + 2, y1 - 2)
        r = rnd.choice([1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 220))


def scene_draw(d, kind, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    base = y1 - 6
    if kind == "tariffs":
        sky(d, box, (24, 48, 96), (70, 110, 170))
        building(d, x0 + 8, base, 34, 52, (30, 38, 60), (255, 214, 90))
        building(d, x0 + 48, base, 26, 78, (38, 46, 72), (255, 214, 90))
        building(d, x0 + 80, base, 30, 64, (30, 38, 60), (255, 214, 90))
        d.rectangle([x0 + 118, base - 34, x0 + 150, base], fill=(178, 34, 34))
        d.rectangle([x0 + 154, base - 52, x0 + 186, base], fill=(201, 162, 39))
        d.rectangle([x0 + 190, base - 70, x0 + 222, base], fill=(178, 34, 34))
        d.rectangle([x0 + 226, base - 88, x0 + 258, base], fill=(24, 48, 96))
        d.rectangle([x0 + 262, base - 104, x0 + 294, base], fill=(201, 162, 39))
        d.text((x0 + 196, y0 + 8), "40%", font=font(SANSB, 26), fill=(255, 255, 255))
        d.rectangle([x0, base, x1, y1], fill=(20, 26, 40))
    elif kind == "kuwait":
        sky(d, box, (12, 14, 34), (58, 44, 66))
        stars(d, box, 26, 7)
        d.ellipse([x0 + w - 52, y0 + 10, x0 + w - 18, y0 + 44], fill=(240, 230, 190))
        d.rectangle([x0, base - 26, x1, base], fill=(52, 40, 30))
        d.rectangle([x0 + 30, base - 58, x0 + 90, base - 26], fill=(90, 82, 70))
        d.rectangle([x0 + 44, base - 72, x0 + 76, base - 58], fill=(70, 64, 54))
        d.line([x0 + 60, base - 72, x0 + 60, base - 92], fill=(200, 200, 200), width=3)
        d.ellipse([x0 + 52, base - 98, x0 + 68, base - 88], fill=(200, 200, 200))
        d.polygon([(x0 + 150, y0 + 30), (x0 + 170, y0 + 26), (x0 + 186, y0 + 30),
                   (x0 + 170, y0 + 36)], fill=(30, 30, 34))
        d.line([x0 + 150, y0 + 33, x0 + 120, y0 + 44], fill=(180, 180, 180), width=2)
        burst(d, x0 + 210, base - 40, 26, [(255, 120, 40), (255, 200, 80), (255, 80, 30)])
        smoke(d, x0 + 230, base - 60, 14, (120, 110, 105))
        d.rectangle([x0, base, x1, y1], fill=(34, 26, 22))
    elif kind == "storm":
        sky(d, box, (18, 30, 58), (58, 84, 120))
        building(d, x0 + 10, base, 40, 66, (26, 32, 52), (255, 220, 120))
        building(d, x0 + 56, base, 30, 92, (32, 40, 62), (255, 220, 120))
        building(d, x0 + 92, base, 36, 58, (26, 32, 52), (255, 220, 120))
        for i in range(9):
            x = x0 + 140 + i * 18
            d.line([x, y0 + 6, x - 12, y0 + 46], fill=(170, 200, 235), width=2)
        d.ellipse([x0 + 190, y0 + 14, x0 + 268, y0 + 62], fill=(255, 176, 66))
        d.ellipse([x0 + 214, y0 + 30, x0 + 244, y0 + 50], fill=(255, 120, 90))
        d.polygon([(x0 + 150, base - 10), (x0 + 300, base - 10), (x0 + 290, base), (x0 + 160, base)],
                  fill=(120, 120, 128))
        d.line([x0 + 250, base - 10, x0 + 238, base - 44], fill=(60, 60, 66), width=4)
        d.line([x0 + 238, base - 44, x0 + 214, base - 40], fill=(60, 60, 66), width=3)
        d.rectangle([x0, base, x1, y1], fill=(16, 22, 38))
    elif kind == "jazan":
        sky(d, box, (214, 164, 96), (240, 205, 140))
        d.rectangle([x0, base - 14, x1, base], fill=(150, 110, 60))
        for tx in (x0 + 14, x0 + 52, x0 + 92):
            d.rectangle([tx, base - 62, tx + 22, base - 14], fill=(90, 88, 92))
            d.rectangle([tx + 4, base - 78, tx + 18, base - 62], fill=(70, 68, 72))
        d.rectangle([x0 + 130, base - 40, x0 + 210, base - 14], fill=(110, 106, 100))
        d.ellipse([x0 + 140, base - 56, x0 + 172, base - 24], fill=(200, 198, 190))
        flame(d, x0 + 236, base - 14, 16, [(255, 200, 60), (255, 120, 30), (220, 60, 20)])
        flame(d, x0 + 262, base - 14, 11, [(255, 200, 60), (255, 120, 30)])
        smoke(d, x0 + 240, base - 70, 12, (90, 86, 84))
        d.rectangle([x0, base, x1, y1], fill=(120, 88, 48))
    elif kind == "war":
        sky(d, box, (10, 12, 30), (44, 30, 52))
        stars(d, box, 18, 11)
        building(d, x0 + 8, base, 34, 44, (28, 30, 48), (255, 210, 110))
        building(d, x0 + 46, base, 26, 60, (34, 36, 56), (255, 210, 110))
        d.line([x0 + 120, y0 + 12, x0 + 180, y0 + 44], fill=(255, 170, 60), width=3)
        d.line([x0 + 150, y0 + 8, x0 + 210, y0 + 38], fill=(255, 120, 50), width=3)
        burst(d, x0 + 216, y0 + 44, 18, [(255, 140, 40), (255, 210, 90)])
        burst(d, x0 + 120, base - 12, 14, [(255, 120, 40), (255, 200, 80)])
        smoke(d, x0 + 150, base - 34, 11, (110, 100, 100))
        d.rectangle([x0, base, x1, y1], fill=(20, 18, 30))
    elif kind == "tanker":
        sky(d, box, (232, 190, 120), (244, 220, 170))
        d.rectangle([x0, base - 8, x1, base], fill=(90, 86, 82))
        d.rectangle([x0 + 20, base - 30, x0 + 120, base - 8], fill=(180, 60, 40))
        d.ellipse([x0 + 40, base - 34, x0 + 56, base - 18], fill=(40, 40, 44))
        d.ellipse([x0 + 88, base - 34, x0 + 104, base - 18], fill=(40, 40, 44))
        d.rectangle([x0 + 122, base - 26, x0 + 150, base - 8], fill=(200, 90, 50))
        flame(d, x0 + 190, base - 8, 18, [(255, 200, 60), (255, 120, 30), (220, 60, 20)])
        flame(d, x0 + 224, base - 8, 13, [(255, 200, 60), (255, 120, 30)])
        smoke(d, x0 + 200, base - 66, 13, (80, 76, 74))
        d.rectangle([x0, base, x1, y1], fill=(140, 110, 70))
    elif kind == "gaza":
        sky(d, box, (238, 214, 180), (250, 236, 210))
        building(d, x0 + 10, base, 36, 50, (150, 138, 120), (90, 84, 76))
        building(d, x0 + 50, base, 28, 66, (140, 128, 112), (90, 84, 76))
        building(d, x0 + 82, base, 30, 40, (150, 138, 120), (90, 84, 76))
        d.polygon([(x0 + 130, base), (x0 + 150, base - 34), (x0 + 176, base - 34),
                   (x0 + 196, base), (x0 + 176, base - 12), (x0 + 150, base - 12)], fill=(120, 110, 100))
        smoke(d, x0 + 200, base - 40, 15, (150, 140, 130))
        d.ellipse([x0 + 220, y0 + 8, x0 + 238, y0 + 26], fill=(178, 34, 34))
        d.rectangle([x0, base, x1, y1], fill=(120, 104, 84))
    elif kind == "ecb":
        sky(d, box, (16, 32, 64), (40, 70, 130))
        for i in range(12):
            ang = i * math.pi / 6
            sx = x0 + 52 + math.cos(ang) * 34
            sy = y0 + 30 + math.sin(ang) * 22
            d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 220, 90))
        d.ellipse([x0 + 118, y0 + 6, x0 + 182, y0 + 70], fill=(201, 162, 39))
        d.ellipse([x0 + 126, y0 + 14, x0 + 174, y0 + 62], fill=(232, 196, 80))
        d.text((x0 + 140, y0 + 16), "€", font=font(SANSB, 30), fill=(120, 84, 10))
        d.rectangle([x0 + 196, base - 34, x0 + 236, base], fill=(220, 220, 214))
        d.rectangle([x0 + 192, base - 40, x0 + 240, base - 34], fill=(200, 200, 192))
        d.rectangle([x0, base, x1, y1], fill=(24, 40, 72))
    elif kind == "hiv":
        sky(d, box, (210, 235, 220), (240, 248, 240))
        d.ellipse([x0 + 14, y0 + 10, x0 + 70, y0 + 66], fill=(20, 140, 110))
        d.text((x0 + 32, y0 + 20), "+", font=font(SANSB, 30), fill=(255, 255, 255))
        d.polygon([(x0 + 110, y0 + 44), (x0 + 200, y0 + 18), (x0 + 210, y0 + 28),
                   (x0 + 120, y0 + 54)], fill=(200, 210, 220))
        d.polygon([(x0 + 200, y0 + 18), (x0 + 228, y0 + 10), (x0 + 236, y0 + 18),
                   (x0 + 210, y0 + 28)], fill=(120, 130, 140))
        d.line([x0 + 228, y0 + 14, x0 + 248, y0 + 8], fill=(90, 90, 96), width=3)
        for px in (x0 + 96, x0 + 122, x0 + 148):
            d.ellipse([px, base - 22, px + 14, base - 8], fill=(255, 255, 255))
            d.ellipse([px + 2, base - 20, px + 12, base - 10], fill=(178, 34, 34))
        d.rectangle([x0, base, x1, y1], fill=(180, 210, 195))
    elif kind == "ebola":
        sky(d, box, (240, 220, 210), (250, 238, 228))
        for cx, cy, r in [(x0 + 40, y0 + 26, 16), (x0 + 110, y0 + 18, 12), (x0 + 180, y0 + 30, 18),
                          (x0 + 230, y0 + 16, 10), (x0 + 76, y0 + 52, 10)]:
            for i in range(8):
                ang = i * math.pi / 4
                d.line([cx, cy, cx + math.cos(ang) * (r + 7), cy + math.sin(ang) * (r + 7)],
                       fill=(178, 34, 34), width=2)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 60, 60))
            d.ellipse([cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4], fill=(140, 20, 20))
        d.polygon([(x0 + 120, base), (x0 + 140, base - 26), (x0 + 220, base - 26), (x0 + 240, base)],
                  fill=(240, 235, 220))
        d.rectangle([x0, base, x1, y1], fill=(200, 170, 150))
    elif kind == "huawei":
        sky(d, box, (220, 214, 200), (240, 236, 226))
        d.rectangle([x0 + 16, base - 44, x0 + 120, base - 38], fill=(120, 110, 96))
        for cx in (x0 + 28, x0 + 52, x0 + 76, x0 + 100):
            d.rectangle([cx, base - 38, cx + 8, base - 6], fill=(140, 130, 114))
        d.rectangle([x0 + 16, base - 6, x0 + 120, base], fill=(120, 110, 96))
        d.rectangle([x0 + 150, y0 + 16, x0 + 210, y0 + 56], fill=(30, 34, 44))
        d.rectangle([x0 + 158, y0 + 24, x0 + 202, y0 + 48], fill=(70, 180, 220))
        d.rectangle([x0 + 216, base - 26, x0 + 246, base - 6], fill=(150, 110, 60))
        d.rectangle([x0 + 210, base - 12, x0 + 252, base - 6], fill=(120, 88, 48))
        d.rectangle([x0, base, x1, y1], fill=(170, 158, 140))
    elif kind == "orbit":
        sky(d, box, (8, 10, 28), (24, 30, 64))
        stars(d, box, 30, 23)
        d.ellipse([x0 - 60, base + 30, x0 + 120, base + 110], fill=(52, 120, 180))
        d.ellipse([x0 - 30, base + 44, x0 + 60, base + 80], fill=(90, 160, 210))
        d.polygon([(x0 + 150, y0 + 14), (x0 + 162, y0 + 14), (x0 + 166, y0 + 44),
                   (x0 + 146, y0 + 44)], fill=(230, 230, 235))
        d.polygon([(x0 + 150, y0 + 14), (x0 + 156, y0 + 2), (x0 + 162, y0 + 14)], fill=(178, 34, 34))
        d.polygon([(x0 + 146, y0 + 44), (x0 + 138, y0 + 56), (x0 + 148, y0 + 46)], fill=(200, 60, 40))
        d.polygon([(x0 + 166, y0 + 44), (x0 + 174, y0 + 56), (x0 + 164, y0 + 46)], fill=(200, 60, 40))
        flame(d, x0 + 156, y0 + 58, 9, [(255, 200, 60), (255, 120, 30)])
        d.rectangle([x0 + 200, y0 + 22, x0 + 246, y0 + 34], fill=(180, 190, 200))
        d.rectangle([x0 + 214, y0 + 12, x0 + 232, y0 + 44], fill=(150, 160, 175))
        d.rectangle([x0, base, x1, y1], fill=(16, 20, 44))
    elif kind == "sats":
        sky(d, box, (8, 12, 32), (30, 44, 84))
        stars(d, box, 26, 31)
        d.ellipse([x0 - 40, base + 20, x0 + 90, base + 90], fill=(60, 110, 170))
        for sx, sy in [(x0 + 60, y0 + 18), (x0 + 120, y0 + 34), (x0 + 180, y0 + 16), (x0 + 220, y0 + 40),
                       (x0 + 90, y0 + 52), (x0 + 160, y0 + 56)]:
            d.rectangle([sx - 12, sy - 3, sx - 3, sy + 3], fill=(90, 130, 190))
            d.rectangle([sx - 3, sy - 5, sx + 3, sy + 5], fill=(200, 205, 215))
            d.rectangle([sx + 3, sy - 3, sx + 12, sy + 3], fill=(90, 130, 190))
        d.line([x0 + 30, y0 + 60, x0 + 230, y0 + 20], fill=(140, 170, 220), width=1)
        d.rectangle([x0, base, x1, y1], fill=(18, 26, 52))
    elif kind == "chess":
        sky(d, box, (250, 244, 228), (240, 230, 210))
        bx, by = x0 + 10, y0 + 8
        cell = 12
        for r in range(4):
            for c in range(6):
                col = (30, 30, 34) if (r + c) % 2 == 0 else (240, 232, 214)
                d.rectangle([bx + c * cell, by + r * cell, bx + (c + 1) * cell, by + (r + 1) * cell], fill=col)
        d.rectangle([bx, by, bx + 6 * cell, by + 4 * cell], outline=(120, 100, 70), width=2)
        d.ellipse([bx + 84, by + 4, bx + 106, by + 26], fill=(255, 255, 255))
        d.text((bx + 91, by + 6), "K", font=font(SANSB, 14), fill=(20, 20, 20))
        d.ellipse([bx + 112, by + 20, bx + 134, by + 42], fill=(30, 30, 34))
        d.text((bx + 119, by + 22), "Q", font=font(SANSB, 14), fill=(255, 255, 255))
        d.rectangle([x0 + 196, y0 + 6, x0 + 236, y0 + 34], fill=(178, 34, 34))
        d.text((x0 + 204, y0 + 12), "1:32", font=font(SANSB, 13), fill=(255, 255, 255))
        d.text((x0 + 196, y0 + 36), "GAME 3", font=font(SANSB, 9), fill=(178, 34, 34))
        d.rectangle([x0, base, x1, y1], fill=(200, 185, 160))
    elif kind == "mumbai":
        sky(d, box, (250, 200, 120), (250, 170, 90))
        building(d, x0 + 10, base, 30, 48, (120, 80, 50), (255, 220, 140))
        building(d, x0 + 46, base, 24, 64, (110, 72, 46), (255, 220, 140))
        building(d, x0 + 76, base, 34, 40, (120, 80, 50), (255, 220, 140))
        d.ellipse([x0 + 200, y0 + 12, x0 + 244, y0 + 56], fill=(255, 240, 200))
        for cx in (x0 + 150, x0 + 180, x0 + 210, x0 + 236):
            d.rectangle([cx - 3, base - 26, cx + 3, base - 6], fill=(240, 235, 220))
            flame(d, cx, base - 26, 6, [(255, 200, 60), (255, 140, 40)])
        d.text((x0 + 118, y0 + 4), "18", font=font(SANSB, 18), fill=(120, 30, 20))
        d.rectangle([x0, base, x1, y1], fill=(150, 100, 55))
    d.rectangle(box, outline=(120, 110, 95), width=1)


IMG = None


def scene(d, kind, box):
    x0, y0, x1, y1 = box
    layer = Image.new("RGB", (x1 - x0, y1 - y0), (0, 0, 0))
    dl = ImageDraw.Draw(layer)
    scene_draw(dl, kind, (0, 0, x1 - x0, y1 - y0))
    IMG.paste(layer, (x0, y0))


HEROES = [
    ("tariffs", "TARIFFS · USA", "US hits 14 economies with new tariffs",
     "Duties up to 40% on China, 15% on Japan. EU and Japan reject the case."),
    ("kuwait", "DRONE WAR · KUWAIT", "Drone strike kills 2 Italians in Kuwait",
     "Technicians for Rheinmetall die at a military site. Kuwait blames Iran."),
    ("storm", "THANKSGIVING · USA", "Storms ground a holiday; Macy's parade put off",
     "800,000+ lose power, 1,000+ flights axed. The 100th parade is put off."),
]

CARDS = [
    ("jazan", "SAUDI ARABIA", "Houthis hit Jazan refinery", "Nepali worker killed in fire; Riyadh intercepts missiles."),
    ("war", "UKRAINE", "Russia, Ukraine trade strikes", "Trump tells Putin to pull back; 87 drones downed."),
    ("tanker", "EGYPT", "Cairo tanker fire kills 31", "Fuel truck overturns on Ring Road; driver held."),
    ("gaza", "GAZA", "Israeli strikes kill Hamas officials", "Nine dead as ceasefire strains; families hit."),
    ("ecb", "EUROPE", "ECB picks Hernandez de Cos", "Spaniard to lead euro bank from February 2027."),
    ("hiv", "HEALTH", "HIV jab reaches Africa", "Twice-yearly lenacapavir, near 100% effective."),
    ("ebola", "AFRICA", "Ebola cases pass 12,000", "DR Congo toll nears 5,900 in 2nd-biggest outbreak."),
    ("huawei", "TECH", "Huawei guilty of trade-secret theft", "Brooklyn jury convicts on 10 of 12 counts."),
    ("orbit", "SPACE", "First Pakistani in orbit", "Zeeshan Ali reaches China's Tiangong station."),
    ("sats", "SPACE", "FCC clears 1m SpaceX satellites", "Data-centre constellation approved; astronomers wary."),
    ("chess", "CHESS", "Gukesh, Sindarov draw Game 3", "World title duel in Geneva: 60 moves, honours even."),
    ("mumbai", "INDIA", "18 years since 26/11", "Mumbai honours the 2008 attack victims."),
]

BRIEFS = [
    (16, "Brussels", "EU budget summit stalls over €1.76tn plan, €45bn loan"),
    (17, "Jerusalem", "Judges urge dropping Netanyahu bribery charge"),
    (18, "Pyongyang", "Kim vows more nuclear weapons"),
    (19, "New York", "Nasdaq nears bear market as AI shares sell off"),
    (20, "Santa Clara", "Jensen Huang returns to Nvidia chief amid scrutiny"),
    (21, "London", "Poundland collapses; 11,000 jobs at risk"),
    (22, "London", "UK net migration falls to 77,000, lowest since 1997"),
    (23, "London", "UK–EU treaties published with 10-year exit clause"),
    (24, "Madrid", "Spain votes Sunday, right favoured"),
    (25, "Brasília", "Brazil pulls ambassador from Argentina for good"),
    (26, "Caracas", "Venezuela lifts ban on opposition politicians"),
    (27, "Washington", "Judge blocks Trump's birthright citizenship limits"),
    (28, "Naypyidaw", "Myanmar rejects parts of ICJ genocide ruling"),
    (29, "Moscow", "Lukoil asset deal: Eldridge group to buy foreign assets"),
    (30, "Tehran", "Iran oil income seen at zero under US blockade"),
    (31, "Hong Kong", "Hong Kong marks a year since fire killed 168"),
    (32, "Canberra", "Australia signs security pact with Solomons"),
    (33, "Dhaka", "Bangladesh garment workers strike over pay"),
    (34, "Kathmandu", "Nepal starts declaring flood missing dead"),
    (35, "Detroit", "Bears stun Lions 39–35 on last-gasp TD"),
    (36, "Bangkok", "Miss Universe: Puerto Rico's Barreto wins"),
]

NUMBERS = [
    ("800,000+", "US homes dark"),
    ("14", "economies hit by tariffs"),
    ("40%", "top tariff on China"),
    ("12,000+", "Ebola cases in Congo"),
    ("31", "killed in Cairo fire"),
    ("77,000", "UK net migration"),
]


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 232, 238))
    d.rectangle(box, outline=(120, 110, 95), width=1)
    land = (196, 178, 138)
    edge = (150, 132, 96)
    conts = [
        [(28, 18), (120, 8), (150, 26), (132, 52), (96, 62), (60, 58), (30, 40)],
        [(96, 68), (140, 66), (150, 96), (128, 118), (104, 100)],
        [(232, 22), (268, 14), (292, 26), (282, 44), (250, 44), (232, 36)],
        [(236, 52), (272, 48), (296, 62), (290, 92), (268, 108), (246, 90), (232, 70)],
        [(296, 16), (380, 8), (430, 22), (440, 46), (410, 58), (360, 52), (320, 40), (300, 28)],
        [(392, 88), (428, 84), (440, 100), (418, 112), (396, 104)],
    ]
    for poly in conts:
        pts = [(x0 + px, y0 + py) for px, py in poly]
        d.polygon(pts, fill=land, outline=edge)
    pins = [(66, 30, "1"), (120, 30, "2"), (246, 30, "3"), (262, 58, "4"), (252, 74, "5"),
            (282, 60, "6"), (330, 30, "7"), (356, 34, "8"), (392, 30, "9"), (408, 44, "10"),
            (118, 92, "11"), (300, 78, "12"), (410, 96, "13")]
    for px, py, label in pins:
        cx, cy = x0 + px, y0 + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(178, 34, 34), outline=(255, 255, 255), width=1)
        d.text((cx - 3, cy - 6), label, font=font(SANSB, 9), fill=(255, 255, 255))
    d.text((x0 + 8, y1 - 16), "WHERE IT HAPPENED — pins 1–13 are the pictured stories",
           font=font(SANSB, 9), fill=(16, 32, 64))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    global IMG
    IMG = img
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((14, 4), "THE WORLD IN ONE DAY", font=font(SANSB, 11), fill=(255, 255, 255))
    right = "36 STORIES · 7 REGIONS · ALL FROM THURSDAY 26 NOVEMBER 2026"
    d.text((W - 14 - d.textlength(right, font=font(SANSB, 10)), 5), right,
           font=font(SANSB, 10), fill=(255, 220, 120))
    title = "Thursday 26 November 2026"
    tf = font(SERIFB, 54)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 24), title, font=tf, fill=INK)
    d.line([14, 84, W - 14, 84], fill=RED, width=2)
    sub = "US tariffs hit 14 economies  ·  Drone attack kills two Italians in Kuwait  ·  Thanksgiving storm blacks out 800,000+"
    sf = font(SERIF, 14)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 90), sub, font=sf, fill=(90, 30, 30))
    y = 112
    cw = (W - 28) // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = 14 + i * cw
        d.rectangle([x + 2, y, x + cw - 2, y + 42], fill=(255, 255, 255), outline=(150, 140, 120))
        nf = font(SANSB, 20)
        d.text((x + 8, y + 3), num, font=nf, fill=RED)
        d.text((x + 8, y + 27), label, font=font(SANS, 9), fill=(60, 60, 60))
    y = 160
    hw = (W - 28 - 12) // 3
    hh = 196
    for i, (kind, tag, head, body) in enumerate(HEROES):
        x = 14 + i * (hw + 6)
        d.rectangle([x, y, x + hw, y + hh], fill=(255, 255, 255), outline=(150, 140, 120))
        scene(d, kind, (x + 4, y + 4, x + hw - 4, y + 112))
        d.text((x + 8, y + 116), str(i + 1), font=font(SANSB, 13), fill=RED)
        d.text((x + 24, y + 117), tag, font=font(SANSB, 10), fill=RED)
        text_block(d, x + 8, y + 134, head, font(SANSB, 14), hw - 16, INK, leading=16)
        text_block(d, x + 8, y + 168, body, font(SANS, 10), hw - 16, (70, 70, 70), leading=12)
    y = 362
    gw = (W - 28 - 18) // 4
    gh = 120
    for idx, (kind, tag, head, body) in enumerate(CARDS):
        row, col = divmod(idx, 4)
        x = 14 + col * (gw + 6)
        yy = y + row * (gh + 5)
        d.rectangle([x, yy, x + gw, yy + gh], fill=(255, 255, 255), outline=(150, 140, 120))
        scene(d, kind, (x + 4, yy + 4, x + gw - 4, yy + 56))
        d.text((x + 6, yy + 60), tag, font=font(SANSB, 8), fill=RED)
        text_block(d, x + 6, yy + 72, head, font(SANSB, 11), gw - 12, INK, leading=13)
        text_block(d, x + 6, yy + 98, body, font(SANS, 9), gw - 12, (70, 70, 70), leading=10)
    y = 738
    draw_map(d, (14, y, 574, y + 130))
    tx = 590
    d.text((tx, y + 2), "BY REGION", font=font(SANSB, 11), fill=RED)
    regions = [("N. America", 8), ("Europe", 9), ("Middle East", 5), ("Asia", 7),
               ("Africa", 3), ("S. America", 3), ("Oceania", 1)]
    ry = y + 20
    for name, n in regions:
        d.text((tx, ry), name, font=font(SANS, 10), fill=INK)
        d.text((tx + 110, ry), str(n), font=font(SANSB, 10), fill=INK)
        ry += 15
    fx = 730
    d.text((fx, y + 2), "BY FIELD", font=font(SANSB, 11), fill=RED)
    fields = [("Politics", 8), ("Economy", 7), ("Conflict", 6), ("Disaster", 4),
              ("Health", 3), ("Tech", 4), ("Sport", 2), ("Society", 2)]
    fy = y + 20
    for name, n in fields:
        d.text((fx, ry if False else fy), name, font=font(SANS, 10), fill=INK)
        d.text((fx + 100, fy), str(n), font=font(SANSB, 10), fill=INK)
        fy += 15
    d.text((920, y + 2), "TOTAL", font=font(SANSB, 11), fill=RED)
    d.text((920, y + 22), "36", font=font(SERIFB, 34), fill=INK)
    d.text((920, y + 62), "stories", font=font(SANS, 10), fill=(70, 70, 70))
    d.text((920, y + 78), "7 regions", font=font(SANS, 10), fill=(70, 70, 70))
    d.text((920, y + 94), "8 fields", font=font(SANS, 10), fill=(70, 70, 70))
    y = 874
    d.text((14, y), "MORE FROM THE DAY — 21 BRIEFS", font=font(SANSB, 11), fill=RED)
    d.line([14, y + 16, W - 14, y + 16], fill=INK, width=1)
    bw = (W - 28 - 20) // 3
    for idx, (num, place, text) in enumerate(BRIEFS):
        col, row = divmod(idx, 7)
        x = 14 + col * (bw + 10)
        yy = y + 22 + row * 16
        d.text((x, yy), str(num), font=font(SANSB, 10), fill=RED)
        line = place + ": " + text
        d.text((x + 22, yy), line, font=font(SANS, 9), fill=INK)
    d.line([14, 1008, W - 14, 1008], fill=(150, 140, 120), width=1)
    d.text((14, 1012), "Every story happened or was first reported on Thursday 26 November 2026. Sources: BBC, Reuters, AP, Guardian, DW, AFP.",
           font=font(SANS, 9), fill=(90, 85, 75))
    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
