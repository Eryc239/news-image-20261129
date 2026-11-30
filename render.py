#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news summary image (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36  # margin
CW = W - 2 * M  # 952

PAPER = (251, 248, 241)
INK = (20, 20, 20)
MUTED = (90, 90, 90)
RULE = (20, 20, 20)
NAVY = (30, 58, 95)
RED = (185, 28, 28)
TEAL = (15, 118, 110)
AMBER = (180, 83, 9)
GREEN = (22, 101, 52)
PURPLE = (107, 33, 168)
LIGHT_LINE = (200, 192, 180)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by measured width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- Masthead ----------
d.line([(M, 30), (W - M, 30)], fill=RULE, width=4)
nameplate = font(F_SERIF_B, 92)
d.text((W / 2, 40), "THE WORLD", font=nameplate, fill=INK, anchor="ma")
d.line([(M, 150), (W - M, 150)], fill=RULE, width=2)
sub = font(F_SANS_B, 20)
d.text((M, 160), "SUNDAY, 29 NOVEMBER 2026", font=sub, fill=INK)
right = "SIX STORIES THAT SHAPED THE DAY"
d.text((W - M, 160), right, font=sub, fill=RED, anchor="ra")
d.line([(M, 190), (W - M, 190)], fill=RULE, width=2)

# ---------- Lead story: Gaza ----------
lead_y = 206
kicker = font(F_SANS_B, 20)
d.text((M, lead_y), "MIDDLE EAST  ·  GAZA", font=kicker, fill=RED)
head = font(F_SERIF_B, 46)
hl = wrap(d, "Israel approves international force to disarm Hamas", head, 600)
y = draw_lines(d, hl, M, lead_y + 34, head, INK, 54)
dek = font(F_SANS, 21)
dl = wrap(
    d,
    "Security cabinet backs a first deployment of the International "
    "Stabilization Force — hailed as a turning point for Trump's Gaza "
    "peace plan.",
    dek, 600)
draw_lines(d, dl, M, y + 10, dek, (60, 60, 60), 27)

# Lead graphic panel (peace symbol on navy)
px0, py0, px1, py1 = 664, lead_y, W - M, lead_y + 258
d.rounded_rectangle([px0, py0, px1, py1], radius=10, fill=NAVY)
cx, cy, r = (px0 + px1) // 2, py0 + 108, 62
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=6)
d.line([(cx, cy - r), (cx, cy + r)], fill=(255, 255, 255), width=6)
d.line([(cx, cy), (cx - int(r * 0.72), cy + int(r * 0.72))], fill=(255, 255, 255), width=6)
d.line([(cx, cy), (cx + int(r * 0.72), cy + int(r * 0.72))], fill=(255, 255, 255), width=6)
cap = font(F_SANS_B, 26)
d.text((cx, py0 + 196), "GAZA", font=cap, fill=(255, 255, 255), anchor="ma")

d.line([(M, 505), (W - M, 505)], fill=RULE, width=2)

# ---------- Story grid: 2 cols x 3 rows ----------
stories = [
    ("01", RED, "EUROPE · SPAIN VOTES",
     "People's Party wins Spain's election — but no majority",
     "PP takes the most seats in Congress; Sánchez's era ends with no clear path to govern."),
    ("02", TEAL, "ASIA · TAIWAN",
     "Ruling DPP doubles its local wins",
     "DPP takes 10 of 22 cities and counties; KMT keeps Taipei. Voters back nuclear power."),
    ("03", AMBER, "MIDDLE EAST · STRAIT OF HORMUZ",
     "US destroys Iranian drone laying sea mines",
     "CENTCOM strike thwarts mine-laying; a tanker earlier hit a mine and caught fire. Rial at record low."),
    ("04", GREEN, "ECONOMY · UNITED STATES",
     "Biggest US bank failure since 2024",
     "Regulators seize United Fidelity Bank ($5.9B in assets). First Citizens takes over all deposits."),
    ("05", PURPLE, "UNITED STATES · CALIFORNIA",
     "M5.0 quake rattles Los Angeles",
     "Saturday-morning tremor off the coast, glass breaks at the airport; 100+ aftershocks follow."),
]
cell_w, cell_h, gap = 468, 126, 14
gx, gy = M, 521
num_f = font(F_SANS_B, 18)
kick_f = font(F_SANS_B, 15)
h_f = font(F_SANS_B, 22)
b_f = font(F_SANS, 16)

for i, (num, color, kick, headline, body) in enumerate(stories):
    x = gx + (i % 2) * (cell_w + gap)
    y = gy + (i // 2) * (cell_h + gap)
    # number chip
    d.rounded_rectangle([x, y + 2, x + 34, y + 36], radius=6, fill=color)
    d.text((x + 17, y + 19), num, font=num_f, fill=(255, 255, 255), anchor="mm")
    d.text((x + 44, y + 4), kick, font=kick_f, fill=color)
    hl = wrap(d, headline, h_f, cell_w - 44)
    yy = draw_lines(d, hl[:2], x + 44, y + 26, h_f, INK, 27)
    bl = wrap(d, body, b_f, cell_w - 44)
    draw_lines(d, bl[:2], x + 44, yy + 2, b_f, (70, 70, 70), 21)

# 6th cell: ALSO TODAY
x = gx + (cell_w + gap)
y = gy + 2 * (cell_h + gap)
d.rounded_rectangle([x, y + 2, x + 34, y + 36], radius=6, fill=INK)
d.text((x + 17, y + 19), "06", font=num_f, fill=(255, 255, 255), anchor="mm")
d.text((x + 44, y + 4), "ALSO TODAY", font=kick_f, fill=INK)
also = [
    "Peru army helicopter crash kills 8",
    "US Black Friday online sales hit $13.1B",
    "Zelensky: Kyiv open to a front-line halt",
]
yy = y + 28
for item in also:
    d.text((x + 44, yy), "·", font=b_f, fill=INK)
    il = wrap(d, item, b_f, cell_w - 62)
    yy = draw_lines(d, il[:1], x + 60, yy, b_f, (70, 70, 70), 21)
    yy += 2

# ---------- Footer ----------
d.line([(M, 934), (W - M, 934)], fill=RULE, width=2)
foot = font(F_SANS, 15)
d.text((M, 946), "Sources: AP · Reuters · Anadolu Agency · SCMP · NDTV", font=foot, fill=MUTED)
d.text((W - M, 946), "29 NOVEMBER 2026", font=foot, fill=MUTED, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
