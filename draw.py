#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Newspaper front page: masthead, lead story with a drawn Kyiv skyline,
six supporting stories with small drawn icons, and a footer ticker.
Run: python3 draw.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (248, 243, 230)
INK = (22, 22, 22)
NAVY = (22, 35, 63)
GOLD = (217, 164, 65)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (180, 172, 150)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_skyline(d, x0, y0, x1, y1):
    """Drawn Kyiv skyline: dusk sky, tower blocks, smoke and flames."""
    # sky gradient bands
    top = (214, 196, 168)
    bot = (238, 222, 196)
    steps = 24
    for i in range(steps):
        t = i / (steps - 1)
        col = tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3))
        yy0 = y0 + (y1 - y0) * i // steps
        yy1 = y0 + (y1 - y0) * (i + 1) // steps
        d.rectangle([x0, yy0, x1, yy1], fill=col)
    # sun disc, low
    d.ellipse([x1 - 90, y0 + 14, x1 - 46, y0 + 58], fill=(226, 150, 60))
    # buildings
    base = y1
    blocks = [
        (0.00, 0.62, 0.13), (0.14, 0.45, 0.11), (0.26, 0.70, 0.10),
        (0.37, 0.52, 0.12), (0.50, 0.38, 0.11), (0.62, 0.66, 0.12),
        (0.75, 0.48, 0.11), (0.87, 0.58, 0.13),
    ]
    width = x1 - x0
    for fx, fh, fw in blocks:
        bx0 = x0 + int(width * fx)
        bx1 = x0 + int(width * (fx + fw))
        by0 = base - int((y1 - y0) * fh)
        d.rectangle([bx0, by0, bx1, base], fill=(52, 58, 72))
        # lit windows
        for wy in range(by0 + 8, base - 6, 16):
            for wx in range(bx0 + 6, bx1 - 6, 16):
                if (wx * 7 + wy * 13) % 5 == 0:
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 200, 90))
    # struck mall block, centre-left, with flames and a broken roof
    mx0 = x0 + int(width * 0.30)
    mx1 = x0 + int(width * 0.52)
    my0 = base - int((y1 - y0) * 0.34)
    d.rectangle([mx0, my0, mx1, base], fill=(96, 84, 70))
    d.polygon([(mx0, my0), (mx0 + 26, my0 - 16), (mx0 + 58, my0),
               (mx0 + 96, my0 - 12), (mx1, my0)], fill=(70, 60, 48))
    # flames
    for fx, fh, col in [(0.34, 46, (232, 90, 30)), (0.40, 62, (240, 140, 40)),
                        (0.46, 42, (232, 90, 30))]:
        px = x0 + int(width * fx)
        py = my0 - 4
        d.polygon([(px - 16, py), (px, py - fh), (px + 16, py)],
                  fill=col)
        d.polygon([(px - 8, py), (px, py - fh * 2 // 3), (px + 8, py)],
                  fill=(250, 210, 80))
    # smoke plumes
    for sx, sy, r in [(0.38, 0.30, 26), (0.42, 0.18, 32), (0.47, 0.08, 24),
                      (0.55, 0.22, 20)]:
        cx = x0 + int(width * sx)
        cy = y0 + int((y1 - y0) * sy)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 108))
        d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
                  fill=(140, 136, 128))
    # ground line
    d.rectangle([x0, base - 2, x1, base], fill=(40, 40, 40))


def icon_flag(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], outline=INK, width=2)
    d.rectangle([x + 3, y + 3, x + s - 3, y + s // 3], fill=(252, 209, 22))
    d.rectangle([x + 3, y + s // 3, x + s - 3, y + 2 * s // 3], fill=(0, 56, 147))
    d.rectangle([x + 3, y + 2 * s // 3, x + s - 3, y + s - 3], fill=(206, 17, 38))


def icon_ship(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], outline=INK, width=2)
    d.polygon([(x + 8, y + s - 18), (x + s - 8, y + s - 18),
               (x + s - 16, y + s - 6), (x + 16, y + s - 6)], fill=(40, 70, 110))
    d.rectangle([x + s // 2 - 3, y + 12, x + s // 2 + 3, y + s - 20],
                fill=(60, 60, 60))
    d.line([x + 10, y + s - 22, x + s - 10, y + s - 22], fill=(90, 140, 180),
           width=3)


def icon_dome(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], outline=INK, width=2)
    cx = x + s // 2
    d.pieslice([cx - 18, y + 12, cx + 18, y + 48], 180, 360, fill=(70, 90, 120))
    d.rectangle([cx - 20, y + 44, cx + 20, y + s - 8], fill=(120, 130, 145))
    for i in range(3):
        bx = cx - 14 + i * 11
        d.rectangle([bx, y + 46, bx + 5, y + s - 6], fill=(248, 243, 230))


def icon_ballot(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], outline=INK, width=2)
    d.rectangle([x + 10, y + s - 22, x + s - 10, y + s - 10], fill=(70, 90, 120))
    d.rectangle([x + 8, y + s - 30, x + s - 8, y + s - 22], fill=(40, 60, 90))
    d.line([x + 18, y + 16, x + 26, y + 26], fill=RED, width=4)
    d.line([x + 26, y + 26, x + 44, y + 8], fill=RED, width=4)


def icon_scales(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], outline=INK, width=2)
    cx = x + s // 2
    d.line([cx, y + 10, cx, y + s - 12], fill=INK, width=3)
    d.line([cx - 18, y + 16, cx + 18, y + 16], fill=INK, width=3)
    for dx in (-18, 18):
        d.line([cx + dx, y + 16, cx + dx, y + 30], fill=INK, width=2)
        d.polygon([(cx + dx - 9, y + 30), (cx + dx + 9, y + 30),
                   (cx + dx, y + 42)], fill=(150, 130, 60))
    d.rectangle([cx - 12, y + s - 12, cx + 12, y + s - 8], fill=INK)


def icon_drone(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], outline=INK, width=2)
    cx, cy = x + s // 2, y + s // 2
    for dx, dy in [(-16, -14), (16, -14), (-16, 14), (16, 14)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=INK, width=2)
        d.ellipse([cx + dx - 9, cy + dy - 4, cx + dx + 9, cy + dy + 4],
                  outline=INK, width=2)
    d.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], fill=(70, 90, 120))


STORIES = [
    ("VENEZUELA", "González comes home after two years in exile",
     "Lands in Caracas to crowds chanting 'elections now'; Machado "
     "greets him.", icon_flag),
    ("THE GULF", "Iran takes the US blockade to the UN",
     "Tehran asks the Security Council to press Washington to lift "
     "its naval blockade.", icon_ship),
    ("WASHINGTON", "Senate GOP open to limiting the Iran war",
     "Republicans signal they will accept curbs on the war to avert "
     "a shutdown.", icon_dome),
    ("MINNESOTA", "Democrats flip House seat by 317 votes",
     "Recount hands Jake Johnson Minnesota's 1st District; Democrats "
     "reach 260 seats.", icon_ballot),
    ("THE HAGUE", "Duterte trial reaches its fourth day",
     "Nobel laureate Ressa has testified in the crimes-against-"
     "humanity case.", icon_scales),
    ("DRONE WAR", "Russia says it downed 918 drones",
     "Kyiv's overnight barrage reaches Moscow; trains disrupted near "
     "Rostov.", icon_drone),
]

TICKER = ("ALSO TODAY:  Serbia's ruling party to boycott the presidential vote  •  "
          "EU cuts asylum relocation pledges  •  Senate grills Nvidia chief on "
          "China chips  •  Oil slides about $2 a barrel  •  Trump signs permitting "
          "overhaul  •  Berlin summons Russian envoy after embassy strike")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)

    # ---- masthead ----
    d.rectangle([14, 14, W - 15, 118], fill=NAVY)
    d.rectangle([14, 118, W - 15, 122], fill=GOLD)
    f_title = font(SERIF_B, 58)
    d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=f_title,
           fill=(248, 243, 230), anchor="ma")
    f_date = font(SANS_B, 24)
    d.text((W // 2, 92), "FRIDAY, 4 DECEMBER 2026", font=f_date,
           fill=GOLD, anchor="ma")

    # ---- lead story ----
    y = 140
    f_kick = font(SANS_B, 20)
    d.text((28, y), "LEAD  —  UKRAINE", font=f_kick, fill=RED)
    y += 30
    f_head = font(SERIF_B, 46)
    head = wrap(d, "KYIV MALL HIT AS RUSSIA BOMBS CAPITAL FOR THIRD DAY",
                f_head, W - 56)
    y = text_block(d, 28, y, head, f_head, INK, leading=54)
    y += 4
    f_deck = font(SANS, 24)
    deck = wrap(d, "Four killed and 26 hurt in a morning strike on the Oasis "
                   "centre in Obolon — with no air-raid warning sounded.",
                f_deck, W - 56)
    y = text_block(d, 28, y, deck, f_deck, (40, 40, 40), leading=30)
    y += 12
    draw_skyline(d, 28, y, W - 28, y + 120)
    y += 120 + 14
    d.line([28, y, W - 28, y], fill=RULE, width=2)
    y += 14

    # ---- supporting stories: 2 columns x 3 rows ----
    col_w = (W - 56 - 24) // 2
    row_h = 130
    f_k2 = font(SANS_B, 17)
    f_h2 = font(SERIF_B, 25)
    f_b2 = font(SANS, 18)
    for i, (kicker, headline, body, icon) in enumerate(STORIES):
        cx = 28 + (i % 2) * (col_w + 24)
        cy = y + (i // 2) * row_h
        icon(d, cx, cy + 4, 56)
        tx = cx + 68
        d.text((tx, cy), kicker, font=f_k2, fill=RED)
        hl = wrap(d, headline, f_h2, col_w - 68)
        yy = text_block(d, tx, cy + 22, hl[:2], f_h2, INK, leading=28)
        bl = wrap(d, body, f_b2, col_w - 68)
        text_block(d, tx, yy + 2, bl[:2], f_b2, (60, 60, 60), leading=21)
        if i % 2 == 0:
            d.line([cx + col_w + 12, cy, cx + col_w + 12, cy + row_h - 16],
                   fill=RULE, width=1)
    y += 3 * row_h + 6
    d.line([28, y, W - 28, y], fill=RULE, width=2)

    # ---- footer ticker ----
    fy = y + 12
    d.rectangle([14, fy, W - 15, H - 15], fill=(18, 18, 18))
    f_tick = font(SANS, 20)
    lines = wrap(d, TICKER, f_tick, W - 56)
    ty = fy + 12
    for line in lines[:3]:
        d.text((28, ty), line, font=f_tick, fill=(235, 230, 215))
        ty += 26

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
