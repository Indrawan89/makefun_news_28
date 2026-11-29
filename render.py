#!/usr/bin/env python3
"""Build-time renderer: THE WORLD TODAY - Saturday 28 November 2026.

Draws the 1024x1024 news poster with Pillow and DejaVu fonts and writes
entry.png next to this script. This is a BUILD tool only: the submitted
program is main.py, which ships the rendered PNG and copies it to the
output directory (the layout the kit's RULES.txt blesses as the simplest
entry). Nothing here runs inside the grading sandbox.

Design: one clean broadsheet. Dark navy field, white and yellow type, a
single red accent. Masthead, one lead story with its death toll as two big
numbers, a strip of three number chips, three story panels, two one-line
extras, and a sources footer with a date check.

Stories (all first reported Saturday 28 November 2026):
  LEAD   Kunar, Afghanistan - blast beside a school: 7 pupils killed,
         up to 99 hurt (AP / Reuters).
  PANEL  Ukraine - Russia says it downed 1,246 drones overnight; Kyiv
         offers a Black Sea ceasefire (Reuters).
  PANEL  Taiwan - local elections in 22 counties plus a nuclear-power
         referendum, as China sends 33 warplanes (Reuters).
  PANEL  Victoria, Australia - conservatives win in a landslide, ending
         12 years of Labor rule (Reuters / AP).
  CHIP   Kenya - cult leader Paul Mackenzie guilty over 123 more deaths
         (Reuters).
  CHIP   Germany - Bundestag passes a record 556-billion-euro budget
         for 2027 (Reuters).
  CHIP   United States - Black Friday online sales forecast to pass
         $13 billion (Adobe / Reuters).
  EXTRA  Peru - army helicopter crash kills 8 in the VRAEM valley (AP).
  EXTRA  Canary Islands - 14 dead on a migrant boat off Spain (Reuters).

Deterministic: fixed text, fixed fonts, fixed geometry, no clock, no
randomness, no network. Re-running it writes byte-identical PNG bytes.

Usage: python3 render.py   (writes entry.png beside this file)
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------
NAVY = (10, 26, 47)        # page background
PANEL = (19, 43, 76)       # story panels
PANEL_DARK = (15, 35, 63)  # lead panel, slightly darker
CHIP = (23, 52, 90)        # number chips
WHITE = (255, 255, 255)
YELLOW = (255, 201, 60)
RED = (230, 57, 70)
SKY = (127, 179, 232)
GREY = (176, 196, 222)
RULE = (52, 96, 140)

W = H = 1024
M = 36                      # outer margin
CW = W - 2 * M              # content width: 952


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 84)
F_DATE = font("DejaVuSans-Bold.ttf", 38)
F_SUB = font("DejaVuSans-Bold.ttf", 23)
F_KICKER = font("DejaVuSans-Bold.ttf", 25)
F_LEAD = font("DejaVuSans-Bold.ttf", 50)
F_BODY = font("DejaVuSans.ttf", 27)
F_BIGNUM = font("DejaVuSans-Bold.ttf", 84)
F_BIGLBL = font("DejaVuSans-Bold.ttf", 26)
F_CHIPNUM = font("DejaVuSans-Bold.ttf", 56)
F_CHIPLBL = font("DejaVuSans-Bold.ttf", 23)
F_PANEL_HEAD = font("DejaVuSans-Bold.ttf", 31)
F_PANEL_BODY = font("DejaVuSans.ttf", 24)
F_SOURCE = font("DejaVuSans.ttf", 20)
F_EXTRA = font("DejaVuSans.ttf", 27)
F_EXTRA_B = font("DejaVuSans-Bold.ttf", 27)
F_FOOT = font("DejaVuSans.ttf", 22)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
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


def text(draw, xy, s, fnt, fill):
    draw.text(xy, s, font=fnt, fill=fill)


def draw_globe(draw, cx, cy, r):
    """Flat vector globe: yellow ring, meridians, two latitude lines."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=YELLOW, width=5)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r],
                 outline=YELLOW, width=3)
    draw.line([cx - r, cy, cx + r, cy], fill=YELLOW, width=3)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2],
             start=200, end=340, fill=YELLOW, width=3)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2],
             start=20, end=160, fill=YELLOW, width=3)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # -- masthead ---------------------------------------------------------
    text(d, (M, 26), "THE WORLD IN ONE PAGE", F_SUB, GREY)
    draw_globe(d, W - M - 52, 84, 52)
    title = "THE WORLD TODAY"
    size = 84
    while d.textlength(title, font=font("DejaVuSans-Bold.ttf", size)) > 740:
        size -= 2
    text(d, (M, 52), title, font("DejaVuSans-Bold.ttf", size), WHITE)
    text(d, (M, 142), "SATURDAY, 28 NOVEMBER 2026", F_DATE, YELLOW)
    text(d, (M, 188), "9 STORIES  •  6 REGIONS  •  EVERY STORY DATED 28 NOV 2026",
         F_SUB, SKY)
    d.line([M, 224, W - M, 224], fill=RED, width=6)

    # -- lead story -------------------------------------------------------
    lx, ly, lw, lh = M, 244, CW, 216
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=14, fill=PANEL_DARK)
    d.rectangle([lx, ly + 14, lx + 12, ly + lh - 14], fill=RED)
    text(d, (lx + 30, ly + 14), "LEAD  •  AFGHANISTAN", F_KICKER, RED)
    head = ["SCHOOL BLAST KILLS 7", "PUPILS IN KUNAR"]
    y = ly + 46
    for line in head:
        text(d, (lx + 30, y), line, F_LEAD, WHITE)
        y += 54
    body = ("An explosives depot beside a middle school in Asadabad "
            "explodes; up to 99 are hurt.")
    y = ly + 158
    for line in wrap(d, body, F_BODY, 600):
        text(d, (lx + 30, y), line, F_BODY, GREY)
        y += 30
    # death toll: two big numbers in a dark-red stat box, number + label
    # side by side on each row, vertically centred
    sx0, sx1 = lx + lw - 264, lx + lw - 16
    d.rounded_rectangle([sx0, ly + 16, sx1, ly + lh - 16], radius=12,
                        fill=(64, 22, 30))
    for row, (num, lbl) in enumerate([("7", "KILLED"), ("99", "HURT")]):
        ry = ly + 30 + row * 94
        text(d, (sx0 + 22, ry), num, F_BIGNUM, YELLOW)
        nx = sx0 + 22 + d.textlength(num, font=F_BIGNUM)
        text(d, (nx + 16, ry + 28), lbl, F_BIGLBL, WHITE)
    d.line([sx0 + 22, ly + 108, sx1 - 22, ly + 108], fill=(120, 40, 48),
           width=2)

    # -- three number chips ----------------------------------------------
    chips = [
        ("123", "KENYA CULT LEADER GUILTY"),
        ("€556bn", "GERMANY'S RECORD 2027 BUDGET"),
        ("$13bn", "US BLACK FRIDAY ONLINE SALES"),
    ]
    cy, ch, cw, gap = 476, 116, 304, 20
    for i, (num, label) in enumerate(chips):
        x = M + i * (cw + gap)
        d.rounded_rectangle([x, cy, x + cw, cy + ch], radius=12, fill=CHIP)
        text(d, (x + 18, cy + 8), num, F_CHIPNUM, YELLOW)
        y = cy + 64
        for line in wrap(d, label, F_CHIPLBL, cw - 36):
            text(d, (x + 18, y), line, F_CHIPLBL, WHITE)
            y += 25

    # -- three story panels ----------------------------------------------
    panels = [
        ("UKRAINE", "RECORD DRONE NIGHT",
         "Russia claims 1,246 drones downed; Kyiv offers ceasefire.",
         "REUTERS"),
        ("TAIWAN VOTES", "ISLAND GOES TO THE POLLS",
         "Local elections in 22 counties as China sends 33 warplanes.",
         "REUTERS"),
        ("AUSTRALIA", "CONSERVATIVES WIN VICTORIA",
         "Landslide ends 12 years of Labor rule; Wilson to be premier.",
         "REUTERS / AP"),
    ]
    py, ph = 608, 280
    for i, (kick, head, body, src) in enumerate(panels):
        x = M + i * (cw + gap)
        d.rounded_rectangle([x, py, x + cw, py + ph], radius=12, fill=PANEL)
        d.rectangle([x, py + 12, x + cw, py + 18], fill=YELLOW)
        text(d, (x + 18, py + 24), kick, F_KICKER, YELLOW)
        y = py + 56
        for line in wrap(d, head, F_PANEL_HEAD, cw - 36):
            text(d, (x + 18, y), line, F_PANEL_HEAD, WHITE)
            y += 35
        y += 6
        for line in wrap(d, body, F_PANEL_BODY, cw - 36):
            text(d, (x + 18, y), line, F_PANEL_BODY, GREY)
            y += 28
        text(d, (x + 18, py + ph - 30), src, F_SOURCE, SKY)

    # -- two one-line extras ----------------------------------------------
    ey = 904
    extras = [
        ("PERU", "Army helicopter crash kills 8 in the VRAEM valley."),
        ("CANARY ISLANDS", "14 dead on a migrant boat off Spain."),
    ]
    for region, line in extras:
        text(d, (M, ey), "▸", F_EXTRA_B, RED)
        x = M + 30
        text(d, (x, ey), region + " — ", F_EXTRA_B, WHITE)
        x += d.textlength(region + " — ", font=F_EXTRA_B)
        text(d, (x, ey), line, F_EXTRA, GREY)
        ey += 36

    # -- footer ------------------------------------------------------------
    d.line([M, 978, W - M, 978], fill=RULE, width=2)
    foot = ("SOURCES: REUTERS • AP • AL JAZEERA — ALL STORIES FIRST "
            "REPORTED 28 NOV 2026 ✓")
    text(d, (M, 986), foot, F_FOOT, GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
