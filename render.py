# Renderer for news-image-20261126 v1 (draft). Draws a 1024x1024 newspaper front page.
# Layout follows the proven news-image structure (masthead, three leads, grid,
# map, also-list, date check) with all artwork and copy made for 26 Nov 2026.
import math
import os
import random
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

from content import (LEADS, GRID, ALSO, NUMBERS, TIMELINE, DATE_CHECK,
                     REGION_COLORS, BADGES, PINS)

PAGE_W, PAGE_H = 1024, 1024
EDGE = 18
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (178, 34, 34)
NAVY = (31, 58, 95)
GREY = (110, 110, 105)
RULE = (205, 198, 184)

DJ = "/usr/share/fonts/truetype/dejavu"
LB = "/usr/share/fonts/truetype/liberation"


def load_font(path, size):
    return ImageFont.truetype(path, size)


F_SERIF = f"{DJ}/DejaVuSerif-Bold.ttf"
F_SERIF_R = f"{DJ}/DejaVuSerif.ttf"
F_SANS = f"{DJ}/DejaVuSans.ttf"
F_SANS_B = f"{DJ}/DejaVuSans-Bold.ttf"
F_SANS_I = f"{LB}/LiberationSans-Italic.ttf"
F_SANS_BI = f"{LB}/LiberationSans-BoldItalic.ttf"


def fit_lines(d, text, f, max_w):
    """Greedy word wrap; returns the lines that fit inside max_w."""
    out, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def badge(d, x, y, key, size=9):
    label, bg, fg = BADGES[key]
    f = load_font(F_SANS_B, size)
    tw = d.textlength(label, font=f)
    bw, bh = int(tw) + 8, size + 6
    d.rounded_rectangle([x, y, x + bw, y + bh], radius=2, fill=bg)
    d.text((x + 4, y + 3), label, font=f, fill=fg)
    return bw


def blit(img, painter, x, y, w, h):
    """Paint a scene on a temp image so nothing spills past its box."""
    tmp = Image.new("RGB", (int(w), int(h)), PAPER)
    td = ImageDraw.Draw(tmp)
    painter(td, 0, 0, int(w), int(h))
    img.paste(tmp, (int(x), int(y)))


# ---------------- lead artwork (about 320 x 64) ----------------

def paint_strike(d, x, y, w, h):
    """Night sky over Kyiv: missile trails and a burst over the Left Bank."""
    d.rectangle([x, y, x + w, y + h], fill=(13, 27, 42))
    rng = random.Random(26)
    for _ in range(20):
        sx, sy = x + rng.randint(4, w - 4), y + rng.randint(4, h - 4)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # missile trails, bright heads at the lower end
    for (x1, y1, x2, y2) in [(x + 60, y + 6, x + 40, y + 40),
                             (x + 130, y + 4, x + 112, y + 36),
                             (x + 200, y + 10, x + 186, y + 38)]:
        d.line([(x1, y1), (x2, y2)], fill=(255, 235, 59), width=2)
        d.ellipse([x2 - 3, y2 - 3, x2 + 3, y2 + 3], fill=(255, 255, 255))
    # explosion burst, bottom left
    pts = []
    for i in range(12):
        ang = i * math.pi / 6
        r = 18 if i % 2 == 0 else 8
        pts.append((x + 52 + r * math.cos(ang), y + h - 14 + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 152, 0))
    d.ellipse([x + 46, y + h - 20, x + 58, y + h - 8], fill=(255, 235, 59))
    # "7 HURT" tag, top right
    tag = "7 HURT"
    f = load_font(F_SANS_B, 12)
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle([x + w - tw - 18, y + 6, x + w - 8, y + 28], radius=3, fill=(178, 34, 34))
    d.text((x + w - tw - 13, y + 10), tag, font=f, fill=(255, 255, 255))


def paint_summit(d, x, y, w, h):
    """EU blue, a ring of twelve stars, and the budget figure."""
    d.rectangle([x, y, x + w, y + h], fill=(0, 51, 153))
    cx, cy, r = x + w - 52, y + h // 2, 24
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 235, 59))
    d.text((x + 14, y + 10), "€1.6tn", font=load_font(F_SANS_B, 30), fill=(255, 255, 255))
    d.text((x + 14, y + 44), "budget 2028–34", font=load_font(F_SANS, 11), fill=(255, 235, 59))


def paint_rebound(d, x, y, w, h):
    """Three markets rising after the sell-off: Taiex steepest, Kospi shallowest."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 243, 224))
    for gy in range(1, 4):
        gyv = y + gy * h // 4
        d.line([(x + 8, gyv), (x + w - 8, gyv)], fill=(232, 213, 190), width=1)
    # rising lines: Taiex +2.5% (green), Nikkei +0.9% (blue), Kospi +0.3% (orange).
    # Lines stop before the "BoK 3.25%" tag so no line crosses a label.
    taiex = [(x + 10, y + h - 18), (x + 70, y + h - 30), (x + 130, y + h - 38),
             (x + 190, y + h - 46), (x + 230, y + h - 52), (x + w - 95, y + 14)]
    d.line(taiex, fill=(46, 125, 50), width=4, joint="curve")
    for px, py in taiex[1:-1]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(46, 125, 50))
    nikkei = [(x + 10, y + h - 18), (x + 70, y + h - 24), (x + 130, y + h - 30),
              (x + 190, y + h - 34), (x + 230, y + h - 38), (x + w - 95, y + 24)]
    d.line(nikkei, fill=(21, 101, 192), width=3, joint="curve")
    kospi = [(x + 10, y + h - 18), (x + 70, y + h - 21), (x + 130, y + h - 24),
             (x + 190, y + h - 26), (x + 230, y + h - 28), (x + w - 95, y + 32)]
    d.line(kospi, fill=(230, 81, 0), width=3, joint="curve")
    # "BoK 3.25%" tag, top right
    tag = "BoK 3.25%"
    f = load_font(F_SANS_B, 11)
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle([x + w - tw - 18, y + 6, x + w - 8, y + 26], radius=3, fill=(38, 50, 56))
    d.text((x + w - tw - 13, y + 10), tag, font=f, fill=(255, 255, 255))
    # colour-coded legend row at the bottom, one label per market.
    f_leg = load_font(F_SANS_B, 11)
    labels = [("TAIEX +2.5%", (46, 125, 50)), ("NIKKEI +0.9%", (21, 101, 192)),
              ("KOSPI +0.3%", (230, 81, 0))]
    lx = x + 10
    for txt, col in labels:
        d.text((lx, y + h - 16), txt, font=f_leg, fill=col)
        lx += d.textlength(txt, font=f_leg) + 10


# ---------------- grid mini-artwork (about 190 x 36) ----------------

def paint_blast9(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 243, 224))
    pts = []
    for i in range(12):
        ang = i * math.pi / 6
        r = 15 if i % 2 == 0 else 6
        pts.append((x + 30 + r * math.cos(ang), y + h // 2 + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 152, 0))
    d.ellipse([x + 25, y + h // 2 - 5, x + 35, y + h // 2 + 5], fill=(255, 235, 59))
    d.text((x + 52, y + 11), "9 killed", font=load_font(F_SANS_B, 13), fill=(178, 34, 34))


def paint_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 27, 42))
    # rocket body, nose and flame
    d.polygon([(x + 28, y + 4), (x + 36, y + 4), (x + 32, y + 12)], fill=(178, 34, 34))
    d.rectangle([x + 28, y + 12, x + 36, y + 26], fill=(236, 239, 241))
    d.polygon([(x + 28, y + 26), (x + 24, y + 32), (x + 28, y + 30)], fill=(120, 130, 140))
    d.polygon([(x + 36, y + 26), (x + 40, y + 32), (x + 36, y + 30)], fill=(120, 130, 140))
    d.polygon([(x + 32, y + 26), (x + 36, y + 33), (x + 32, y + 35), (x + 28, y + 33)],
              fill=(255, 152, 0))
    d.text((x + 48, y + 11), "nukes", font=load_font(F_SANS_B, 13), fill=(255, 255, 255))


def paint_letter(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 248, 225))
    d.rectangle([x + 14, y + 8, x + 48, y + 28], fill=(255, 255, 255), outline=(120, 130, 140), width=1)
    d.line([(x + 14, y + 8), (x + 31, y + 19), (x + 48, y + 8)], fill=(120, 130, 140), width=1)
    d.text((x + 56, y + 10), "100,000", font=load_font(F_SANS_B, 14), fill=(178, 34, 34))
    d.text((x + 56, y + 24), "letters", font=load_font(F_SANS, 9), fill=(110, 110, 105))


def paint_tariff17(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(227, 242, 253))
    d.text((x + 12, y + 6), "17%", font=load_font(F_SANS_B, 20), fill=(178, 34, 34))
    d.text((x + 66, y + 11), "25% if no deal", font=load_font(F_SANS, 10), fill=(26, 26, 26))


def paint_pact(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 245, 233))
    d.ellipse([x + 14, y + 8, x + 38, y + 30], outline=(21, 101, 192), width=3)
    d.ellipse([x + 28, y + 8, x + 52, y + 30], outline=(46, 125, 50), width=3)
    d.text((x + 60, y + 10), "48 seats", font=load_font(F_SANS_B, 13), fill=(27, 94, 32))


def paint_memorial(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 58, 95))
    # candle flame
    d.polygon([(x + 28, y + 4), (x + 34, y + 12), (x + 28, y + 18), (x + 22, y + 12)],
              fill=(255, 235, 59))
    d.rectangle([x + 24, y + 18, x + 32, y + 32], fill=(236, 239, 241))
    d.text((x + 42, y + 10), "166", font=load_font(F_SANS_B, 15), fill=(255, 255, 255))
    d.text((x + 42, y + 25), "dead", font=load_font(F_SANS, 9), fill=(255, 255, 255))


def paint_debate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 27, 42))
    # TV screen with four podiums, one per candidate
    d.rectangle([x + 12, y + 6, x + 64, y + 30], fill=(21, 101, 192), outline=(255, 255, 255), width=1)
    for cx in (20, 32, 44, 56):
        d.ellipse([x + cx - 3, y + 22, x + cx + 3, y + 28], fill=(255, 235, 59))
    d.text((x + 72, y + 10), "22:00", font=load_font(F_SANS_B, 15), fill=(255, 255, 255))
    d.text((x + 72, y + 25), "4-way", font=load_font(F_SANS, 9), fill=(255, 235, 59))


def paint_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(227, 242, 253))
    d.rectangle([x + 16, y + 12, x + 48, y + 32], fill=(21, 101, 192))
    d.line([(x + 24, y + 12), (x + 40, y + 12)], fill=(255, 255, 255), width=2)
    d.rectangle([x + 26, y + 4, x + 38, y + 12], fill=(255, 255, 255), outline=(21, 101, 192), width=1)
    d.text((x + 56, y + 10), "Sun 29", font=load_font(F_SANS_B, 14), fill=(13, 71, 161))


def paint_speech(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 248, 225))
    d.rounded_rectangle([x + 12, y + 6, x + 52, y + 26], radius=4, fill=(255, 255, 255),
                        outline=(120, 130, 140), width=1)
    d.polygon([(x + 20, y + 26), (x + 26, y + 26), (x + 20, y + 33)], fill=(255, 255, 255))
    d.text((x + 18, y + 11), "…", font=load_font(F_SANS_B, 12), fill=(26, 26, 26))
    d.text((x + 60, y + 10), "spiral", font=load_font(F_SANS_B, 13), fill=(178, 34, 34))


def paint_scales(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(239, 235, 233))
    d.line([(x + 14, y + 8), (x + 50, y + 8)], fill=(93, 64, 55), width=2)
    d.line([(x + 32, y + 8), (x + 32, y + 30)], fill=(93, 64, 55), width=2)
    d.line([(x + 14, y + 8), (x + 14, y + 20)], fill=(93, 64, 55), width=1)
    d.line([(x + 50, y + 8), (x + 50, y + 20)], fill=(93, 64, 55), width=1)
    d.pieslice([x + 8, y + 20, x + 20, y + 28], 0, 180, fill=(121, 85, 72))
    d.pieslice([x + 44, y + 20, x + 56, y + 28], 0, 180, fill=(121, 85, 72))
    d.text((x + 62, y + 11), "ICJ", font=load_font(F_SANS_B, 13), fill=(26, 26, 26))


def paint_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(227, 242, 253))
    d.polygon([(x + 14, y + 6), (x + 50, y + 6), (x + 32, y + 16)], fill=(21, 101, 192))
    for cx in (20, 28, 36, 44):
        d.rectangle([x + cx - 2, y + 16, x + cx + 2, y + 30], fill=(21, 101, 192))
    d.rectangle([x + 12, y + 30, x + 52, y + 34], fill=(21, 101, 192))
    d.text((x + 60, y + 10), "104", font=load_font(F_SANS_B, 15), fill=(178, 34, 34))
    d.text((x + 60, y + 25), "offices", font=load_font(F_SANS, 9), fill=(110, 110, 105))


SCENES = {
    "strike": paint_strike, "summit": paint_summit, "rebound": paint_rebound,
    "blast9": paint_blast9, "rocket": paint_rocket, "letter": paint_letter,
    "tariff17": paint_tariff17, "pact": paint_pact, "memorial": paint_memorial,
    "ballot": paint_ballot, "debate": paint_debate, "speech": paint_speech, "scales": paint_scales,
    "bank": paint_bank,
}

# ---------------- dotted world map ----------------
# Land as rectangles in a 44 x 22 cell grid (col, row, col, row, inclusive).
LAND_RECTS = [
    (1, 1, 13, 2), (2, 2, 13, 4), (2, 5, 12, 7), (4, 8, 7, 10), (5, 10, 6, 11),
    (14, 0, 17, 2),
    (11, 11, 16, 12), (12, 13, 16, 15), (12, 16, 14, 19), (13, 20, 13, 21),
    (20, 1, 22, 3), (19, 3, 24, 5), (19, 6, 23, 6),
    (19, 7, 26, 9), (20, 10, 25, 13), (21, 14, 24, 16), (26, 14, 26, 15),
    (25, 6, 28, 8),
    (23, 1, 43, 3), (27, 4, 35, 6), (33, 5, 40, 8), (30, 7, 33, 10),
    (36, 8, 39, 11), (35, 12, 42, 13), (41, 4, 42, 7),
    (35, 14, 39, 16), (38, 17, 38, 17), (42, 17, 43, 18),
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(227, 238, 245), outline=RULE, width=1)
    cols, rows = 44, 22
    cw, ch = w / cols, h / rows
    land = set()
    for c0, r0, c1, r1 in LAND_RECTS:
        for cc in range(c0, c1 + 1):
            for rr in range(r0, r1 + 1):
                land.add((cc, rr))
    for cc, rr in land:
        cx, cy = x + (cc + 0.5) * cw, y + (rr + 0.5) * ch
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(176, 164, 140))
    for num, (fx, fy) in sorted(PINS.items()):
        px, py = x + fx * w, y + fy * h
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(178, 34, 34), outline=(255, 255, 255), width=1)
        f = load_font(F_SANS_B, 10)
        tw = d.textlength(str(num), font=f)
        d.text((px - tw / 2, py - 7), str(num), font=f, fill=(255, 255, 255))
    d.text((x + 4, y + h - 14), "Pins are schematic — numbered as in the stories above.",
           font=load_font(F_SANS_I, 8), fill=GREY)


# ---------------- page layout ----------------

def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = EDGE, PAGE_W - EDGE
    cw = x1 - x0

    # counts, computed from the data (not hard-coded)
    n_stories = len(LEADS) + len(GRID) + len(ALSO)
    rc = Counter()
    for s in LEADS + GRID:
        rc[s["region"]] += 1
    for n, pl, rg, fd, bd, h, b in ALSO:
        rc[rg] += 1
    n_regions = sum(1 for v in rc.values() if v > 0)
    fc = Counter()
    for s in LEADS + GRID:
        fc[s["field"]] += 1
    for n, pl, rg, fd, bd, h, b in ALSO:
        fc[fd] += 1
    n_fields = len(fc)

    # ---- masthead ----
    f_mast = load_font(F_SANS_B, 13)
    d.text((x0, 10), "THE WORLD IN ONE DAY", font=f_mast, fill=INK)
    right = f"{n_stories} STORIES  ·  {n_regions} REGIONS  ·  {n_fields} FIELDS"
    d.text((x1 - d.textlength(right, font=f_mast), 10), right, font=f_mast, fill=INK)
    d.line([(x0, 30), (x1, 30)], fill=INK, width=2)

    # ---- date title + lead sub-headline ----
    d.text((x0, 36), "Thursday 26 November 2026", font=load_font(F_SERIF, 46), fill=INK)
    f_sub = load_font(F_SANS_B, 13)
    sub = ("Russia hits Kyiv with ballistic missiles  ·  EU leaders deadlocked over "
           "€1.6tn budget  ·  Asian stocks rebound as Korea hikes rates")
    d.text((x0, 86), sub, font=f_sub, fill=RED)
    d.line([(x0, 104), (x1, 104)], fill=RULE, width=1)

    # ---- region chips, only regions that have stories ----
    order = ["N. AMERICA", "LATIN AMERICA", "EUROPE", "MIDDLE EAST", "N. AFRICA",
             "SUB-SAHARAN AFRICA", "SOUTH ASIA", "EAST & SE ASIA", "OCEANIA", "GLOBAL"]
    f_chip = load_font(F_SANS_B, 10)
    chips = [(r, f"{r} {rc[r]}") for r in order if rc[r] > 0]
    widths = [d.textlength(t, font=f_chip) + 14 for _, t in chips]
    total = sum(widths) + 4 * (len(chips) - 1)
    if total > cw:
        f_chip = load_font(F_SANS_B, 9)
        widths = [d.textlength(t, font=f_chip) + 12 for _, t in chips]
        total = sum(widths) + 4 * (len(chips) - 1)
    cx = x0 + (cw - total) / 2
    for (r, t), wch in zip(chips, widths):
        d.rounded_rectangle([cx, 110, cx + wch, 110 + 21], radius=3, fill=REGION_COLORS[r])
        d.text((cx + (wch - d.textlength(t, font=f_chip)) / 2, 115), t, font=f_chip,
               fill=(255, 255, 255))
        cx += wch + 4

    # ---- fields, two lines, most-covered first ----
    f_fld = load_font(F_SANS, 10)
    f_fld_b = load_font(F_SANS_B, 10)
    ranked = sorted(fc.items(), key=lambda kv: (-kv[1], kv[0]))
    names = [k.title() for k, _ in ranked]
    half = (len(names) + 1) // 2
    line1, line2 = names[:half], names[half:]

    def fld_text(ns):
        return "  ·  ".join(f"{n} {fc[n.upper()]}" for n in ns)

    d.text((x0, 140), f"{n_fields} FIELDS —", font=f_fld_b, fill=INK)
    lx = x0 + d.textlength(f"{n_fields} FIELDS —  ", font=f_fld_b)
    d.text((lx, 140), fld_text(line1), font=f_fld, fill=INK)
    d.text((lx, 156), fld_text(line2), font=f_fld, fill=INK)

    # ---- the day in numbers ----
    ny, nh = 172, 42
    d.rectangle([x0, ny, x1, ny + nh], fill=(255, 255, 255), outline=RULE, width=1)
    cell = cw / len(NUMBERS)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = x0 + i * cell
        if i:
            d.line([(cx, ny + 6), (cx, ny + nh - 6)], fill=RULE, width=1)
        d.text((cx + 6, ny + 3), num, font=load_font(F_SANS_B, 18), fill=RED)
        ly = ny + 24
        for ll in fit_lines(d, lab, load_font(F_SANS, 8), cell - 12)[:2]:
            d.text((cx + 6, ly), ll, font=load_font(F_SANS, 8), fill=GREY)
            ly += 8.5

    # ---- timeline band ----
    ty, th = 220, 38
    d.rectangle([x0, ty, x1, ty + th], fill=NAVY)
    f_tl_b = load_font(F_SANS_B, 10)
    f_tl = load_font(F_SANS, 10)
    d.text((x0 + 8, ty + 5), "TIMELINE", font=f_tl_b, fill=(255, 235, 59))
    d.text((x0 + 8, ty + 21), "ALL TIMES UTC", font=load_font(F_SANS_B, 8), fill=(255, 255, 255))
    tl_x = x0 + 86
    row1, row2 = TIMELINE[:5], TIMELINE[5:]

    def draw_tl_row(items, ypos):
        x = tl_x
        for j, (tm, ev) in enumerate(items):
            if j:
                d.text((x, ypos), "·", font=f_tl, fill=(255, 255, 255))
                x += d.textlength("·  ", font=f_tl)
            d.text((x, ypos), tm, font=f_tl_b, fill=(255, 235, 59))
            x += d.textlength(tm + " ", font=f_tl_b)
            d.text((x, ypos), ev, font=f_tl, fill=(255, 255, 255))
            x += d.textlength(ev + "  ", font=f_tl)

    draw_tl_row(row1, ty + 5)
    draw_tl_row(row2, ty + 21)

    # ---- leads ----
    lead_y, lead_h = 264, 242
    lead_w = int((cw - 24) / 3)
    for i, s in enumerate(LEADS):
        lx = x0 + i * (lead_w + 12)
        blit(img, SCENES[s["scene"]], lx, lead_y, lead_w, 64)
        ky = lead_y + 72
        kick = f"{s['n']} · {s['place']} — {s['field']}"
        d.text((lx, ky), kick, font=load_font(F_SANS_B, 10), fill=REGION_COLORS[s["region"]])
        badge(d, lx + lead_w - 62, ky - 1, s["badge"], size=9)
        hy = ky + 17
        for ln in fit_lines(d, s["headline"], load_font(F_SERIF, 16), lead_w)[:2]:
            d.text((lx, hy), ln, font=load_font(F_SERIF, 16), fill=INK)
            hy += 19
        by = hy + 4
        for ln in fit_lines(d, s["body"], load_font(F_SANS, 9.5), lead_w)[:6]:
            d.text((lx, by), ln, font=load_font(F_SANS, 9.5), fill=(51, 51, 51))
            by += 11.5
        wy = by + 4
        d.text((lx, wy), "WHY IT MATTERS", font=load_font(F_SANS_B, 8), fill=RED)
        for ln in fit_lines(d, s["why"], load_font(F_SANS_I, 9), lead_w)[:1]:
            d.text((lx, wy + 11), ln, font=load_font(F_SANS_I, 9), fill=(51, 51, 51))
        d.text((lx, lead_y + lead_h - 14), f"Source: {s['source']}",
               font=load_font(F_SANS, 8), fill=GREY)
        d.line([(lx, lead_y + lead_h - 2), (lx + lead_w, lead_y + lead_h - 2)], fill=RULE, width=1)

    # ---- grid of 10 ----
    grid_y, grid_h = 512, 232
    card_w = int((cw - 32) / 5)
    card_h = (grid_h - 8) / 2
    for i, s in enumerate(GRID):
        row, col = divmod(i, 5)
        gx = x0 + col * (card_w + 8)
        gy = grid_y + row * (card_h + 8)
        blit(img, SCENES[s["scene"]], gx, gy, card_w, 36)
        ky = gy + 39
        kick = f"{s['n']} · {s['place']} — {s['field']}"
        d.text((gx, ky), kick, font=load_font(F_SANS_B, 9), fill=REGION_COLORS[s["region"]])
        badge(d, gx + card_w - 58, ky - 1, s["badge"], size=8)
        hy = ky + 13
        for ln in fit_lines(d, s["headline"], load_font(F_SERIF, 12), card_w)[:2]:
            d.text((gx, hy), ln, font=load_font(F_SERIF, 12), fill=INK)
            hy += 13
        by = hy + 2
        for ln in fit_lines(d, s["body"], load_font(F_SANS, 9), card_w)[:2]:
            d.text((gx, by), ln, font=load_font(F_SANS, 9), fill=(51, 51, 51))
            by += 10.5
        d.text((gx, gy + card_h - 10), s["source"], font=load_font(F_SANS, 8), fill=GREY)

    # ---- map + also on ----
    sec_y = 752
    d.text((x0, sec_y), "THE MAP — WHERE IT HAPPENED", font=load_font(F_SANS_B, 11), fill=INK)
    ax = x0 + 312
    d.text((ax, sec_y), f"ALSO ON THURSDAY 26 NOVEMBER — {len(ALSO)} MORE STORIES",
           font=load_font(F_SANS_B, 11), fill=INK)
    d.line([(x0, sec_y + 16), (x1, sec_y + 16)], fill=INK, width=1)
    draw_map(d, x0, sec_y + 22, 300, 184)
    # also list: two columns, one line per story, badge pill at the right edge
    col_w = 333
    cols_x = [ax, ax + col_w + 10]
    half_also = (len(ALSO) + 1) // 2
    for ci, chunk in enumerate([ALSO[:half_also], ALSO[half_also:]]):
        cx = cols_x[ci]
        iy = sec_y + 22
        for (n, pl, rg, fd, bd, h, b) in chunk:
            f_a = load_font(F_SANS, 8.5)
            f_ab = load_font(F_SANS_B, 8.5)
            label, _, _ = BADGES[bd]
            f_bg = load_font(F_SANS_B, 7)
            bw = int(d.textlength(label, font=f_bg)) + 8
            max_tw = col_w - bw - 6
            prefix = f"{n} · {pl} — "
            pw = d.textlength(prefix, font=f_ab)
            head = h
            while pw + d.textlength(head, font=f_a) > max_tw and len(head) > 12:
                head = head[:-2] + "…"
            d.text((cx, iy), prefix, font=f_ab, fill=REGION_COLORS[rg])
            d.text((cx + pw, iy), head, font=f_a, fill=INK)
            badge(d, cx + col_w - bw, iy, bd, size=7)
            iy += 9.5
    # ---- date check ----
    dc_y, dc_h = 962, 34
    d.rectangle([x0, dc_y, x1, dc_y + dc_h], fill=(253, 231, 227), outline=RED, width=2)
    dy = dc_y + 4
    for ln in fit_lines(d, DATE_CHECK, load_font(F_SANS_B, 9.5), cw - 16)[:2]:
        d.text((x0 + 8, dy), ln, font=load_font(F_SANS_B, 9.5), fill=(122, 20, 20))
        dy += 12
    # ---- footer: legend + sources ----
    fx = x0
    fy = 1004
    d.text((fx, fy), "STATUS:", font=load_font(F_SANS_B, 8), fill=INK)
    fx += d.textlength("STATUS:  ", font=load_font(F_SANS_B, 8))
    for bd, meaning in [("OFFICIAL", "official announcement"),
                        ("REPORTED", "reported by news outlets"),
                        ("CLAIM", "one side’s account, unverified")]:
        bw = badge(d, fx, fy - 1, bd, size=7)
        fx += bw + 4
        d.text((fx, fy), meaning, font=load_font(F_SANS, 8), fill=GREY)
        fx += d.textlength(meaning + "   ·   ", font=load_font(F_SANS, 8))
    src = ("Sources: Reuters · AP · AFP · ANI · BBC · Sky News · Yonhap · NBC · France 24 · "
           "KCNA · Bangladesh Bank · The Business Standard · FT · Al Jazeera — Every drawing on this page is "
           "original artwork made for this edition.")
    d.text((x0, fy + 10), src, font=load_font(F_SANS, 8), fill=GREY)
    return img, d


if __name__ == "__main__":
    out = os.environ.get("ENTRY_PNG", "entry.png")
    image, _ = build()
    image.save(out, format="PNG", optimize=True)
    print("saved", out, image.size)
