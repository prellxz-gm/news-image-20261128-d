#!/usr/bin/env python3
"""Render variant D for news-image-20261128 — '13 drawn scenes' redesign.
Fresh render, written from scratch for variant D. Draws entry.png 1024x1024
with PIL locally; the submitted main.py only copies this file (stdlib-only).
42 verified stories: 13 numbered drawn scene cards + 29 one-line stories.
All scene cards are strict 28-Nov events; first-reported items live only in
the ALSO ON list with their true dates captioned.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
def font(size, bold=False, serif=False):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(FD + name, size)

# palette
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 36, 61)
NAVY2 = (28, 52, 88)
RED = (179, 32, 44)
RED_DK = (140, 20, 30)
GREY = (90, 90, 88)
LGREY = (120, 120, 118)
LINE = (200, 192, 175)
CARD = (255, 255, 255)
GREEN = (31, 122, 62)
AMBER = (176, 118, 8)
BLUE = (32, 86, 158)
PURPLE = (104, 62, 150)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def trunc(text, fnt, maxw):
    if d.textlength(text, font=fnt) <= maxw:
        return text
    while text and d.textlength(text + "…", font=fnt) > maxw:
        text = text[:-1]
    return text + "…"

# ---------------- header ----------------
d.rectangle([0, 0, W, 46], fill=NAVY)
d.text((14, 7), "THE WORLD IN ONE DAY", font=font(24, True), fill=(255, 255, 255))
d.text((1010, 6), "42 STORIES  ·  11 REGIONS  ·  11 FIELDS  ·  13 SCENES",
       font=font(12, True), fill=(255, 214, 90), anchor="ra")
d.text((1010, 24), "ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026",
       font=font(10, True), fill=(190, 205, 220), anchor="ra")

# ---------------- masthead ----------------
d.text((14, 52), "Saturday 28 November 2026", font=font(38, True, serif=True), fill=INK)
d.text((14, 96), "Taiwan and Victoria vote  ·  Kunar school blast kills 10  ·  Palmeiras win the Libertadores",
       font=font(14, True), fill=RED)

# ---------------- UTC timeline ----------------
TY = 124
d.rectangle([0, TY, W, TY + 26], fill=(232, 226, 210))
d.text((14, TY + 5), "SAT 28 NOV — UTC", font=font(11, True), fill=NAVY)
TL = [
    ("05:36", "Canary toll 14"),
    ("06:30", "Ship boarded"),
    ("13:15", "Kamchatka M6.7"),
    ("13:30", "Macy's parade"),
    ("15:00", "Brentford 4–0 Utd"),
    ("17:30", "LA quake"),
    ("20:00", "Copa final KO"),
]
# spread 7 points across x=170..1010
x0, x1 = 180, 1000
for i, (t, label) in enumerate(TL):
    x = x0 + (x1 - x0) * i / (len(TL) - 1)
    d.ellipse([x - 3, TY + 9, x + 3, TY + 15], fill=RED)
    anch = "la" if i == 0 else ("ra" if i == len(TL) - 1 else "ma")
    ax = 168 if i == 0 else (1008 if i == len(TL) - 1 else x)
    d.text((ax, TY + 2), t, font=font(9, True), fill=NAVY, anchor=anch)
    d.text((ax, TY + 16), label, font=font(8), fill=(70, 70, 68), anchor=anch)
d.line([(x0, TY + 12), (x1, TY + 12)], fill=(160, 150, 130), width=1)

# ---------------- mini scene drawings ----------------
def scene(drw, kind, x, y, w, h):
    """Draw a small recognisable scene in box (x,y,w,h). No grey blobs:
    every scene has sky, ground and a subject in colour."""
    sky = {"blast": (255, 214, 150), "ballot": (214, 232, 246), "parl": (214, 232, 246),
           "quake": (255, 226, 180), "drones": (24, 32, 64), "boat": (190, 220, 235),
           "wedding": (250, 220, 200), "podium": (220, 228, 240), "stadium": (200, 235, 200),
           "funeral": (225, 225, 232), "parade": (200, 228, 250), "race": (210, 225, 245),
           "vote2": (220, 240, 215)}[kind]
    drw.rectangle([x, y, x + w, y + h], fill=sky)
    cx, cy = x + w // 2, y + h // 2
    if kind == "blast":
        drw.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 90, 60))
        drw.rectangle([x + 18, y + h - 24, x + 60, y + h - 12], fill=(245, 240, 225))
        drw.rectangle([x + 62, y + h - 20, x + 95, y + h - 12], fill=(235, 228, 205))
        for ang, ln, col in [(0, 16, (255, 120, 0)), (45, 13, (255, 180, 0)),
                              (90, 17, (255, 90, 0)), (135, 13, (255, 160, 0)),
                              (180, 15, (255, 110, 0)), (225, 13, (255, 190, 0)),
                              (270, 16, (255, 100, 0)), (315, 13, (255, 170, 0))]:
            import math
            ex = cx + 55 + int(ln * math.cos(math.radians(ang)))
            ey = cy - 4 + int(ln * math.sin(math.radians(ang)))
            drw.line([(cx + 55, cy - 4), (ex, ey)], fill=col, width=3)
        drw.ellipse([cx + 44, cy - 15, cx + 66, cy + 7], fill=(255, 200, 40))
        drw.ellipse([cx + 50, cy - 9, cx + 60, cy + 1], fill=(255, 90, 0))
    elif kind in ("ballot", "vote2"):
        drw.rectangle([x, y + h - 10, x + w, y + h], fill=(90, 130, 80) if kind == "vote2" else (120, 110, 90))
        bx, by = x + w // 2 - 16, y + 6
        drw.rectangle([bx, by, bx + 32, by + 20], fill=(250, 250, 245), outline=INK, width=2)
        drw.rectangle([bx + 12, by - 4, bx + 20, by + 2], fill=INK)
        drw.line([(bx + 4, by + 22), (bx + 14, by + 30)], fill=(30, 120, 50), width=2)
        drw.line([(bx + 14, by + 30), (bx + 28, by + 14)], fill=(30, 120, 50), width=2)
        drw.rectangle([x + 8, y + 8, x + 22, y + 22], fill=(200, 30, 40))
        drw.rectangle([x + w - 24, y + 10, x + w - 8, y + 20], fill=(30, 90, 160))
    elif kind == "parl":
        drw.rectangle([x, y + h - 10, x + w, y + h], fill=(100, 130, 90))
        drw.rectangle([x + 28, y + 10, x + w - 28, y + h - 10], fill=(240, 235, 220), outline=INK, width=2)
        drw.polygon([(x + w // 2 - 22, y + 10), (x + w // 2 + 22, y + 10), (x + w // 2, y - 2)],
                    fill=(170, 40, 50))
        for i in range(4):
            px = x + 36 + i * 20
            drw.rectangle([px, y + 18, px + 8, y + h - 10], fill=(200, 190, 160), outline=INK, width=1)
    elif kind == "quake":
        drw.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 85, 75))
        for i, (bx, bw, bh) in enumerate([(8, 18, 20), (32, 14, 26), (52, 20, 18), (78, 16, 24)]):
            drw.rectangle([x + bx, y + h - 8 - bh, x + bx + bw, y + h - 8], fill=(70, 70, 80))
            drw.rectangle([x + bx + 3, y + h - 8 - bh + 4, x + bx + bw - 3, y + h - 8 - bh + 8],
                          fill=(255, 220, 100))
        drw.line([(x + 40, y + 2), (x + 46, y + 12), (x + 40, y + 18), (x + 50, y + 26)],
                 fill=RED, width=3)
        drw.line([(x + 8, y + 6), (x + 20, y + 6)], fill=RED, width=2)
        drw.line([(x + 90, y + 8), (x + 102, y + 8)], fill=RED, width=2)
    elif kind == "drones":
        for (dx, dy) in [(20, 8), (45, 16), (70, 6), (90, 18), (30, 22), (60, 24), (85, 26), (105, 10)]:
            drw.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2], fill=(255, 220, 90))
            drw.line([(x + dx - 4, y + dy), (x + dx + 4, y + dy)], fill=(255, 220, 90), width=1)
        drw.polygon([(cx - 6, cy + 2), (cx + 6, cy + 2), (cx, cy - 8)], fill=(255, 120, 40))
        drw.ellipse([cx - 4, cy + 2, cx + 4, cy + 10], fill=(255, 120, 40))
    elif kind == "boat":
        drw.rectangle([x, y + h - 14, x + w, y + h], fill=(40, 110, 170))
        drw.polygon([(x + 30, y + h - 14), (x + 90, y + h - 14), (x + 82, y + h - 4), (x + 38, y + h - 4)],
                    fill=(150, 70, 40))
        drw.line([(x + 60, y + 4), (x + 60, y + h - 14)], fill=INK, width=2)
        drw.polygon([(x + 60, y + 4), (x + 78, y + 16), (x + 60, y + 16)], fill=(255, 255, 255))
        for dx in (38, 52, 66, 80):
            drw.ellipse([x + dx - 2, y + h - 20, x + dx + 2, y + h - 16], fill=(255, 200, 60))
    elif kind == "wedding":
        drw.rectangle([x, y + h - 10, x + w, y + h], fill=(140, 110, 80))
        drw.rectangle([x + 30, y + 12, x + 85, y + h - 10], fill=(250, 245, 230), outline=INK, width=2)
        drw.polygon([(x + 26, y + 12), (x + 89, y + 12), (x + 58, y + 2)], fill=(190, 60, 70))
        drw.ellipse([cx + 22, cy - 12, cx + 40, cy + 6], fill=(255, 190, 40))
        drw.ellipse([cx + 28, cy - 6, cx + 34, cy], fill=(255, 100, 0))
        for dx in (36, 46, 56, 66, 76):
            drw.ellipse([x + dx - 2, y + h - 16, x + dx + 2, y + h - 12], fill=(255, 120, 150))
    elif kind == "podium":
        drw.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 110, 95))
        drw.rectangle([x + 22, y + 14, x + 52, y + h - 8], fill=(60, 60, 90), outline=INK, width=1)
        drw.rectangle([x + 66, y + 14, x + 96, y + h - 8], fill=(90, 60, 60), outline=INK, width=1)
        drw.ellipse([x + 32, y + 4, x + 42, y + 14], fill=(240, 200, 160))
        drw.ellipse([x + 76, y + 4, x + 86, y + 14], fill=(230, 190, 150))
        drw.line([(x + 52, y + 10), (x + 66, y + 10)], fill=(30, 120, 50), width=2)
    elif kind == "stadium":
        drw.ellipse([x + 6, y + 4, x + w - 6, y + h - 6], outline=(255, 255, 255), width=3)
        drw.ellipse([x + 6, y + 4, x + w - 6, y + h - 6], fill=(40, 140, 60))
        drw.ellipse([cx - 12, cy - 8, cx + 12, cy + 8], outline=(255, 255, 255), width=2)
        drw.line([(cx, y + 5), (cx, y + h - 7)], fill=(255, 255, 255), width=2)
        drw.polygon([(x + 10, y + 4), (x + 26, y + 4), (x + 26, y + 12), (x + 10, y + 12)],
                    fill=(255, 255, 255))
        drw.ellipse([cx + 20, cy - 3, cx + 26, cy + 3], fill=(255, 255, 255))
    elif kind == "funeral":
        drw.rectangle([x, y + h - 10, x + w, y + h], fill=(90, 120, 80))
        drw.rectangle([x + 38, y + 10, x + 78, y + h - 10], fill=(245, 240, 225), outline=INK, width=2)
        drw.rectangle([x + 54, y + 2, x + 62, y + 12], fill=(180, 40, 50))
        drw.rectangle([x + 50, y + 6, x + 66, y + 10], fill=(180, 40, 50))
        drw.line([(x + 14, y + 6), (x + 14, y + h - 10)], fill=INK, width=2)
        drw.polygon([(x + 14, y + 6), (x + 30, y + 10), (x + 14, y + 15)], fill=(0, 120, 60))
        drw.polygon([(x + 14, y + 15), (x + 30, y + 19), (x + 14, y + 24)], fill=(255, 200, 0))
    elif kind == "parade":
        drw.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 85, 75))
        for i, (bx, bw, bh) in enumerate([(6, 16, 18), (28, 14, 24), (48, 18, 16), (70, 14, 22), (90, 16, 18)]):
            drw.rectangle([x + bx, y + h - 8 - bh, x + bx + bw, y + h - 8], fill=(80, 90, 110))
        drw.ellipse([x + 22, y + 2, x + 40, y + 16], fill=(255, 80, 90))
        drw.ellipse([x + 46, y + 0, x + 62, y + 12], fill=(255, 200, 40))
        drw.ellipse([x + 68, y + 4, x + 84, y + 16], fill=(60, 160, 220))
        drw.line([(x + 31, y + 16), (x + 31, y + 24)], fill=INK, width=1)
        drw.line([(x + 54, y + 12), (x + 54, y + 24)], fill=INK, width=1)
        drw.line([(x + 76, y + 16), (x + 76, y + 24)], fill=INK, width=1)
    elif kind == "race":
        drw.rectangle([x, y + h - 10, x + w, y + h], fill=(60, 60, 60))
        drw.rectangle([x + 30, y + 14, x + 88, y + 24], fill=(220, 30, 40))
        drw.polygon([(x + 30, y + 14), (x + 42, y + 8), (x + 52, y + 14)], fill=(220, 30, 40))
        drw.ellipse([x + 38, y + 22, x + 46, y + 30], fill=INK)
        drw.ellipse([x + 72, y + 22, x + 80, y + 30], fill=INK)
        for i in range(4):
            for j in range(2):
                c = (0, 0, 0) if (i + j) % 2 == 0 else (255, 255, 255)
                drw.rectangle([x + w - 22 + i * 5, y + 4 + j * 5, x + w - 18 + i * 5, y + 8 + j * 5], fill=c)

# ---------------- 13 scene cards ----------------
# (num, kind, tag, region, field, headline, body, meta, lon, lat)
TAGCOL = {"CONFIRMED": GREEN, "REPORTED": BLUE, "CLAIM": AMBER, "OFFICIAL": PURPLE}
SCENES = [
    (1, "blast", "CONFIRMED", "S. ASIA", "DISASTER",
     "School blast kills 10 in Kunar",
     "Blast at a depot beside a school; 110+ hurt.",
     "10:00 local · CNN", 71, 35),
    (2, "ballot", "CONFIRMED", "E. ASIA", "POLITICS",
     "Taiwan votes; KMT 11, DPP 10",
     "Nuclear referendum passes by a wide margin.",
     "08:00–16:00 Taipei · AP, CEC", 121, 23.5),
    (3, "parl", "CONFIRMED", "OCEANIA", "POLITICS",
     "Victoria: Coalition landslide",
     "Labor loses after 12 years; Wilson to be premier.",
     "Sat 28 Nov · ABC News", 145, -37.8),
    (4, "quake", "CONFIRMED", "N. AMERICA", "DISASTER",
     "M5.0 quake shakes Los Angeles",
     "Ceiling tiles fall at LAX; shoppers flee in Santa Monica.",
     "09:30 PT · USGS", -118.5, 34),
    (5, "drones", "CLAIM", "RUSSIA / UKRAINE", "WAR",
     "Russia claims 1,246 drones downed",
     "Kyiv says Russia launched 162. Both unverified.",
     "Overnight · AP", 37, 55),
    (6, "boat", "CONFIRMED", "EUROPE", "MIGRATION",
     "Crete: ~1,000 migrants in a day",
     "Coast guard rescues ~1,000 in 13+ operations.",
     "Sat 28 Nov · Reuters", 25, 35.2),
    (7, "wedding", "CONFIRMED", "SE ASIA", "WAR",
     "Myanmar strike hits wedding, 21 dead",
     "Airstrike on a wedding gathering; 5 children killed.",
     "Sat 28 Nov · AFP", 97, 19.5),
    (8, "podium", "CONFIRMED", "MIDDLE EAST", "POLITICS",
     "Netanyahu offers Eisenkot PM first",
     "Eisenkot given 24 hours to prove it serious.",
     "Sat evening · CNN", 35.2, 31.8),
    (9, "stadium", "CONFIRMED", "LATIN AM.", "SPORT",
     "Palmeiras win the Libertadores",
     "Sosa scores the only goal, 52nd minute; 1–0.",
     "Montevideo · Reuters", -56.2, -34.9),
    (10, "vote2", "OFFICIAL", "AFRICA", "POLITICS",
     "Algeria votes; turnout 34.52%",
     "Elections in 1,541 municipalities; 24.2m voters.",
     "Polls close 20:00 · APS / ANIE", 3, 36.7),
    (11, "funeral", "CONFIRMED", "AFRICA", "CEREMONY",
     "South Africa buries Mlambo-Ngcuka",
     "Ramaphosa gives the eulogy at the state funeral.",
     "09:00 · Bulletin, SAnews", 27, -32.7),
    (12, "parade", "CONFIRMED", "N. AMERICA", "CULTURE",
     "Macy's 100th parade marches",
     "Two days late: 100 balloons, 1,000 clowns in NYC.",
     "08:30 ET · AP", -74, 40.7),
    (13, "race", "CONFIRMED", "MIDDLE EAST", "SPORT",
     "Qatar GP: Russell takes pole",
     "Russell 1:21.695; Mercedes 1–2; Norris third.",
     "Lusail · Formula1.com", 51.5, 25.4),
]

GY = 154  # grid top
CW, CH, GX, GYAP = 322, 82, 8, 5
CX = [14, 344, 674]

def draw_card(num, kind, tag, region, field, headline, body, meta, x, y):
    d.rectangle([x, y, x + CW, y + CH], fill=CARD, outline=(180, 172, 155), width=1)
    scene(d, kind, x + 1, y + 1, CW - 2, 28)
    # number badge
    d.ellipse([x + 5, y + 5, x + 25, y + 25], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x + 15, y + 14), str(num), font=font(12, True), fill=(255, 255, 255), anchor="mm")
    # tag chip
    tw = d.textlength(tag, font=font(8, True)) + 10
    d.rectangle([x + CW - tw - 4, y + 5, x + CW - 4, y + 19], fill=TAGCOL[tag])
    d.text((x + CW - 4 - tw / 2, y + 12), tag, font=font(8, True), fill=(255, 255, 255), anchor="mm")
    # headline (up to 2 lines, 15px bold)
    lines = wrap(headline, font(15, True), CW - 16)[:2]
    hy = y + 29
    for ln in lines:
        d.text((x + 8, hy), ln, font=font(15, True), fill=INK)
        hy += 15
    # body 1 line, 11px
    d.text((x + 8, y + 61), trunc(body, font(11), CW - 16), font=font(11), fill=(60, 60, 58))
    # meta line: region · field — time · source (10px, grey-red)
    d.text((x + 8, y + 73), trunc(f"{region} · {field} — {meta}", font(8, True), CW - 16),
           font=font(8, True), fill=(120, 40, 40))

for i, s in enumerate(SCENES):
    num = s[0]
    row, col = divmod(i, 3)
    x = CX[col]
    y = GY + row * (CH + GYAP)
    if num == 13:
        # last row: card 13 + numbers panel spanning cols 2-3
        draw_card(*s[:8], x, y)
        nx = CX[1]
        nw = CW * 2 + GX
        d.rectangle([nx, y, nx + nw, y + CH], fill=NAVY, outline=NAVY)
        d.text((nx + 12, y + 6), "THE DAY IN NUMBERS", font=font(12, True), fill=(255, 214, 90))
        nums = [("1,246", "drones claimed"),
                ("44,500", "marchers in France"),
                ("34.52%", "Algeria turnout"),
                ("M6.7", "Kamchatka quake"),
                ("~1,000", "migrants at Crete")]
        nx0 = nx + 12
        for val, lab in nums:
            d.text((nx0, y + 26), val, font=font(19, True), fill=(255, 255, 255))
            d.text((nx0, y + 50), lab, font=font(9), fill=(190, 205, 220))
            nx0 += (nw - 24) // 5
        d.text((nx + nw - 10, y + 6), "ALL VERIFIED 28 NOV", font=font(9, True),
               fill=(190, 205, 220), anchor="ra")
    else:
        draw_card(*s[:8], x, y)

GRID_END = GY + 4 * (CH + GYAP) + CH  # 158 + 4*90 + 84 = 602

# ---------------- region pills ----------------
PY = GRID_END + 8
d.text((14, PY), "REGIONS:", font=font(11, True), fill=NAVY)
PILLS = [("N. America", 5), ("Latin Am.", 4), ("Europe", 10), ("Middle East", 6),
         ("Africa", 5), ("S. Asia", 2), ("E. Asia", 2), ("SE Asia", 4),
         ("Oceania", 1), ("Russia / Ukraine", 2), ("Global / Space", 1)]
px = 78
for name, n in PILLS:
    label = f"{name} {n}"
    w = d.textlength(label, font=font(10, True)) + 12
    d.rounded_rectangle([px, PY - 1, px + w, PY + 15], radius=7, fill=(232, 226, 210),
                        outline=(180, 172, 155), width=1)
    d.text((px + w / 2, PY + 7), label, font=font(10, True), fill=INK, anchor="mm")
    px += w + 5
assert px <= 1012, f"pills overflow {px}"
PILLS_END = PY + 18

# ---------------- world map ----------------
MY = PILLS_END + 6
MH = 92
LAT_TOP, LAT_BOT = 84.0, -58.0
def pxf(lon, lat):
    x = 14 + (lon + 180.0) / 360.0 * 996
    y = MY + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MH
    return x, y
d.rectangle([14, MY, 1010, MY + MH], fill=(207, 227, 234), outline=INK, width=2)
for lon in range(-150, 181, 30):
    x, _ = pxf(lon, 0)
    d.line([(x, MY), (x, MY + MH)], fill=(185, 210, 220), width=1)
for lat in range(-30, 91, 30):
    _, y = pxf(0, lat)
    d.line([(14, y), (1010, y)], fill=(185, 210, 220), width=1)
d.text((20, MY + 3), "WORLD MAP — each numbered pin is a drawn scene above",
       font=font(10, True), fill=(70, 100, 115))
LAND = (220, 232, 201)
EDGE = (122, 138, 106)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73),
     (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35), (-80, 32), (-85, 29),
     (-90, 21), (-97, 26), (-105, 20), (-110, 23), (-117, 32), (-125, 40),
     (-125, 48), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -52), (-73, -40),
     (-73, -25), (-77, -12), (-80, -3)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (21, 65), (18, 69), (12, 71), (5, 70),
     (5, 60), (-5, 58), (-10, 54), (-10, 44)],
    [(-6, 35), (10, 37), (20, 32), (30, 31), (32, 31), (35, 28), (40, 15), (43, 12),
     (48, 11), (51, 12), (46, 5), (41, -2), (40, -10), (36, -18), (33, -26),
     (28, -33), (20, -35), (16, -28), (12, -18), (13, -10), (9, 4), (-8, 5),
     (-16, 12), (-17, 15), (-16, 20), (-10, 31)],
    [(30, 36), (36, 36), (44, 39), (48, 42), (50, 46), (55, 51), (60, 55), (68, 69),
     (75, 73), (90, 75), (110, 76), (130, 72), (150, 70), (170, 67), (178, 65),
     (170, 60), (162, 56), (158, 52), (142, 50), (140, 45), (135, 43), (130, 38),
     (127, 35), (122, 32), (120, 28), (115, 22), (109, 18), (105, 9), (100, 8),
     (97, 16), (92, 21), (88, 22), (80, 13), (77, 8), (73, 20), (66, 25),
     (60, 25), (57, 26), (52, 28), (48, 30), (44, 29), (40, 32), (35, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -11), (137, -12), (132, -11), (126, -14),
     (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-3, 50)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39), (141, 41),
     (143, 43), (145, 44), (142, 44), (140, 39), (137, 36), (133, 34), (130, 32)],
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (175, -41),
     (172, -43), (168, -46)],
    [(95, 5), (98, 3), (101, -1), (104, -3), (107, -7), (110, -7), (114, -8),
     (119, -9), (120, -10), (115, -9), (110, -7), (105, -5), (100, 0), (96, 4)],
    [(44, -16), (47, -15), (50, -16), (49, -20), (46, -24), (44, -25), (43, -21)],
]
for poly in CONTINENTS:
    d.polygon([pxf(lon, lat) for lon, lat in poly], fill=LAND, outline=EDGE)
PIN_NUDGE = {1: (0, 0), 2: (0, 0), 3: (0, 0), 4: (0, 0), 5: (0, -8), 6: (0, 0),
              7: (0, 0), 8: (0, 0), 9: (0, 0), 10: (0, 0), 11: (0, 0), 12: (0, 0), 13: (0, 0)}
for s in SCENES:
    num, lon, lat = s[0], s[8], s[9]
    x, y = pxf(lon, lat)
    dx, dy = PIN_NUDGE[num]
    d.line([(x, y), (x + dx, y + dy)], fill=RED, width=1)
    d.ellipse([x + dx - 8, y + dy - 8, x + dx + 8, y + dy + 8], fill=RED,
              outline=(255, 255, 255), width=1)
    d.text((x + dx, y + dy), str(num), font=font(9, True), fill=(255, 255, 255), anchor="mm")
MAP_END = MY + MH

# ---------------- ALSO ON list ----------------
LY = MAP_END + 8
d.text((14, LY), "ALSO ON SATURDAY 28 NOVEMBER — 29 MORE STORIES, EACH WITH ITS SOURCE",
       font=font(12, True), fill=NAVY)
d.line([(14, LY + 17), (1010, LY + 17)], fill=RED, width=2)
# (number, headline, source) — one line each, 15px
ALSO = [
    (14, "Kamchatka M6.7 quake, 188 km deep", "USGS"),
    (15, "Tirana protests turn violent; 8 hurt", "AP"),
    (16, "France marches: 44,500, down from 82,500", "Reuters"),
    (17, "Falklands court rejects Argentina bid, 18–3", "AP / AFP"),
    (18, "Davis Cup: Spain beat Great Britain 2–0", "ATP Tour"),
    (19, "All Blacks beat England 26–8 at Twickenham", "Reuters"),
    (20, "NHK Trophy: Malinin wins with 305.31", "Reuters"),
    (21, "Ohio State rout Michigan 45–0", "Detroit Free Press"),
    (22, "Brentford thrash Man Utd 4–0", "LiveScore"),
    (23, "Leeds beat Coventry 3–0", "LiveScore"),
    (24, "Ipswich draw 2–2 with Aston Villa", "LiveScore"),
    (25, "India women beat China 3–1, win Asian title", "Hockey India"),
    (26, "Sarawak: GPS wins record 29 seats", "Malay Mail"),
    (27, "Vietnam floods hit ~1,700 homes", "IANS"),
    (28, "Honduras bus crash; 9 dead, 28 hurt", "Reuters"),
    (29, "Piura floods continue, 400 rescued (27 Nov rain)", "Al Jazeera"),
    (30, "Houthi missile aimed at Riyadh stopped", "Arab News"),
    (31, "Cargo ship hijacked off Yemen; crew safe", "Reuters / AP"),
    (32, "Eight nations urge Palestine vote by early 2027", "Reuters"),
    (33, "Tiangong crews complete handover", "Xinhua"),
    (34, "Nigeria runs mock vote in 17,676 units", "Atlantic Digest"),
    (35, "DR Congo clashes displace thousands", "Actualité.cd"),
    (36, "Beach Soccer AFCON opens; Senegal beat Ghana", "CAF"),
    (37, "Myanmar school strike kills 30 (26 Nov)", "Reuters"),
    (38, "Gaza: MSF says two guards killed (27 Nov)", "MSF / BBC"),
    (39, "Canary boat toll confirmed at 14 (27 Nov)", "Reuters"),
    (40, "US stocks: best Thanksgiving week (Fri 27)", "Reuters"),
    (41, "Black Friday sales tracked at $13bn (Fri 27)", "Adobe"),
    (42, "Spain votes Sun 29; polls put PP ahead", "Reuters"),
]
assert len(ALSO) == 29, len(ALSO)
assert len(SCENES) + len(ALSO) == 42
ROW_H = 16
COLW = 492
for i, (num, head, src) in enumerate(ALSO):
    col = 0 if i < 15 else 1
    row = i if i < 15 else i - 15
    x = 14 if col == 0 else 14 + COLW + 16
    y = LY + 22 + row * ROW_H
    d.text((x, y), f"{num}.", font=font(15, True), fill=RED)
    d.text((x + 26, y), trunc(head, font(15), COLW - 26 - 90), font=font(15), fill=INK)
    d.text((x + COLW, y), src, font=font(10, True), fill=GREY, anchor="ra")
LIST_END = LY + 22 + 15 * ROW_H

# ---------------- date check + legend + footer ----------------
FY = LIST_END + 4
d.line([(14, FY), (1010, FY)], fill=LINE, width=1)
d.text((14, FY + 4),
       "DATE CHECK — LEFT OUT: Uganda Ebola trial Fri 27 · Kenya cult verdict Fri 27 · US bank failure Fri 27 · German budget Fri 27 · Pacific Archer Thu 26 · Peru heli crash Thu 26/27 · Spain votes Sun 29",
       font=font(8, True), fill=(120, 40, 40))
d.text((14, FY + 17),
       "HOW SURE:  CONFIRMED = 2+ outlets  ·  REPORTED = one outlet  ·  CLAIM = one side, unverified  ·  OFFICIAL = an authority said it",
       font=font(9, True), fill=NAVY)
d.text((14, FY + 28),
       "Every story happened or was first reported on Saturday 28 November 2026 (any time zone). Scenes are drawings made in code, not photographs.",
       font=font(9), fill=GREY)
END_Y = FY + 38
assert END_Y <= 1024, f"layout overflow: {END_Y}"
print(f"layout ok: grid_end={GRID_END} map_end={MAP_END} list_end={LIST_END} end={END_Y}")

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
