#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Newspaper front-page layout (the drawing experiment for this round):
one hero story + five compact stories, each with a small pictogram,
so the day's news reads from the picture alone. Deterministic output:
no randomness, no time dependence.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

# ---- palette ------------------------------------------------------------
INK = (18, 24, 38)          # near-black blue
NAVY = (20, 38, 63)         # masthead
NAVY2 = (28, 52, 84)
GOLD = (198, 148, 44)
PAPER = (250, 247, 240)     # warm newsprint
CARD = (255, 255, 255)
RULE = (180, 175, 165)
GREY = (90, 92, 98)
RED = (168, 32, 32)
SEA = (36, 84, 128)
SEA_DARK = (24, 58, 92)
SKY = (214, 230, 242)


def _font(name, size):
    for p in (
        "/usr/share/fonts/truetype/dejavu/%s" % name,
        "/usr/share/fonts/truetype/liberation/%s" % name,
        "/usr/share/fonts/truetype/noto/%s" % name,
    ):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF_B = lambda s: _font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: _font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: _font("DejaVuSans.ttf", s)


def wrap(draw, text, font, width):
    """Greedy word wrap; returns list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, font, width, fill, leading=None):
    x, y = xy
    lh = leading or int(font.size * 1.28)
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, label, color=RED):
    f = SANS_B(15)
    draw.text((x, y), label, font=f, fill=color)
    return y + 22


# ---- pictograms ----------------------------------------------------------
def pic_strait(d, box):
    """Hero pictogram: Strait of Hormuz — sea, tanker, jet, burst."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=SKY)
    # sun / sky
    d.ellipse([x1 - 78, y0 + 14, x1 - 22, y0 + 70], fill=(244, 196, 96))
    # distant shore
    d.polygon([(x0, y0 + 118), (x0 + 90, y0 + 92), (x0 + 170, y0 + 118),
               (x0 + 250, y0 + 96), (x1, y0 + 118), (x1, y0 + 150),
               (x0, y0 + 150)], fill=(148, 158, 148))
    # sea
    d.rectangle([x0, y0 + 150, x1, y1], fill=SEA)
    for yy in range(y0 + 168, y1 - 8, 26):
        d.line([(x0 + 14, yy), (x1 - 14, yy)], fill=SEA_DARK, width=2)
    # tanker
    d.rectangle([x0 + 34, y0 + 196, x0 + 236, y0 + 236], fill=(32, 32, 36))
    d.rectangle([x0 + 180, y0 + 176, x0 + 216, y0 + 196], fill=(32, 32, 36))
    d.rectangle([x0 + 44, y0 + 206, x0 + 226, y0 + 214], fill=RED)
    # jet
    jx, jy = x0 + 150, y0 + 56
    d.polygon([(jx, jy), (jx + 58, jy + 10), (jx, jy + 20),
               (jx + 12, jy + 10)], fill=(40, 40, 48))
    d.polygon([(jx + 34, jy + 4), (jx + 52, jy - 12), (jx + 58, jy + 6)],
              fill=(40, 40, 48))
    # explosion burst over the strait
    bx, by = x0 + 120, y0 + 120
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        r = 34 if i % 2 == 0 else 16
        pts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
    d.polygon(pts, fill=(232, 120, 32))
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(250, 210, 90))
    # caption tag
    d.rectangle([x0, y1 - 34, x1, y1], fill=NAVY)
    d.text((x0 + 12, y1 - 27), "STRAIT OF HORMUZ", font=SANS_B(16),
           fill=(255, 255, 255))


def pic_kyiv(d, box):
    """Missile arc over a city block."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(226, 222, 214))
    # buildings
    d.rectangle([x0 + 18, y0 + 96, x0 + 88, y1], fill=(96, 100, 110))
    d.rectangle([x0 + 104, y0 + 66, x0 + 168, y1], fill=(70, 76, 90))
    d.rectangle([x0 + 184, y0 + 110, x0 + 244, y1], fill=(96, 100, 110))
    for bx in (x0 + 30, x0 + 58, x0 + 116, x0 + 144, x0 + 196, x0 + 224):
        for by in range(y0 + 108, y1 - 12, 26):
            d.rectangle([bx, by, bx + 12, by + 14], fill=(250, 220, 120))
    # missile arc + burst
    d.arc([x0 + 30, y0 - 30, x0 + 260, y0 + 150], 200, 340, fill=RED, width=4)
    d.polygon([(x0 + 196, y0 + 34), (x0 + 214, y0 + 22), (x0 + 210, y0 + 46)],
              fill=RED)
    import math
    cx, cy = x0 + 136, y0 + 44
    pts = [(cx + (30 if i % 2 == 0 else 14) * math.cos(i * math.pi / 8),
            cy + (30 if i % 2 == 0 else 14) * math.sin(i * math.pi / 8))
           for i in range(16)]
    d.polygon(pts, fill=(232, 120, 32))


def pic_asteroid(d, box):
    """Spacecraft sampling a small asteroid."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(16, 22, 40))
    for (sx, sy) in [(x0 + 22, y0 + 26), (x0 + 70, y0 + 60), (x0 + 240, y0 + 30),
                      (x0 + 200, y0 + 90), (x0 + 40, y0 + 130), (x0 + 250, y0 + 150)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    # asteroid (irregular rock)
    pts = [(x0 + 60, y0 + 150), (x0 + 90, y0 + 128), (x0 + 140, y0 + 132),
           (x0 + 168, y0 + 158), (x0 + 150, y0 + 190), (x0 + 104, y0 + 196),
           (x0 + 66, y0 + 182)]
    d.polygon(pts, fill=(150, 140, 128))
    d.polygon([(x0 + 90, y0 + 150), (x0 + 120, y0 + 146), (x0 + 132, y0 + 168),
               (x0 + 100, y0 + 172)], fill=(120, 112, 100))
    # spacecraft + arm
    d.rectangle([x0 + 190, y0 + 96, x0 + 238, y0 + 124], fill=(200, 205, 215))
    d.rectangle([x0 + 178, y0 + 100, x0 + 190, y0 + 120], fill=GOLD)
    d.line([(x0 + 190, y0 + 118), (x0 + 158, y0 + 138)], fill=(220, 220, 220), width=4)
    d.ellipse([x0 + 150, y0 + 132, x0 + 164, y0 + 146], fill=(220, 220, 220))
    d.line([(x0 + 238, y0 + 100), (x0 + 262, y0 + 92)], fill=(200, 205, 215), width=3)
    d.polygon([(x0 + 262, y0 + 92), (x0 + 276, y0 + 86), (x0 + 276, y0 + 98)],
              fill=(200, 205, 215))


def pic_mine(d, box):
    """Open-pit mine in desert hills."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 226, 200))
    d.polygon([(x0, y0 + 90), (x0 + 90, y0 + 40), (x0 + 180, y0 + 90),
               (x0 + 270, y0 + 50), (x1, y0 + 90), (x1, y1), (x0, y1)],
              fill=(176, 138, 92))
    # pit terraces
    for i, yy in enumerate(range(y0 + 110, y1 - 10, 26)):
        w = 200 - i * 26
        d.rectangle([x0 + (x1 - x0 - w) // 2, yy, x0 + (x1 - x0 + w) // 2, yy + 16],
                    fill=(120, 88, 58) if i % 2 else (146, 108, 72))
    # warning triangle
    cx, cy = x0 + 136, y0 + 52
    d.polygon([(cx, cy - 26), (cx + 26, cy + 18), (cx - 26, cy + 18)],
              fill=(232, 120, 32), outline=INK)
    d.text((cx - 4, cy - 12), "!", font=SANS_B(24), fill=INK)


def pic_podium(d, box):
    """White House silhouette behind a podium."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(226, 232, 238))
    cx = (x0 + x1) // 2
    # dome + columns
    d.pieslice([cx - 28, y0 + 22, cx + 28, y0 + 78], 180, 360, fill=(255, 255, 255))
    d.rectangle([cx - 4, y0 + 14, cx + 4, y0 + 28], fill=(255, 255, 255))
    d.rectangle([cx - 40, y0 + 76, cx + 40, y0 + 84], fill=(255, 255, 255))
    for px in (cx - 32, cx - 12, cx + 8, cx + 28):
        d.rectangle([px, y0 + 84, px + 8, y0 + 122], fill=(255, 255, 255))
    d.rectangle([cx - 44, y0 + 122, cx + 44, y0 + 130], fill=(255, 255, 255))
    d.rectangle([cx - 76, y0 + 130, cx + 76, y1], fill=(255, 255, 255))
    # flag
    d.line([(cx, y0 + 2), (cx, y0 + 16)], fill=INK, width=2)
    d.polygon([(cx, y0 + 2), (cx + 24, y0 + 7), (cx, y0 + 12)], fill=RED)
    # podium + mic
    d.polygon([(cx - 20, y0 + 138), (cx + 20, y0 + 138), (cx + 26, y1),
               (cx - 26, y1)], fill=NAVY)
    d.line([(cx, y0 + 138), (cx, y0 + 120)], fill=INK, width=3)
    d.ellipse([cx - 6, y0 + 112, cx + 6, y0 + 124], fill=INK)


def pic_ballot(d, box):
    """Ballot drum with a marble and a bell (Gambia's vote)."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(222, 236, 222))
    # drum
    d.ellipse([x0 + 78, y0 + 96, x0 + 194, y0 + 128], fill=(52, 120, 86))
    d.rectangle([x0 + 78, y0 + 112, x0 + 194, y1 - 8], fill=(52, 120, 86))
    d.ellipse([x0 + 78, y1 - 30, x0 + 194, y1 - 8], fill=(38, 92, 66))
    d.rectangle([x0 + 118, y0 + 104, x0 + 154, y0 + 114], fill=(20, 30, 26))
    # marble dropping in
    d.ellipse([x0 + 128, y0 + 66, x0 + 146, y0 + 84], fill=(220, 60, 60))
    d.ellipse([x0 + 132, y0 + 70, x0 + 138, y0 + 76], fill=(255, 150, 150))
    # bell
    d.polygon([(x0 + 214, y0 + 120), (x0 + 244, y0 + 120), (x0 + 250, y0 + 148),
               (x0 + 208, y0 + 148)], fill=GOLD)
    d.ellipse([x0 + 222, y0 + 146, x0 + 236, y0 + 156], fill=GOLD)
    # check mark
    d.line([(x0 + 36, y0 + 130), (x0 + 52, y0 + 148), (x0 + 76, y0 + 112)],
           fill=RED, width=6)


# ---- layout ----------------------------------------------------------------
def draw_card(img, d, box, tag, headline, body, pic=None, tag_color=RED,
              head_size=25, body_size=18, pic_h=80):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=CARD, outline=RULE, width=2)
    pad = 16
    y = y0 + 12
    y = kicker(d, x0 + pad, y, tag, tag_color)
    y = text_block(d, (x0 + pad, y), headline, SANS_B(head_size),
                   x1 - x0 - 2 * pad, INK)
    y += 4
    if pic is not None:
        # Pictograms are drawn at a fixed 150 px height, then scaled
        # to the card's strip height so they always fit the box.
        pw = x1 - x0 - 2 * pad
        tmp = Image.new("RGB", (pw, 150), CARD)
        pic(ImageDraw.Draw(tmp), (0, 0, pw, 150))
        img.paste(tmp.resize((pw, pic_h), Image.LANCZOS), (x0 + pad, y))
        y += pic_h + 6
    # body, clipped to the lines that fit inside the card
    bf = SANS(body_size)
    lh = int(body_size * 1.28)
    max_lines = max(0, (y1 - pad - y) // lh)
    lines = wrap(d, body, bf, x1 - x0 - 2 * pad)[:max_lines]
    if len(wrap(d, body, bf, x1 - x0 - 2 * pad)) > max_lines and lines:
        lines[-1] = lines[-1].rstrip() + " …"
    for line in lines:
        d.text((x0 + pad, y), line, font=bf, fill=(52, 54, 62))
        y += lh


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.rectangle([0, 100, W, 104], fill=GOLD)
    d.text((28, 12), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 255, 255))
    d.text((28, 70), "SATURDAY  5  DECEMBER  2026", font=SANS_B(21), fill=(214, 196, 140))
    tag = "SIX STORIES · ONE PICTURE"
    d.text((W - 28 - d.textlength(tag, font=SANS_B(18)), 74), tag,
           font=SANS_B(18), fill=(200, 208, 220))

    # ---- hero ------------------------------------------------------------
    hx0, hy0, hx1, hy1 = 28, 116, 996, 472
    d.rectangle([hx0, hy0, hx1, hy1], fill=CARD, outline=RULE, width=2)
    tx = hx0 + 18
    y = hy0 + 14
    y = kicker(d, tx, y, "MIDDLE EAST  ·  TOP STORY")
    y = text_block(d, (tx, y), "FLASHPOINT IN THE GULF", SANS_B(44),
                   560, INK, leading=48)
    y += 8
    y = text_block(d, (tx, y),
                   "A U.S. F-16 goes down near the Strait of "
                   "Hormuz and its pilot is rescued by a drone "
                   "boat. Iran says another U.S. jet shot it "
                   "down. Saudi Arabia vows a military response "
                   "to Houthi attacks.",
                   SANS(22), 560, (52, 54, 62), leading=28)
    y += 10
    d.line([(tx, y), (tx + 560, y)], fill=RULE, width=2)
    y += 12
    text_block(d, (tx, y),
               "Tanker traffic through the world's busiest "
               "oil chokepoint is on edge.",
               SANS_B(20), 560, RED, leading=26)
    pic_strait(d, (640, hy0 + 14, hx1 - 16, hy1 - 16))

    # ---- row 2: two stories ----------------------------------------------
    draw_card(img, d, (28, 484, 500, 716), "UKRAINE",
              "RUSSIAN MISSILES HIT KYIV",
              "Russian strikes kill at least 12 across Ukraine; "
              "a Kyiv mall and a Dnipro dam are hit.",
              pic=pic_kyiv, head_size=23, pic_h=80)
    draw_card(img, d, (524, 484, 996, 716), "SPACE",
              "CHINA SAMPLES AN ASTEROID",
              "Tianwen-2 touches Kamo'oalewa, an 18-metre rock "
              "trailing Earth, and lifts off with samples.",
              pic=pic_asteroid, head_size=23, pic_h=80)

    # ---- row 3: three stories --------------------------------------------
    draw_card(img, d, (28, 728, 344, 960), "PAKISTAN",
              "GUNMEN STORM PAKISTAN MINE",
              "Eight killed, dozens held hostage at Reko Diq. "
              "1,000+ rescued.",
              pic=pic_mine, head_size=22, body_size=17, pic_h=70)
    draw_card(img, d, (356, 728, 672, 960), "WASHINGTON",
              "WALTZ TO BE PRESS SECRETARY",
              "Trump names UN envoy Waltz press secretary "
              "from 1 January.",
              pic=pic_podium, head_size=22, body_size=17, pic_h=70)
    draw_card(img, d, (684, 728, 996, 960), "AFRICA",
              "GAMBIA VOTES FOR PRESIDENT",
              "Barrow seeks a third term; 1.1m voters cast "
              "marbles into drums.",
              pic=pic_ballot, head_size=22, body_size=17, pic_h=70)

    # footer
    d.text((28, 978),
           "Sources: Reuters · AP · Al Jazeera · SpaceNews / CNSA  —  Events of 5 December 2026",
           font=SANS(15), fill=GREY)

    out = os.path.join(HERE, "news.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
