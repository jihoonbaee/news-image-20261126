# Painter for news-image-20261126 v2 (refresh). Draws a 1024x1024 newspaper
# front page. The page follows the usual news-image shape (masthead, three
# leads, a grid of ten, a map, an also-list, a date check) with every picture
# and every line of copy drawn for 26 Nov 2026.
import math as maths

from collections import Counter as _Tally
from os import environ as _env
from random import Random as _Seeded

from PIL import Image as _Canvas
from PIL import ImageDraw as _Pen
from PIL import ImageFont as _Type

from content import (
    TOP_STORIES,
    GRID_STORIES,
    ALSO_STORIES,
    DAY_NUMBERS,
    DAY_TIMELINE,
    DATE_CHECK_BOX,
    REGION_PAINT,
    BADGE_STYLE,
    MAP_PINS,
)

SHEET_W, SHEET_H = 1024, 1024
MARGIN = 18
PAPER_TONE = (247, 242, 231)
INK_TONE = (26, 26, 26)
RED_TONE = (178, 34, 34)
NAVY_TONE = (31, 58, 95)
GREY_TONE = (110, 110, 105)
RULE_TONE = (205, 198, 184)

DEJAVU_DIR = "/usr/share/fonts/truetype/dejavu"
LIBER_DIR = "/usr/share/fonts/truetype/liberation"


def fetch_font(path, size):
    return _Type.truetype(path, size)


SERIF_BOLD = DEJAVU_DIR + "/DejaVuSerif-Bold.ttf"
SERIF_PLAIN = DEJAVU_DIR + "/DejaVuSerif.ttf"
SANS_PLAIN = DEJAVU_DIR + "/DejaVuSans.ttf"
SANS_BOLD = DEJAVU_DIR + "/DejaVuSans-Bold.ttf"
SANS_ITALIC = LIBER_DIR + "/LiberationSans-Italic.ttf"
SANS_BOLDITALIC = LIBER_DIR + "/LiberationSans-BoldItalic.ttf"


def wrap_text(pen, text, face, limit):
    """Greedy word wrap; returns the lines that fit inside limit."""
    lines = []
    current = ""
    words = text.split(" ")
    for word in words:
        candidate = (current + " " + word).strip()
        if pen.textlength(candidate, font=face) <= limit:
            current = candidate
            continue
        if current:
            lines.append(current)
        current = word
    if current:
        lines.append(current)
    return lines


def draw_badge(pen, x, y, key, size=9):
    word, back, fore = BADGE_STYLE[key]
    face = fetch_font(SANS_BOLD, size)
    span = pen.textlength(word, font=face)
    pw, ph = int(span) + 8, size + 6
    pen.rounded_rectangle([x, y, x + pw, y + ph], radius=2, fill=back)
    pen.text((x + 4, y + 3), word, font=face, fill=fore)
    return pw


def paint_into(canvas, painter, x, y, w, h):
    """Paint a scene on a scratch image so nothing spills past its box."""
    tile = _Canvas.new("RGB", (int(w), int(h)), PAPER_TONE)
    tile_pen = _Pen.Draw(tile)
    painter(tile_pen, 0, 0, int(w), int(h))
    canvas.paste(tile, (int(x), int(y)))


def burst_points(cx, cy, outer, inner):
    """Twelve-point starburst, alternating outer and inner radius."""
    points = []
    for step in range(12):
        angle = step * maths.pi / 6
        radius = outer if step % 2 == 0 else inner
        points.append((cx + radius * maths.cos(angle), cy + radius * maths.sin(angle)))
    return points


# ================ lead artwork (about 320 x 64) ================

def draw_strike(pen, left, top, wide, tall):
    """Kyiv at night: missile trails and a burst over the Left Bank."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(13, 27, 42))
    dice = _Seeded(26)
    for _star in range(20):
        px = left + dice.randint(4, wide - 4)
        py = top + dice.randint(4, tall - 4)
        pen.ellipse([px, py, px + 2, py + 2], fill=(255, 255, 255))
    # missile trails, bright heads at their lower end
    trails = [
        (left + 60, top + 6, left + 40, top + 40),
        (left + 130, top + 4, left + 112, top + 36),
        (left + 200, top + 10, left + 186, top + 38),
    ]
    for x1, y1, x2, y2 in trails:
        pen.line([(x1, y1), (x2, y2)], fill=(255, 235, 59), width=2)
        pen.ellipse([x2 - 3, y2 - 3, x2 + 3, y2 + 3], fill=(255, 255, 255))
    # burst of the explosion, bottom left
    pen.polygon(burst_points(left + 52, top + tall - 14, 18, 8), fill=(255, 152, 0))
    pen.ellipse(
        [left + 46, top + tall - 20, left + 58, top + tall - 8], fill=(255, 235, 59)
    )
    # the "7 HURT" tag, top right
    label = "7 HURT"
    face = fetch_font(SANS_BOLD, 12)
    span = pen.textlength(label, font=face)
    pen.rounded_rectangle(
        [left + wide - span - 18, top + 6, left + wide - 8, top + 28],
        radius=3,
        fill=(178, 34, 34),
    )
    pen.text((left + wide - span - 13, top + 10), label, font=face, fill=(255, 255, 255))


def draw_summit(pen, left, top, wide, tall):
    """EU blue, twelve stars in a ring, and the budget figure."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(0, 51, 153))
    mid_x, mid_y, ring = left + wide - 52, top + tall // 2, 24
    for step in range(12):
        angle = -maths.pi / 2 + step * maths.pi / 6
        sx = mid_x + ring * maths.cos(angle)
        sy = mid_y + ring * maths.sin(angle)
        pen.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 235, 59))
    pen.text(
        (left + 14, top + 10), "€1.6tn", font=fetch_font(SANS_BOLD, 30), fill=(255, 255, 255)
    )
    pen.text(
        (left + 14, top + 44),
        "budget 2028–34",
        font=fetch_font(SANS_PLAIN, 11),
        fill=(255, 235, 59),
    )


def draw_market_chart(pen, left, top, wide, tall):
    """Three markets climbing back after the sell-off: Taiex steepest, Kospi shallowest."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(255, 243, 224))
    for step in range(1, 4):
        line_y = top + step * tall // 4
        pen.line(
            [(left + 8, line_y), (left + wide - 8, line_y)],
            fill=(232, 213, 190),
            width=1,
        )
    # rising lines: Taiex +2.5% in green, Nikkei +0.9% in blue, Kospi +0.3% in orange.
    # The lines stop short of the "BoK 3.25%" tag so none crosses a label.
    taiex = [
        (left + 10, top + tall - 18),
        (left + 70, top + tall - 30),
        (left + 130, top + tall - 38),
        (left + 190, top + tall - 46),
        (left + 230, top + tall - 52),
        (left + wide - 95, top + 14),
    ]
    pen.line(taiex, fill=(46, 125, 50), width=4, joint="curve")
    for qx, qy in taiex[1:-1]:
        pen.ellipse([qx - 3, qy - 3, qx + 3, qy + 3], fill=(46, 125, 50))
    nikkei = [
        (left + 10, top + tall - 18),
        (left + 70, top + tall - 24),
        (left + 130, top + tall - 30),
        (left + 190, top + tall - 34),
        (left + 230, top + tall - 38),
        (left + wide - 95, top + 24),
    ]
    pen.line(nikkei, fill=(21, 101, 192), width=3, joint="curve")
    kospi = [
        (left + 10, top + tall - 18),
        (left + 70, top + tall - 21),
        (left + 130, top + tall - 24),
        (left + 190, top + tall - 26),
        (left + 230, top + tall - 28),
        (left + wide - 95, top + 32),
    ]
    pen.line(kospi, fill=(230, 81, 0), width=3, joint="curve")
    # the "BoK 3.25%" tag, top right
    label = "BoK 3.25%"
    face = fetch_font(SANS_BOLD, 11)
    span = pen.textlength(label, font=face)
    pen.rounded_rectangle(
        [left + wide - span - 18, top + 6, left + wide - 8, top + 26],
        radius=3,
        fill=(38, 50, 56),
    )
    pen.text((left + wide - span - 13, top + 10), label, font=face, fill=(255, 255, 255))
    # legend row at the bottom, colour-coded, one label per market.
    leg_face = fetch_font(SANS_BOLD, 11)
    marks = [
        ("TAIEX +2.5%", (46, 125, 50)),
        ("NIKKEI +0.9%", (21, 101, 192)),
        ("KOSPI +0.3%", (230, 81, 0)),
    ]
    lx = left + 10
    for txt, col in marks:
        pen.text((lx, top + tall - 16), txt, font=leg_face, fill=col)
        lx += pen.textlength(txt, font=leg_face) + 10


# ================ grid mini-artwork (about 190 x 36) ================

def draw_blast(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(255, 243, 224))
    pen.polygon(
        burst_points(left + 30, top + tall // 2, 15, 6), fill=(255, 152, 0)
    )
    pen.ellipse(
        [left + 25, top + tall // 2 - 5, left + 35, top + tall // 2 + 5],
        fill=(255, 235, 59),
    )
    pen.text(
        (left + 52, top + 11), "9 killed", font=fetch_font(SANS_BOLD, 13), fill=(178, 34, 34)
    )


def draw_rocket(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(13, 27, 42))
    # the rocket body, its nose and its flame
    pen.polygon(
        [(left + 28, top + 4), (left + 36, top + 4), (left + 32, top + 12)],
        fill=(178, 34, 34),
    )
    pen.rectangle([left + 28, top + 12, left + 36, top + 26], fill=(236, 239, 241))
    pen.polygon(
        [(left + 28, top + 26), (left + 24, top + 32), (left + 28, top + 30)],
        fill=(120, 130, 140),
    )
    pen.polygon(
        [(left + 36, top + 26), (left + 40, top + 32), (left + 36, top + 30)],
        fill=(120, 130, 140),
    )
    pen.polygon(
        [
            (left + 32, top + 26),
            (left + 36, top + 33),
            (left + 32, top + 35),
            (left + 28, top + 33),
        ],
        fill=(255, 152, 0),
    )
    pen.text(
        (left + 48, top + 11), "nukes", font=fetch_font(SANS_BOLD, 13), fill=(255, 255, 255)
    )


def draw_letter(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(255, 248, 225))
    pen.rectangle(
        [left + 14, top + 8, left + 48, top + 28],
        fill=(255, 255, 255),
        outline=(120, 130, 140),
        width=1,
    )
    pen.line(
        [(left + 14, top + 8), (left + 31, top + 19), (left + 48, top + 8)],
        fill=(120, 130, 140),
        width=1,
    )
    pen.text(
        (left + 56, top + 10), "100,000", font=fetch_font(SANS_BOLD, 14), fill=(178, 34, 34)
    )
    pen.text(
        (left + 56, top + 24),
        "letters",
        font=fetch_font(SANS_PLAIN, 9),
        fill=(110, 110, 105),
    )


def draw_tariff(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(227, 242, 253))
    pen.text(
        (left + 12, top + 6), "17%", font=fetch_font(SANS_BOLD, 20), fill=(178, 34, 34)
    )
    pen.text(
        (left + 66, top + 11),
        "25% if no deal",
        font=fetch_font(SANS_PLAIN, 10),
        fill=(26, 26, 26),
    )


def draw_pact(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(232, 245, 233))
    pen.ellipse(
        [left + 14, top + 8, left + 38, top + 30], outline=(21, 101, 192), width=3
    )
    pen.ellipse(
        [left + 28, top + 8, left + 52, top + 30], outline=(46, 125, 50), width=3
    )
    pen.text(
        (left + 60, top + 10), "48 seats", font=fetch_font(SANS_BOLD, 13), fill=(27, 94, 32)
    )


def draw_memorial(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(31, 58, 95))
    # the candle flame
    pen.polygon(
        [
            (left + 28, top + 4),
            (left + 34, top + 12),
            (left + 28, top + 18),
            (left + 22, top + 12),
        ],
        fill=(255, 235, 59),
    )
    pen.rectangle([left + 24, top + 18, left + 32, top + 32], fill=(236, 239, 241))
    pen.text(
        (left + 42, top + 10), "166", font=fetch_font(SANS_BOLD, 15), fill=(255, 255, 255)
    )
    pen.text(
        (left + 42, top + 25), "dead", font=fetch_font(SANS_PLAIN, 9), fill=(255, 255, 255)
    )


def draw_debate(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(13, 27, 42))
    # a TV screen with four podiums, one per candidate
    pen.rectangle(
        [left + 12, top + 6, left + 64, top + 30],
        fill=(21, 101, 192),
        outline=(255, 255, 255),
        width=1,
    )
    for dx in (20, 32, 44, 56):
        pen.ellipse(
            [left + dx - 3, top + 22, left + dx + 3, top + 28], fill=(255, 235, 59)
        )
    pen.text(
        (left + 72, top + 10), "22:00", font=fetch_font(SANS_BOLD, 15), fill=(255, 255, 255)
    )
    pen.text(
        (left + 72, top + 25),
        "4-way",
        font=fetch_font(SANS_PLAIN, 9),
        fill=(255, 235, 59),
    )


def draw_ballot(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(227, 242, 253))
    pen.rectangle([left + 16, top + 12, left + 48, top + 32], fill=(21, 101, 192))
    pen.line(
        [(left + 24, top + 12), (left + 40, top + 12)], fill=(255, 255, 255), width=2
    )
    pen.rectangle(
        [left + 26, top + 4, left + 38, top + 12],
        fill=(255, 255, 255),
        outline=(21, 101, 192),
        width=1,
    )
    pen.text(
        (left + 56, top + 10), "Sun 29", font=fetch_font(SANS_BOLD, 14), fill=(13, 71, 161)
    )


def draw_speech(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(255, 248, 225))
    pen.rounded_rectangle(
        [left + 12, top + 6, left + 52, top + 26],
        radius=4,
        fill=(255, 255, 255),
        outline=(120, 130, 140),
        width=1,
    )
    pen.polygon(
        [(left + 20, top + 26), (left + 26, top + 26), (left + 20, top + 33)],
        fill=(255, 255, 255),
    )
    pen.text(
        (left + 18, top + 11), "…", font=fetch_font(SANS_BOLD, 12), fill=(26, 26, 26)
    )
    pen.text(
        (left + 60, top + 10), "spiral", font=fetch_font(SANS_BOLD, 13), fill=(178, 34, 34)
    )


def draw_scales(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(239, 235, 233))
    pen.line([(left + 14, top + 8), (left + 50, top + 8)], fill=(93, 64, 55), width=2)
    pen.line([(left + 32, top + 8), (left + 32, top + 30)], fill=(93, 64, 55), width=2)
    pen.line([(left + 14, top + 8), (left + 14, top + 20)], fill=(93, 64, 55), width=1)
    pen.line([(left + 50, top + 8), (left + 50, top + 20)], fill=(93, 64, 55), width=1)
    pen.pieslice([left + 8, top + 20, left + 20, top + 28], 0, 180, fill=(121, 85, 72))
    pen.pieslice([left + 44, top + 20, left + 56, top + 28], 0, 180, fill=(121, 85, 72))
    pen.text(
        (left + 62, top + 11), "ICJ", font=fetch_font(SANS_BOLD, 13), fill=(26, 26, 26)
    )


def draw_bank(pen, left, top, wide, tall):
    pen.rectangle([left, top, left + wide, top + tall], fill=(227, 242, 253))
    pen.polygon(
        [(left + 14, top + 6), (left + 50, top + 6), (left + 32, top + 16)],
        fill=(21, 101, 192),
    )
    for col in (20, 28, 36, 44):
        pen.rectangle(
            [left + col - 2, top + 16, left + col + 2, top + 30], fill=(21, 101, 192)
        )
    pen.rectangle([left + 12, top + 30, left + 52, top + 34], fill=(21, 101, 192))
    pen.text(
        (left + 60, top + 10), "104", font=fetch_font(SANS_BOLD, 15), fill=(178, 34, 34)
    )
    pen.text(
        (left + 60, top + 25),
        "offices",
        font=fetch_font(SANS_PLAIN, 9),
        fill=(110, 110, 105),
    )


SCENE_PAINT = {
    "strike": draw_strike,
    "summit": draw_summit,
    "rebound": draw_market_chart,
    "blast9": draw_blast,
    "rocket": draw_rocket,
    "letter": draw_letter,
    "tariff17": draw_tariff,
    "pact": draw_pact,
    "memorial": draw_memorial,
    "ballot": draw_ballot,
    "debate": draw_debate,
    "speech": draw_speech,
    "scales": draw_scales,
    "bank": draw_bank,
}

# ================ dotted world map ================
# Land as rectangles on a 44 x 22 cell grid (col, row, col, row, inclusive).
LAND_BLOCKS = [
    (1, 1, 13, 2),
    (2, 2, 13, 4),
    (2, 5, 12, 7),
    (4, 8, 7, 10),
    (5, 10, 6, 11),
    (
        14, 0, 17, 2,
    ),
    (11, 11, 16, 12),
    (12, 13, 16, 15),
    (12, 16, 14, 19),
    (13, 20, 13, 21),
    (20, 1, 22, 3),
    (19, 3, 24, 5),
    (19, 6, 23, 6),
    (19, 7, 26, 9),
    (20, 10, 25, 13),
    (21, 14, 24, 16),
    (26, 14, 26, 15),
    (
        25, 6, 28, 8,
    ),
    (23, 1, 43, 3),
    (27, 4, 35, 6),
    (33, 5, 40, 8),
    (30, 7, 33, 10),
    (36, 8, 39, 11),
    (35, 12, 42, 13),
    (41, 4, 42, 7),
    (35, 14, 39, 16),
    (38, 17, 38, 17),
    (42, 17, 43, 18),
]


def paint_map(pen, left, top, wide, tall):
    pen.rectangle(
        [left, top, left + wide, top + tall], fill=(227, 238, 245), outline=RULE_TONE, width=1
    )
    ncols, nrows = 44, 22
    cell_w, cell_h = wide / ncols, tall / nrows
    cells = set()
    for c0, r0, c1, r1 in LAND_BLOCKS:
        for col_i in range(c0, c1 + 1):
            for row_i in range(r0, r1 + 1):
                cells.add((col_i, row_i))
    for col_i, row_i in cells:
        px = left + (col_i + 0.5) * cell_w
        py = top + (row_i + 0.5) * cell_h
        pen.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(176, 164, 140))
    for num, (fx, fy) in sorted(MAP_PINS.items()):
        qx = left + fx * wide
        qy = top + fy * tall
        pen.ellipse(
            [qx - 9, qy - 9, qx + 9, qy + 9],
            fill=(178, 34, 34),
            outline=(255, 255, 255),
            width=1,
        )
        face = fetch_font(SANS_BOLD, 10)
        span = pen.textlength(str(num), font=face)
        pen.text((qx - span / 2, qy - 7), str(num), font=face, fill=(255, 255, 255))
    pen.text(
        (left + 4, top + tall - 14),
        "Pins are schematic — numbered as in the stories above.",
        font=fetch_font(SANS_ITALIC, 8),
        fill=GREY_TONE,
    )


# ================ page layout ================

def assemble():
    sheet = _Canvas.new("RGB", (SHEET_W, SHEET_H), PAPER_TONE)
    pen = _Pen.Draw(sheet)
    left, right = MARGIN, SHEET_W - MARGIN
    span = right - left

    # counts, worked out from the data (never hard-coded)
    total_stories = len(TOP_STORIES) + len(GRID_STORIES) + len(ALSO_STORIES)
    region_tally = _Tally()
    for story in TOP_STORIES + GRID_STORIES:
        region_tally[story["region"]] += 1
    for entry in ALSO_STORIES:
        region_tally[entry[2]] += 1
    region_count = sum(1 for v in region_tally.values() if v > 0)
    field_tally = _Tally()
    for story in TOP_STORIES + GRID_STORIES:
        field_tally[story["field"]] += 1
    for entry in ALSO_STORIES:
        field_tally[entry[3]] += 1
    field_count = len(field_tally)

    # **** masthead ****
    mast_face = fetch_font(SANS_BOLD, 13)
    pen.text((left, 10), "THE WORLD IN ONE DAY", font=mast_face, fill=INK_TONE)
    summary = (
        f"{total_stories} STORIES  ·  {region_count} REGIONS  ·  {field_count} FIELDS"
    )
    pen.text(
        (right - pen.textlength(summary, font=mast_face), 10),
        summary,
        font=mast_face,
        fill=INK_TONE,
    )
    pen.line([(left, 30), (right, 30)], fill=INK_TONE, width=2)

    # **** date title and lead strap ****
    pen.text(
        (left, 36),
        "Thursday 26 November 2026",
        font=fetch_font(SERIF_BOLD, 46),
        fill=INK_TONE,
    )
    strap_face = fetch_font(SANS_BOLD, 13)
    strap = (
        "Russia hits Kyiv with ballistic missiles  ·  EU leaders deadlocked over "
        "€1.6tn budget  ·  Asian stocks rebound as Korea hikes rates"
    )
    pen.text((left, 86), strap, font=strap_face, fill=RED_TONE)
    pen.line([(left, 104), (right, 104)], fill=RULE_TONE, width=1)

    # **** region chips: only regions with stories ****
    chip_order = [
        "N. AMERICA",
        "LATIN AMERICA",
        "EUROPE",
        "MIDDLE EAST",
        "N. AFRICA",
        "SUB-SAHARAN AFRICA",
        "SOUTH ASIA",
        "EAST & SE ASIA",
        "OCEANIA",
        "GLOBAL",
    ]
    chip_face = fetch_font(SANS_BOLD, 10)
    chips = [
        (name, f"{name} {region_tally[name]}")
        for name in chip_order
        if region_tally[name] > 0
    ]
    widths = [pen.textlength(label, font=chip_face) + 14 for _, label in chips]
    span_total = sum(widths) + 4 * (len(chips) - 1)
    if span_total > span:
        chip_face = fetch_font(SANS_BOLD, 9)
        widths = [pen.textlength(label, font=chip_face) + 12 for _, label in chips]
        span_total = sum(widths) + 4 * (len(chips) - 1)
    chip_x = left + (span - span_total) / 2
    for (name, label), wide in zip(chips, widths):
        pen.rounded_rectangle(
            [chip_x, 110, chip_x + wide, 110 + 21], radius=3, fill=REGION_PAINT[name]
        )
        pen.text(
            (chip_x + (wide - pen.textlength(label, font=chip_face)) / 2, 115),
            label,
            font=chip_face,
            fill=(255, 255, 255),
        )
        chip_x += wide + 4

    # **** fields on two lines, most-covered first ****
    field_face = fetch_font(SANS_PLAIN, 10)
    field_bold = fetch_font(SANS_BOLD, 10)
    ranked = sorted(field_tally.items(), key=lambda pair: (-pair[1], pair[0]))
    names = [key.title() for key, _ in ranked]
    split = (len(names) + 1) // 2
    top_row, bot_row = names[:split], names[split:]

    def field_line(ns):
        return "  ·  ".join(f"{name} {field_tally[name.upper()]}" for name in ns)

    pen.text((left, 140), f"{field_count} FIELDS —", font=field_bold, fill=INK_TONE)
    lx = left + pen.textlength(f"{field_count} FIELDS —  ", font=field_bold)
    pen.text((lx, 140), field_line(top_row), font=field_face, fill=INK_TONE)
    pen.text((lx, 156), field_line(bot_row), font=field_face, fill=INK_TONE)

    # **** the day in numbers ****
    strip_y, strip_h = 172, 42
    pen.rectangle(
        [left, strip_y, right, strip_y + strip_h],
        fill=(255, 255, 255),
        outline=RULE_TONE,
        width=1,
    )
    cell = span / len(DAY_NUMBERS)
    for pos, (big, note) in enumerate(DAY_NUMBERS):
        cell_x = left + pos * cell
        if pos:
            pen.line(
                [(cell_x, strip_y + 6), (cell_x, strip_y + strip_h - 6)],
                fill=RULE_TONE,
                width=1,
            )
        pen.text(
            (cell_x + 6, strip_y + 3),
            big,
            font=fetch_font(SANS_BOLD, 18),
            fill=RED_TONE,
        )
        line_y = strip_y + 24
        for line in wrap_text(pen, note, fetch_font(SANS_PLAIN, 8), cell - 12)[:2]:
            pen.text(
                (cell_x + 6, line_y), line, font=fetch_font(SANS_PLAIN, 8), fill=GREY_TONE
            )
            line_y += 8.5

    # **** timeline band ****
    band_y, band_h = 220, 38
    pen.rectangle([left, band_y, right, band_y + band_h], fill=NAVY_TONE)
    tl_bold = fetch_font(SANS_BOLD, 10)
    tl_face = fetch_font(SANS_PLAIN, 10)
    pen.text((left + 8, band_y + 5), "TIMELINE", font=tl_bold, fill=(255, 235, 59))
    pen.text(
        (left + 8, band_y + 21),
        "ALL TIMES UTC",
        font=fetch_font(SANS_BOLD, 8),
        fill=(255, 255, 255),
    )
    tl_x = left + 86
    row1, row2 = DAY_TIMELINE[:5], DAY_TIMELINE[5:]

    def paint_tl_row(items, ypos):
        cursor = tl_x
        for pos, (tm, ev) in enumerate(items):
            if pos:
                pen.text((cursor, ypos), "·", font=tl_face, fill=(255, 255, 255))
                cursor += pen.textlength("·  ", font=tl_face)
            pen.text((cursor, ypos), tm, font=tl_bold, fill=(255, 235, 59))
            cursor += pen.textlength(tm + " ", font=tl_bold)
            pen.text((cursor, ypos), ev, font=tl_face, fill=(255, 255, 255))
            cursor += pen.textlength(ev + "  ", font=tl_face)

    paint_tl_row(row1, band_y + 5)
    paint_tl_row(row2, band_y + 21)

    # **** leads ****
    leads_y, leads_h = 264, 242
    lead_w = int((span - 24) / 3)
    for pos, story in enumerate(TOP_STORIES):
        lx = left + pos * (lead_w + 12)
        paint_into(sheet, SCENE_PAINT[story["scene"]], lx, leads_y, lead_w, 64)
        kick_y = leads_y + 72
        kick = f"{story['n']} · {story['place']} — {story['field']}"
        pen.text(
            (lx, kick_y),
            kick,
            font=fetch_font(SANS_BOLD, 10),
            fill=REGION_PAINT[story["region"]],
        )
        draw_badge(pen, lx + lead_w - 62, kick_y - 1, story["badge"], size=9)
        head_y = kick_y + 17
        for ln in wrap_text(pen, story["headline"], fetch_font(SERIF_BOLD, 16), lead_w)[:2]:
            pen.text((lx, head_y), ln, font=fetch_font(SERIF_BOLD, 16), fill=INK_TONE)
            head_y += 19
        body_y = head_y + 4
        for ln in wrap_text(pen, story["body"], fetch_font(SANS_PLAIN, 9.5), lead_w)[:6]:
            pen.text((lx, body_y), ln, font=fetch_font(SANS_PLAIN, 9.5), fill=(51, 51, 51))
            body_y += 11.5
        why_y = body_y + 4
        pen.text((lx, why_y), "WHY IT MATTERS", font=fetch_font(SANS_BOLD, 8), fill=RED_TONE)
        for ln in wrap_text(pen, story["why"], fetch_font(SANS_ITALIC, 9), lead_w)[:1]:
            pen.text((lx, why_y + 11), ln, font=fetch_font(SANS_ITALIC, 9), fill=(51, 51, 51))
        pen.text(
            (lx, leads_y + leads_h - 14),
            f"Source: {story['source']}",
            font=fetch_font(SANS_PLAIN, 8),
            fill=GREY_TONE,
        )
        pen.line(
            [(lx, leads_y + leads_h - 2), (lx + lead_w, leads_y + leads_h - 2)],
            fill=RULE_TONE,
            width=1,
        )

    # **** grid of ten ****
    grid_top, grid_tall = 512, 232
    card_w = int((span - 32) / 5)
    card_h = (grid_tall - 8) / 2
    for pos, story in enumerate(GRID_STORIES):
        row, col = divmod(pos, 5)
        gx = left + col * (card_w + 8)
        gy = grid_top + row * (card_h + 8)
        paint_into(sheet, SCENE_PAINT[story["scene"]], gx, gy, card_w, 36)
        kick_y = gy + 39
        kick = f"{story['n']} · {story['place']} — {story['field']}"
        pen.text(
            (gx, kick_y),
            kick,
            font=fetch_font(SANS_BOLD, 9),
            fill=REGION_PAINT[story["region"]],
        )
        draw_badge(pen, gx + card_w - 58, kick_y - 1, story["badge"], size=8)
        head_y = kick_y + 13
        for ln in wrap_text(pen, story["headline"], fetch_font(SERIF_BOLD, 12), card_w)[:2]:
            pen.text((gx, head_y), ln, font=fetch_font(SERIF_BOLD, 12), fill=INK_TONE)
            head_y += 13
        body_y = head_y + 2
        for ln in wrap_text(pen, story["body"], fetch_font(SANS_PLAIN, 9), card_w)[:2]:
            pen.text((gx, body_y), ln, font=fetch_font(SANS_PLAIN, 9), fill=(51, 51, 51))
            body_y += 10.5
        pen.text(
            (gx, gy + card_h - 10),
            story["source"],
            font=fetch_font(SANS_PLAIN, 8),
            fill=GREY_TONE,
        )

    # **** map plus also-list ****
    section_y = 752
    pen.text(
        (left, section_y),
        "THE MAP — WHERE IT HAPPENED",
        font=fetch_font(SANS_BOLD, 11),
        fill=INK_TONE,
    )
    ax = left + 312
    pen.text(
        (ax, section_y),
        f"ALSO ON THURSDAY 26 NOVEMBER — {len(ALSO_STORIES)} MORE STORIES",
        font=fetch_font(SANS_BOLD, 11),
        fill=INK_TONE,
    )
    pen.line(
        [(left, section_y + 16), (right, section_y + 16)], fill=INK_TONE, width=1
    )
    paint_map(pen, left, section_y + 22, 300, 184)
    # also list: two columns, one line per story, badge pill at the far right
    column_w = 333
    cols_x = [ax, ax + column_w + 10]
    half_also = (len(ALSO_STORIES) + 1) // 2
    for ci, chunk in enumerate([ALSO_STORIES[:half_also], ALSO_STORIES[half_also:]]):
        col_x = cols_x[ci]
        row_y = section_y + 22
        for (num, place, region, field, badge_key, head, _body) in chunk:
            plain = fetch_font(SANS_PLAIN, 8.5)
            bold = fetch_font(SANS_BOLD, 8.5)
            label, _, _ = BADGE_STYLE[badge_key]
            pill = fetch_font(SANS_BOLD, 7)
            bw = int(pen.textlength(label, font=pill)) + 8
            max_tw = column_w - bw - 6
            prefix = f"{num} · {place} — "
            pw = pen.textlength(prefix, font=bold)
            title = head
            while pw + pen.textlength(title, font=plain) > max_tw and len(title) > 12:
                title = title[:-2] + "…"
            pen.text((col_x, row_y), prefix, font=bold, fill=REGION_PAINT[region])
            pen.text((col_x + pw, row_y), title, font=plain, fill=INK_TONE)
            draw_badge(pen, col_x + column_w - bw, row_y, badge_key, size=7)
            row_y += 9.5
    # **** date check ****
    check_y, check_h = 962, 34
    pen.rectangle(
        [left, check_y, right, check_y + check_h],
        fill=(253, 231, 227),
        outline=RED_TONE,
        width=2,
    )
    line_y = check_y + 4
    for ln in wrap_text(pen, DATE_CHECK_BOX, fetch_font(SANS_BOLD, 9.5), span - 16)[:2]:
        pen.text(
            (left + 8, line_y), ln, font=fetch_font(SANS_BOLD, 9.5), fill=(122, 20, 20)
        )
        line_y += 12
    # **** footer: legend and sources ****
    fx = left
    foot_y = 1004
    pen.text((fx, foot_y), "STATUS:", font=fetch_font(SANS_BOLD, 8), fill=INK_TONE)
    fx += pen.textlength("STATUS:  ", font=fetch_font(SANS_BOLD, 8))
    for badge_key, meaning in [
        ("OFFICIAL", "official announcement"), ("REPORTED", "reported by news outlets"),
        ("CLAIM", "one side’s account, unverified"),
    ]:
        wide = draw_badge(pen, fx, foot_y - 1, badge_key, size=7)
        fx += wide + 4
        pen.text((fx, foot_y), meaning, font=fetch_font(SANS_PLAIN, 8), fill=GREY_TONE)
        fx += pen.textlength(meaning + "   ·   ", font=fetch_font(SANS_PLAIN, 8))
    sources = (
        "Sources: Reuters · AP · AFP · ANI · BBC · Sky News · Yonhap · NBC · France 24 · "
        "KCNA · Bangladesh Bank · The Business Standard · FT · Al Jazeera — Every drawing "
        "on this page is original artwork made for this edition."
    )
    pen.text(
        (left, foot_y + 10), sources, font=fetch_font(SANS_PLAIN, 8), fill=GREY_TONE
    )
    return sheet, pen


def _main():
    target = _env.get("ENTRY_PNG", "entry.png")
    page, _ = assemble()
    page.save(target, format="PNG", optimize=True)
    print("saved", target, page.size)


if __name__ == '__main__':
    _main()
