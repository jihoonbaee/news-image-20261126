# Painter for news-image-20261126 v3. Draws a 1024x1024 newspaper
# front page for Thursday 26 November 2026: masthead, three leads, a
# grid of ten, a polygon world map, an also-list, and a date check that
# audits earlier news in two columns. Every picture and every line of
# copy on the page is drawn for this edition only.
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
    DATE_CHECK_ITEMS,
    REGION_PAINT,
    BADGE_STYLE,
    MAP_PLACES,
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


def badge_width(pen, key, size=9):
    """Pixel width of a badge pill, so it can be right-aligned exactly."""
    word, _back, _fore = BADGE_STYLE[key]
    face = fetch_font(SANS_BOLD, size)
    return int(pen.textlength(word, font=face)) + 8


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

def draw_storm(pen, left, top, wide, tall):
    """Nor'easter over New York: storm sky, driving rain, a grounded balloon."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(44, 62, 80))
    # low cloud banks across the top
    for cx, cy, rx, ry in [(60, 12, 70, 10), (180, 8, 80, 11), (280, 14, 60, 9)]:
        pen.ellipse([left + cx - rx, top + cy - ry, left + cx + rx, top + cy + ry], fill=(66, 84, 100))
    # driving rain, slanted by the wind
    dice = _Seeded(1126)
    for _drop in range(26):
        rx = left + dice.randint(6, wide - 6)
        ry = top + dice.randint(18, tall - 8)
        pen.line([(rx, ry), (rx - 5, ry + 9)], fill=(176, 196, 222), width=1)
    # the balloon, grounded and sagging, tether lines hanging loose
    pen.ellipse([left + 96, top + 14, left + 196, top + 52], fill=(255, 235, 59))
    pen.ellipse([left + 112, top + 20, left + 150, top + 34], fill=(255, 241, 118))
    pen.line([(left + 120, top + 52), (left + 108, top + tall - 4)], fill=(236, 239, 241), width=1)
    pen.line([(left + 170, top + 52), (left + 182, top + tall - 4)], fill=(236, 239, 241), width=1)
    pen.text(
        (left + 12, top + 40),
        "100th",
        font=fetch_font(SANS_BOLD, 15),
        fill=(255, 255, 255),
    )
    # the "60 MPH" tag, top right
    label = "60 MPH"
    face = fetch_font(SANS_BOLD, 12)
    span = pen.textlength(label, font=face)
    pen.rounded_rectangle(
        [left + wide - span - 18, top + 6, left + wide - 8, top + 28],
        radius=3,
        fill=(178, 34, 34),
    )
    pen.text((left + wide - span - 13, top + 10), label, font=face, fill=(255, 255, 255))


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


def draw_refinery(pen, left, top, wide, tall):
    """Bangchak refinery at dusk: two towers, a flare, seven hurt."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(255, 243, 224))
    # two distillation towers and a pipe run
    pen.rectangle([left + 14, top + 10, left + 24, top + 34], fill=(93, 64, 55))
    pen.rectangle([left + 28, top + 16, left + 38, top + 34], fill=(121, 85, 72))
    pen.line([(left + 14, top + 30), (left + 52, top + 30)], fill=(93, 64, 55), width=2)
    # flare bursting from the shorter tower
    pen.polygon(
        burst_points(left + 46, top + 12, 10, 4), fill=(255, 152, 0)
    )
    pen.ellipse(
        [left + 42, top + 8, left + 50, top + 16], fill=(255, 235, 59)
    )
    pen.text(
        (left + 62, top + 10), "7 hurt", font=fetch_font(SANS_BOLD, 13), fill=(178, 34, 34)
    )
    pen.text(
        (left + 62, top + 24),
        "4 critical",
        font=fetch_font(SANS_PLAIN, 9),
        fill=(110, 110, 105),
    )


def draw_chess(pen, left, top, wide, tall):
    """World title, Game 3: a small board, level at 1.5–1.5."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(255, 248, 225))
    # four-by-four board, dark and light squares
    for row in range(4):
        for col in range(4):
            tone = (255, 255, 255) if (row + col) % 2 == 0 else (93, 64, 55)
            pen.rectangle(
                [left + 12 + col * 8, top + 2 + row * 8,
                 left + 20 + col * 8, top + 10 + row * 8],
                fill=tone,
                outline=(120, 130, 140),
                width=1,
            )
    # two pieces left standing on the board
    pen.ellipse([left + 14, top + 4, left + 20, top + 10], fill=(26, 26, 26))
    pen.ellipse(
        [left + 30, top + 20, left + 36, top + 26],
        fill=(255, 255, 255),
        outline=(26, 26, 26),
        width=1,
    )
    pen.text(
        (left + 52, top + 10), "1.5–1.5", font=fetch_font(SANS_BOLD, 13), fill=(26, 26, 26)
    )
    pen.text(
        (left + 52, top + 24),
        "Game 3 drawn",
        font=fetch_font(SANS_PLAIN, 9),
        fill=(110, 110, 105),
    )


def draw_drone(pen, left, top, wide, tall):
    """A quadcopter over Kuwait: four rotors, two dead."""
    pen.rectangle([left, top, left + wide, top + tall], fill=(227, 242, 253))
    # arms and spinning rotors
    pen.line([(left + 18, top + 12), (left + 42, top + 26)], fill=(38, 50, 56), width=2)
    pen.line([(left + 42, top + 12), (left + 18, top + 26)], fill=(38, 50, 56), width=2)
    for rx, ry in [(18, 12), (42, 12), (18, 26), (42, 26)]:
        pen.line([(left + rx - 6, top + ry), (left + rx + 6, top + ry)], fill=(120, 130, 140), width=2)
    pen.ellipse([left + 25, top + 14, left + 35, top + 24], fill=(38, 50, 56))
    pen.text(
        (left + 54, top + 10), "2 killed", font=fetch_font(SANS_BOLD, 13), fill=(178, 34, 34)
    )
    pen.text(
        (left + 54, top + 24),
        "Iran blamed",
        font=fetch_font(SANS_PLAIN, 9),
        fill=(110, 110, 105),
    )


SCENE_PAINT = {
    "storm": draw_storm,
    "strike": draw_strike,
    "summit": draw_summit,
    "blast9": draw_blast,
    "rocket": draw_rocket,
    "letter": draw_letter,
    "tariff17": draw_tariff,
    "memorial": draw_memorial,
    "debate": draw_debate,
    "scales": draw_scales,
    "refinery": draw_refinery,
    "chess": draw_chess,
    "drone": draw_drone,
}

# ================ world map: real continents, lon/lat projected ================
# Coarse coast outlines, each a list of (longitude, latitude) corners.
LAND_POLYGONS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-81, 25), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
     (-125, 48), (-135, 58), (-155, 58), (-165, 60)],
    # South America
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-50, -30), (-60, -35), (-70, -40), (-73, -50), (-70, -55), (-75, -45),
     (-80, -30), (-81, -15), (-80, -5)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
     (35, 28), (40, 15), (43, 11), (48, 11), (51, 10), (44, 0),
     (40, -10), (35, -18), (32, -28), (26, -34), (19, -35), (15, -27),
     (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62),
     (32, 70), (40, 68), (50, 69), (60, 69), (70, 73), (80, 73),
     (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (160, 70), (170, 67), (178, 65), (170, 60), (162, 58),
     (158, 52), (150, 59), (142, 55), (140, 50), (135, 43), (130, 42),
     (127, 40), (122, 38), (120, 32), (115, 23), (110, 20), (108, 18),
     (105, 10), (100, 8), (98, 12), (95, 16), (92, 21), (89, 22),
     (86, 20), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23),
     (66, 25), (61, 25), (58, 26), (56, 27), (52, 28), (50, 29),
     (48, 30), (44, 29), (40, 30), (36, 36), (30, 36), (26, 38),
     (23, 36), (19, 40), (15, 44), (12, 44), (8, 44), (3, 43),
     (0, 39), (-2, 37), (-6, 36)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    # Greenland
    [(-45, 60), (-40, 64), (-30, 68), (-20, 70), (-25, 76), (-40, 76),
     (-55, 75), (-58, 70), (-53, 64), (-48, 60)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
     (141, 41), (142, 44), (143, 42), (141, 39), (139, 35), (136, 33),
     (131, 32)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (44, -25), (43, -21)],
    # Indonesia and the western Pacific islands
    [(95, 5), (98, 3), (100, -2), (104, -4), (106, -6), (110, -7),
     (114, -8), (118, -9), (120, -10), (122, -8), (125, -9), (128, -7),
     (130, -4), (132, -2), (135, -3), (138, -4), (140, -8), (141, -8),
     (138, -7), (135, -5), (132, -3), (128, 0), (125, 2), (122, 1),
     (118, 0), (115, 2), (112, 3), (108, 2), (105, 0), (102, 2), (98, 5)],
    # New Zealand
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (175, -40),
     (172, -43), (168, -46)],
]

# equirectangular projection window for the map box
LON_WEST, LON_EAST = -170, 190
LAT_NORTH, LAT_SOUTH = 80, -56


def project(lon, lat, left, top, wide, tall):
    """Turn lon/lat into a point inside the map box."""
    fx = (lon - LON_WEST) / (LON_EAST - LON_WEST)
    fy = (LAT_NORTH - lat) / (LAT_NORTH - LAT_SOUTH)
    return left + fx * wide, top + fy * tall


def paint_map(pen, left, top, wide, tall):
    pen.rectangle(
        [left, top, left + wide, top + tall], fill=(227, 238, 245), outline=RULE_TONE, width=1
    )
    for polygon in LAND_POLYGONS:
        pts = [project(lon, lat, left, top, wide, tall) for lon, lat in polygon]
        pen.polygon(pts, fill=(198, 188, 168), outline=(160, 150, 130))
    for num, (lon, lat, dx, dy) in sorted(MAP_PLACES.items()):
        qx, qy = project(lon, lat, left, top, wide, tall)
        qx += dx
        qy += dy
        pen.ellipse(
            [qx - 9, qy - 9, qx + 9, qy + 9],
            fill=(178, 34, 34),
            outline=(255, 255, 255),
            width=1,
        )
        face = fetch_font(SANS_BOLD, 10)
        span = pen.textlength(str(num), font=face)
        pen.text((qx - span / 2, qy - 7), str(num), font=face, fill=(255, 255, 255))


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
        "Storm grounds Macy's parade on Thanksgiving  ·  Russia hits Kyiv "
        "with ballistic missiles  ·  EU leaders split over €1.6tn budget"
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
    leads_y, leads_h = 264, 236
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
        draw_badge(
            pen, lx + lead_w - badge_width(pen, story["badge"], size=9),
            kick_y - 1, story["badge"], size=9,
        )
        head_y = kick_y + 17
        for ln in wrap_text(pen, story["headline"], fetch_font(SERIF_BOLD, 16), lead_w)[:2]:
            pen.text((lx, head_y), ln, font=fetch_font(SERIF_BOLD, 16), fill=INK_TONE)
            head_y += 19
        body_y = head_y + 4
        for ln in wrap_text(pen, story["body"], fetch_font(SANS_PLAIN, 9.5), lead_w)[:5]:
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
    grid_top, grid_tall = 506, 232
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
            font=fetch_font(SANS_BOLD, 8),
            fill=REGION_PAINT[story["region"]],
        )
        draw_badge(
            pen, gx + card_w - badge_width(pen, story["badge"], size=8),
            kick_y - 1, story["badge"], size=8,
        )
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
    section_y = 744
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
    paint_map(pen, left, section_y + 22, 300, 160)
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
    # **** date check: two-column audit list ****
    check_y, check_h = 930, 72
    pen.rectangle(
        [left, check_y, right, check_y + check_h],
        fill=(253, 231, 227),
        outline=RED_TONE,
        width=2,
    )
    check_head = fetch_font(SANS_BOLD, 10)
    pen.text(
        (left + 8, check_y + 3),
        "DATE CHECK — LEFT OUT AS EARLIER NEWS:",
        font=check_head,
        fill=(122, 20, 20),
    )
    note_face = fetch_font(SANS_BOLD, 8)
    note = "×  =  NOT 26 NOVEMBER"
    pen.text(
        (right - 8 - pen.textlength(note, font=note_face), check_y + 4),
        note,
        font=note_face,
        fill=(122, 20, 20),
    )
    cross_face = fetch_font(SANS_BOLD, 9)
    item_face = fetch_font(SANS_BOLD, 8.5)
    half_check = (len(DATE_CHECK_ITEMS) + 1) // 2
    col_xs = [left + 8, left + 8 + 490]
    for ci, chunk in enumerate([DATE_CHECK_ITEMS[:half_check], DATE_CHECK_ITEMS[half_check:]]):
        col_x = col_xs[ci]
        row_y = check_y + 17
        for item in chunk:
            pen.text((col_x, row_y), "×", font=cross_face, fill=(178, 34, 34))
            pen.text(
                (col_x + 13, row_y), item, font=item_face, fill=(122, 20, 20)
            )
            row_y += 9.5
    # **** footer: legend and sources ****
    fx = left
    foot_y = 1006
    pen.text((fx, foot_y), "STATUS:", font=fetch_font(SANS_BOLD, 8), fill=INK_TONE)
    fx += pen.textlength("STATUS:  ", font=fetch_font(SANS_BOLD, 8))
    for badge_key, meaning in [
        ("OFFICIAL", "official"), ("CONFIRMED", "confirmed"),
        ("REPORTED", "reported"), ("CLAIM", "unverified claim"),
        ("SCHEDULED", "later today"),
    ]:
        wide = draw_badge(pen, fx, foot_y - 1, badge_key, size=7)
        fx += wide + 4
        pen.text((fx, foot_y), meaning, font=fetch_font(SANS_PLAIN, 8), fill=GREY_TONE)
        fx += pen.textlength(meaning + "   ·   ", font=fetch_font(SANS_PLAIN, 8))
    sources = (
        "Sources: Reuters · AP · AFP · ANI · BBC · Sky News · Yonhap · NBC · KCNA · "
        "ONS · NWS · FlightAware — Every drawing on this page is original artwork "
        "made for this edition."
    )
    pen.text(
        (left, foot_y + 9), sources, font=fetch_font(SANS_PLAIN, 8), fill=GREY_TONE
    )
    return sheet, pen


def _main():
    target = _env.get("ENTRY_PNG", "entry.png")
    page, _ = assemble()
    page.save(target, format="PNG", optimize=True)
    print("saved", target, page.size)


if __name__ == '__main__':
    _main()
