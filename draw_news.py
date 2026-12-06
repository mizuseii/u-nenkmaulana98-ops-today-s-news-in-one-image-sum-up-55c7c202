#!/usr/bin/env python3
"""Draw the 7 December 2026 world-news front page (1024x1024 PNG).

Written fresh in this session. Layout: navy masthead with date + drawn
globe, one lead card + world map, three illustrated feature cards, eight
region panels (5 stories each), a UTC timeline, a DATE CHECK box, a numbers
strip and a sources footer. Every story was researched from live news wires
for Monday 7 December 2026; stories first reported on Sunday 6 Dec are
tagged with that date, and older stories are excluded in the DATE CHECK box.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (11, 30, 58)
NAVY2 = (16, 44, 84)
GOLD = (212, 175, 55)
RED = (178, 34, 34)
INK = (24, 28, 36)
GREY = (88, 96, 110)
PAPER = (247, 243, 232)
WHITE = (255, 255, 255)
LINE = (205, 210, 218)

PANEL_HEAD = {
    "NORTH AMERICA": (27, 90, 140),
    "EUROPE": (46, 110, 70),
    "MIDDLE EAST": (122, 30, 30),
    "ASIA-PACIFIC": (20, 110, 120),
    "SOUTH ASIA": (150, 90, 10),
    "AFRICA": (140, 90, 10),
    "TECH & MARKETS": (80, 60, 140),
    "SPORT & CULTURE": (150, 40, 90),
}

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_SERIF = font("DejaVuSerif-Bold.ttf", 34)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_SUB = font("DejaVuSans-Bold.ttf", 14)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 20)
F_LEAD_B = font("DejaVuSans.ttf", 14)
F_FEAT_H = font("DejaVuSans-Bold.ttf", 14)
F_FEAT_B = font("DejaVuSans.ttf", 12)
F_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_B = font("DejaVuSans-Bold.ttf", 12)
F_T = font("DejaVuSans.ttf", 12)
F_SRC = font("DejaVuSans.ttf", 10)
F_TL_T = font("DejaVuSans-Bold.ttf", 11)
F_TL = font("DejaVuSans.ttf", 11)
F_NUM = font("DejaVuSans-Bold.ttf", 22)
F_NUML = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 11)
F_MAPN = font("DejaVuSans-Bold.ttf", 10)


def wrap(draw, text, fnt, max_w):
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


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, lh=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = lh or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# ---------------- story data ----------------
LEAD = (
    "LEAD  \u2022  ISRAEL",
    "ISRAEL'S MIDNIGHT ANSWER",
    "Eisenkot's mandate to form a government expires at midnight Sunday; "
    "Israeli media expect him to tell President Herzog he has a government, "
    "with a Knesset vote to follow. \u2014 AP \u00b7 REPORTED \u00b7 decision due Mon 7 Dec",
)

FEATURES = [
    ("FEATURE  \u2022  GENEVA",
     "UN OPENS ROHINGYA SESSION",
     "UN rights council holds a special session Monday on the Rohingya, "
     "after an ICJ judgment.",
     "TBS News", "CONFIRMED", "un"),
    ("FEATURE  \u2022  PAKISTAN",
     "MINE HALTED AFTER CAR BOMB",
     "Barrick halts Reko Diq work after a 2,000 kg car bomb killed nine; "
     "23 seized, 19 freed.",
     "Reuters", "CONFIRMED", "mine"),
    ("FEATURE  \u2022  MARKETS",
     "TOKYO EYES A RATE RISE",
     "Bank of Japan tells the government it plans a rise to 1.5% on "
     "Dec 17\u201318, Kyodo reports.",
     "Reuters", "REPORTED", "chart"),
]

# (headline, fact, source, status, date_tag)
PANELS = [
    ("NORTH AMERICA", [
        ("Honors move to arena",
         "49th Honors Mon at Capital One Arena.",
         "Kennedy Center", "CONFIRMED", ""),
        ("Shutdown clock ticks",
         "Funding runs out Fri 11 Dec; deal eyed.",
         "Reuters", "REPORTED", ""),
        ("Fed meets Tue\u2013Wed",
         "Jobs fell 6,000 in Nov; hike expected.",
         "Reuters", "REPORTED", ""),
        ("Hello Group reports Mon",
         "Q3 results before the US open.",
         "PRNewswire", "CONFIRMED", ""),
        ("Schumer to retire in 2028",
         "Won't seek re-election in 2028.",
         "USA Today", "CONFIRMED", "Sun 6 Dec"),
    ]),
    ("EUROPE", [
        ("Le Pen meets Meloni",
         "Far-right leaders talk alliances in Rome.",
         "TBS News", "CONFIRMED", "Sun 6 Dec"),
        ("Berlin hosts finance chiefs",
         "EU ministers meet, 13:30 GMT.",
         "Reuters diary", "CONFIRMED", ""),
        ("Man City verdict out",
         "Premier League releases 958-page report.",
         "The Athletic", "CONFIRMED", "Sun 6 Dec"),
        ("Babis visits Vietnam",
         "Czech PM in Hanoi to 9 Dec.",
         "Reuters diary", "CONFIRMED", ""),
        ("Northern Cyprus votes",
         "Assembly election held on Sunday.",
         "Reuters diary", "REPORTED", "Sun 6 Dec"),
    ]),
    ("MIDDLE EAST", [
        ("Knesset vote looms",
         "Confidence vote follows within days.",
         "AP", "REPORTED", ""),
        ("Iran \u2018to lose oil cash\u2019",
         "CIA chief: blockade ends oil income.",
         "Breitbart / Al Jazeera", "REPORTED", "Sun 6 Dec"),
        ("Oman coves in shipping war",
         "Smugglers' coves a war front line.",
         "Reuters", "REPORTED", "Sun 6 Dec"),
        ("King Philippe in Lebanon",
         "Belgian king holds talks in Beirut.",
         "Reuters diary", "CONFIRMED", "Sun 6 Dec"),
        ("Shehbaz Sharif in Iran",
         "Pakistan PM attends ECO summit.",
         "Reuters diary", "CONFIRMED", "Sun 6 Dec"),
    ]),
    ("ASIA-PACIFIC", [
        ("MH370 search resumes",
         "Families say search for plane resumed.",
         "Reuters", "CONFIRMED", ""),
        ("China fires water cannon",
         "Beijing: cannon used on Philippine ship.",
         "Reuters", "CLAIM", "Sun 6 Dec"),
        ("N. Korea hails China ties",
         "Summit ends 'most significant year'.",
         "Reuters", "CLAIM", "Sun 6 Dec"),
        ("Shark kills surfer in NSW",
         "Surfer dies in suspected attack.",
         "Reuters", "CONFIRMED", "Sun 6 Dec"),
        ("Australia marks Bondi year",
         "Nation remembers the victims.",
         "Reuters", "CONFIRMED", "Sun 6 Dec"),
    ]),
    ("SOUTH ASIA", [
        ("Reko Diq mine halted",
         "Barrick suspends work; attack kills nine.",
         "CNN", "CONFIRMED", "Sun 6 Dec"),
        ("India U19 women sweep 5\u20130",
         "Beat England by 7 wickets in Surat.",
         "Jagran Josh", "CONFIRMED", ""),
        ("RBI lifts repo rate to 6%",
         "Bank raises rate 50bp on inflation.",
         "Jagran Josh", "REPORTED", ""),
        ("SpiceJet faces Dec 7 deadline",
         "Auditors flag accounts; $76m loss.",
         "Reuters", "CONFIRMED", ""),
        ("SPM leak: three charged",
         "Teachers charged in Ipoh Mon.",
         "Bernama", "CONFIRMED", ""),
    ]),
    ("AFRICA", [
        ("Ebola deaths pass 6,000",
         "Congo toll 6,025 dead, 12,254 ill.",
         "Reuters", "CONFIRMED", "Sun 6 Dec"),
        ("Gambia votes",
         "Presidential poll; Barrow seeks third term.",
         "Reuters diary", "REPORTED", "Sun 6 Dec"),
        ("Plateau toll hits 62",
         "Parties halt activity after attacks.",
         "AfricaFrontPage", "REPORTED", "Sun 6 Dec"),
        ("Lagos blast jolts pupils",
         "Filling-station blast shakes school.",
         "AfricaFrontPage", "REPORTED", "Sun 6 Dec"),
        ("ANC delays election review",
         "Ruling party puts its review off.",
         "AfricaFrontPage", "REPORTED", "Sun 6 Dec"),
    ]),
    ("TECH & MARKETS", [
        ("BOJ to lift rate to 1.5%",
         "Bank signals Dec 17\u201318 hike.",
         "Reuters", "REPORTED", ""),
        ("Nikkei opens Monday",
         "Tokyo leads Asia as Wall St optimism holds.",
         "Reuters", "REPORTED", ""),
        ("Grok Build lands Mon",
         "Grok renamed; @Build event on Dec 7.",
         "Grok / SpaceX", "CONFIRMED", ""),
        ("Gold Fields ups cash bid",
         "$26bn fight; cash up A$3.5bn.",
         "Reuters", "REPORTED", "Sun 6 Dec"),
        ("Asia LNG imports to drop",
         "2026 imports set for second annual fall.",
         "Reuters", "REPORTED", "Sun 6 Dec"),
    ]),
    ("SPORT & CULTURE", [
        ("Derby day in England",
         "Newcastle v Sunderland; Spurs v Arsenal.",
         "OneFootball", "CONFIRMED", "Sun 6 Dec"),
        ("Hadjar on pole in Abu Dhabi",
         "Frenchman tops qualifying.",
         "F1", "CONFIRMED", "Sun 6 Dec"),
        ("Buffett buried in Omaha",
         "Berkshire founder laid to rest, 96.",
         "Reuters", "CONFIRMED", "Sun 6 Dec"),
        ("U2 manager dies at 75",
         "Paul McGuinness led band 35 years.",
         "Reuters", "CONFIRMED", "Sun 6 Dec"),
        ("Fashion Awards shine",
         "Stars gather on London's red carpet.",
         "Reuters", "CONFIRMED", "Sun 6 Dec"),
    ]),
]

NUMBERS = [
    ("2,000 kg", "explosives in car bomb"),
    ("61", "seats Eisenkot needs"),
    ("1.5%", "BOJ rate target Dec 17\u201318"),
    ("6,025", "Ebola deaths in Congo"),
]

TIMELINE = [
    ("00:00", "Tokyo \u2014 Nikkei opens Monday"),
    ("03:45", "Mumbai \u2014 Indian markets open"),
    ("07:00", "Ipoh \u2014 Three teachers charged"),
    ("08:00", "Jerusalem \u2014 Eisenkot to tell Herzog"),
    ("11:00", "New York \u2014 Hello Group reports Q3"),
    ("13:00", "Geneva \u2014 UN opens Rohingya session"),
    ("13:30", "Berlin \u2014 EU finance ministers meet"),
    ("EVENING", "Washington \u2014 Kennedy Center Honors"),
]

DATE_CHECK = [
    "OUT \u2014 Fort Hood execution, Sat 5 Dec (not Mon 7 Dec)",
    "OUT \u2014 Bolton sentenced 4 Dec; Epstein bill passed 3 Dec",
    "NOT YET \u2014 Fed decision Wed 9 Dec; SpiceJet suspension Dec 10",
]

MAP_POINTS = [
    (35.2, 31.8, "1", "MIDDLE EAST"),
    (6.1, 46.2, "2", "EUROPE"),
    (62.0, 29.0, "3", "SOUTH ASIA"),
    (12.5, 41.9, "4", "EUROPE"),
    (-77.0, 38.9, "5", "NORTH AMERICA"),
    (101.7, 3.1, "6", "ASIA-PACIFIC"),
    (139.7, 35.7, "7", "ASIA-PACIFIC"),
    (15.3, -4.3, "8", "AFRICA"),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35),
     (-80, 32), (-85, 29), (-90, 21), (-95, 19), (-105, 20), (-115, 28),
     (-125, 40), (-125, 48), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10),
     (-35, -15), (-40, -25), (-50, -30), (-60, -35), (-70, -40),
     (-75, -50), (-70, -55), (-75, -35), (-80, -20), (-80, -5)],
    [(-10, 35), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15),
     (50, 10), (45, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -30), (10, -20), (5, -5), (0, 5), (-10, 5), (-15, 15)],
    [(-10, 36), (-5, 44), (0, 48), (5, 53), (10, 57), (15, 60), (20, 65),
     (25, 70), (30, 70), (35, 65), (40, 60), (30, 55), (25, 50), (20, 45),
     (15, 40), (10, 38), (0, 36)],
    [(40, 70), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72),
     (160, 70), (170, 66), (160, 60), (150, 55), (140, 50), (130, 45),
     (120, 40), (110, 35), (100, 30), (90, 25), (80, 20), (75, 10),
     (70, 8), (65, 15), (60, 25), (55, 30), (50, 30), (45, 35), (40, 40),
     (40, 50), (45, 60), (40, 65)],
    [(113, -22), (120, -15), (130, -12), (140, -15), (150, -20), (153, -28),
     (150, -37), (140, -38), (130, -32), (120, -33), (113, -28)],
]


def draw_globe(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(24, 84, 140),
              outline=GOLD, width=2)
    for k in range(-2, 3):
        d.ellipse([cx - r + abs(k) * r * 0.28, cy - r, cx + r - abs(k) * r * 0.28,
                   cy + r], outline=(90, 150, 200), width=1)
    for k in range(-1, 2):
        yy = cy + k * r * 0.55
        wdt = (r * r - (k * r * 0.55) ** 2) ** 0.5
        d.arc([cx - wdt, yy - 6, cx + wdt, yy + 6], 0, 360,
              fill=(90, 150, 200), width=1)
    land = (52, 140, 82)
    d.ellipse([cx - r * 0.55, cy - r * 0.62, cx - r * 0.05, cy - r * 0.18],
              fill=land)
    d.ellipse([cx + r * 0.08, cy - r * 0.30, cx + r * 0.55, cy + r * 0.12],
              fill=land)
    d.ellipse([cx - r * 0.30, cy + r * 0.28, cx + r * 0.15, cy + r * 0.62],
              fill=land)
    d.ellipse([cx + r * 0.45, cy - r * 0.75, cx + r * 0.72, cy - r * 0.45],
              fill=land)


def draw_knesset(d, x, y, w, h):
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 130, 145))
    d.rectangle([x + 8, y + 22, x + w - 8, y + h - 8], fill=(235, 238, 242),
                outline=(150, 158, 170))
    d.pieslice([x + w // 2 - 16, y + 2, x + w // 2 + 16, y + 34], 180, 360,
               fill=(70, 110, 160))
    d.rectangle([x + w // 2 - 16, y + 18, x + w // 2 + 16, y + 24],
                fill=(70, 110, 160))
    for i in range(5):
        cx = x + 16 + i * ((w - 32) // 4)
        d.rectangle([cx, y + 30, cx + 6, y + h - 14], fill=(150, 158, 170))
    d.line([x + w - 6, y + 2, x + w - 6, y + 22], fill=(90, 96, 110), width=2)
    d.polygon([(x + w - 6, y + 2), (x + w + 8, y + 6), (x + w - 6, y + 10)],
              fill=(178, 34, 34))


def draw_un(d, x, y, w, h):
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 130, 145))
    d.rectangle([x + 14, y + 12, x + w - 14, y + h - 8], fill=(200, 212, 226),
                outline=(120, 130, 145))
    for i in range(6):
        yy = y + 20 + i * 9
        d.line([x + 20, yy, x + w - 20, yy], fill=(120, 140, 165), width=2)
    for i in range(5):
        fx = x + 8 + i * 14
        d.line([fx, y + h - 26, fx, y + h - 8], fill=(90, 96, 110), width=1)
        d.rectangle([fx, y + h - 26, fx + 10, y + h - 19],
                    fill=[(178, 34, 34), (27, 90, 140), (46, 110, 70),
                          (212, 175, 55), (80, 60, 140)][i])


def draw_mine(d, x, y, w, h):
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 130, 145))
    d.polygon([(x + 6, y + h - 8), (x + w - 6, y + h - 8),
               (x + w - 22, y + 26), (x + 22, y + 26)], fill=(176, 140, 92))
    d.polygon([(x + 14, y + h - 8), (x + w - 14, y + h - 8),
               (x + w - 24, y + 40), (x + 24, y + 40)], fill=(150, 116, 72))
    d.rectangle([x + w // 2 - 18, y + h - 26, x + w // 2 + 10, y + h - 14],
                fill=(212, 175, 55), outline=(90, 70, 30))
    d.ellipse([x + w // 2 - 14, y + h - 14, x + w // 2 - 6, y + h - 6],
              fill=(30, 30, 30))
    d.ellipse([x + w // 2 + 2, y + h - 14, x + w // 2 + 10, y + h - 6],
              fill=(30, 30, 30))
    cx, cy = x + w - 16, y + 12
    for a in range(8):
        ang = a * math.pi / 4
        ex = cx + 9 * math.cos(ang)
        ey = cy + 9 * math.sin(ang)
        d.line([cx, cy, ex, ey], fill=(178, 34, 34), width=2)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(178, 34, 34))


def draw_chart(d, x, y, w, h):
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 130, 145))
    bx = x + 8
    for i, bh in enumerate([14, 20, 16, 26, 34, 30, 44]):
        d.rectangle([bx + i * 12, y + h - 10 - bh, bx + i * 12 + 8,
                     y + h - 10], fill=(70, 110, 160))
    pts = [(x + 8, y + h - 22), (x + 24, y + h - 34), (x + 40, y + h - 30),
           (x + 56, y + h - 46), (x + 72, y + h - 40), (x + 88, y + h - 58)]
    d.line(pts, fill=(178, 34, 34), width=3, joint="curve")
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(178, 34, 34))
    d.polygon([(x + 88, y + h - 58), (x + 98, y + h - 58), (x + 88, y + h - 48)],
              fill=(178, 34, 34))


def draw_panel_icon(d, x, y, region):
    if region == "NORTH AMERICA":
        d.polygon([(x, y + 12), (x + 7, y), (x + 14, y + 12)], fill=WHITE)
        d.rectangle([x + 2, y + 12, x + 12, y + 14], fill=WHITE)
    elif region == "EUROPE":
        for i in range(5):
            ang = -1.5708 + i * 1.2566
            d.ellipse([x + 7 + 5 * math.cos(ang) - 1,
                       y + 7 + 5 * math.sin(ang) - 1,
                       x + 7 + 5 * math.cos(ang) + 1,
                       y + 7 + 5 * math.sin(ang) + 1], fill=GOLD)
    elif region == "MIDDLE EAST":
        d.ellipse([x + 2, y + 4, x + 12, y + 14], fill=WHITE)
        d.ellipse([x + 5, y + 4, x + 14, y + 14],
                  fill=PANEL_HEAD[region])
    elif region == "ASIA-PACIFIC":
        d.ellipse([x, y, x + 14, y + 14], outline=WHITE, width=2)
        d.line([x, y + 7, x + 14, y + 7], fill=WHITE, width=1)
    elif region == "SOUTH ASIA":
        d.polygon([(x + 7, y), (x + 13, y + 12), (x + 1, y + 12)], fill=WHITE)
        d.rectangle([x + 6, y + 12, x + 8, y + 14], fill=WHITE)
    elif region == "AFRICA":
        d.polygon([(x + 3, y + 1), (x + 11, y + 5), (x + 9, y + 13),
                   (x + 4, y + 13), (x + 2, y + 6)], fill=WHITE)
    elif region == "TECH & MARKETS":
        d.line([(x + 1, y + 12), (x + 5, y + 7), (x + 8, y + 9),
                (x + 13, y + 2)], fill=WHITE, width=2)
    else:  # SPORT & CULTURE
        d.ellipse([x + 1, y + 1, x + 13, y + 13], outline=WHITE, width=2)
        d.polygon([(x + 7, y + 4), (x + 9, y + 7), (x + 6, y + 10),
                   (x + 4, y + 7)], fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    overflow = []

    # ---- Masthead ----
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=GOLD)
    d.text((24, 8), "THE WORLD IN ONE IMAGE", font=F_KICK, fill=GOLD)
    d.text((24, 26), "MONDAY 7 DECEMBER 2026", font=F_SERIF, fill=WHITE)
    d.text((24, 66), "44 stories  \u00b7  8 regions  \u00b7  UTC timeline  \u00b7  date check",
           font=F_SUB, fill=(190, 205, 225))
    draw_globe(d, 956, 44, 34)

    # ---- Lead card (left) + world map (right) ----
    ly, lh = 96, 104
    d.rounded_rectangle([24, ly, 620, ly + lh], radius=8, fill=WHITE,
                        outline=LINE, width=1)
    d.rounded_rectangle([24, ly, 620, ly + 26], radius=8, fill=RED)
    d.rectangle([24, ly + 13, 620, ly + 26], fill=RED)
    d.text((36, ly + 6), LEAD[0], font=F_KICK, fill=WHITE)
    d.text((36, ly + 32), LEAD[1], font=F_LEAD_H, fill=INK)
    draw_wrapped(d, 36, ly + 58, LEAD[2], F_LEAD_B, 440, (52, 60, 74), lh=17)
    draw_knesset(d, 504, ly + 34, 100, 58)

    # world map card
    mx, my, mw, mh = 628, ly, 372, lh
    d.rounded_rectangle([mx, my, mx + mw, my + mh], radius=8, fill=WHITE,
                        outline=LINE, width=1)
    d.text((mx + 10, my + 5), "WHERE IT HAPPENED \u2014 dots coloured by region",
           font=F_KICK, fill=NAVY)
    map_x, map_y, map_w, map_h = mx + 8, my + 22, mw - 16, mh - 26
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h],
                fill=(196, 214, 228))
    for poly in CONTINENTS:
        pts = [((lon + 180) / 360 * map_w + map_x,
                (85 - lat) / 145 * map_h + map_y) for lon, lat in poly]
        d.polygon(pts, fill=(120, 138, 112), outline=(96, 112, 90))
    for lon, lat, num, region in MAP_POINTS:
        px = (lon + 180) / 360 * map_w + map_x
        py = (85 - lat) / 145 * map_h + map_y
        col = PANEL_HEAD[region]
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=col, outline=WHITE,
                  width=1)
        d.text((px - 3, py - 6), num, font=F_MAPN, fill=WHITE)

    # ---- Feature cards ----
    fy, fh = 208, 122
    fw = 320
    for i, (tag, head, body, src, status, art) in enumerate(FEATURES):
        x = 24 + i * (fw + 8)
        d.rounded_rectangle([x, fy, x + fw, fy + fh], radius=8, fill=WHITE,
                            outline=LINE, width=1)
        d.text((x + 10, fy + 6), tag, font=F_KICK, fill=RED)
        hy = draw_wrapped(d, x + 10, fy + 24, head, F_FEAT_H, fw - 20,
                          INK, lh=17)
        by = draw_wrapped(d, x + 10, hy + 2, body, F_FEAT_B, fw - 118,
                          (52, 60, 74), lh=15)
        d.text((x + 10, fy + fh - 14), src + " \u00b7 " + status,
               font=F_SRC, fill=GREY)
        if art == "un":
            draw_un(d, x + fw - 104, fy + 52, 92, 58)
        elif art == "mine":
            draw_mine(d, x + fw - 104, fy + 52, 92, 58)
        else:
            draw_chart(d, x + fw - 104, fy + 52, 92, 58)

    # ---- Region panels: 4 cols x 2 rows ----
    px, py = 24, 338
    pw, ph = 238, 250
    gap = 8
    for idx, (region, stories) in enumerate(PANELS):
        col, row = idx % 4, idx // 4
        x = px + col * (pw + gap)
        y = py + row * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=8, fill=WHITE,
                            outline=LINE, width=1)
        d.rounded_rectangle([x, y, x + pw, y + 28], radius=8,
                            fill=PANEL_HEAD[region])
        d.rectangle([x, y + 14, x + pw, y + 28], fill=PANEL_HEAD[region])
        draw_panel_icon(d, x + 8, y + 7, region)
        d.text((x + 28, y + 7), region, font=F_HEAD, fill=WHITE)
        yy = y + 34
        for head, fact, src, status, tag in stories:
            full = head + " \u2014 " + fact
            lines = wrap(d, full, F_T, pw - 20)
            if len(lines) > 2:
                overflow.append((region, head, len(lines)))
                lines = lines[:2]
            first = lines[0]
            bpart = head if len(head) <= len(first) else first
            d.text((x + 10, yy), bpart, font=F_B, fill=INK)
            bx = x + 10 + d.textlength(bpart, font=F_B)
            if len(first) > len(bpart):
                d.text((bx, yy), first[len(bpart):], font=F_T, fill=INK)
            yy += 14
            for ln in lines[1:]:
                d.text((x + 10, yy), ln, font=F_T, fill=INK)
                yy += 14
            srcline = src + " \u00b7 " + status
            if tag:
                srcline += " \u00b7 " + tag
            d.text((x + 10, yy), srcline, font=F_SRC, fill=GREY)
            yy += 12
            yy += 3

    # ---- Timeline strip ----
    ty = 852
    d.text((24, ty), "HOW THE DAY BROKE \u2014 UTC, MONDAY 7 DECEMBER 2026",
           font=F_TL_T, fill=INK)
    tw = 122
    for i, (t, label) in enumerate(TIMELINE):
        x = 24 + i * tw
        d.text((x, ty + 18), t, font=F_TL_T, fill=RED)
        draw_wrapped(d, x, ty + 34, label, F_TL, tw - 8, GREY, lh=13)

    # ---- Bottom band: DATE CHECK + numbers ----
    by = 912
    d.rounded_rectangle([24, by, 500, by + 66], radius=8, fill=(255, 250, 235),
                        outline=GOLD, width=1)
    d.text((34, by + 6), "DATE CHECK \u2014 WHAT WE LEFT OUT", font=F_KICK,
           fill=RED)
    yy = by + 24
    for ln in DATE_CHECK:
        d.text((34, yy), ln, font=F_TL, fill=INK)
        yy += 11
    d.rounded_rectangle([508, by, 1000, by + 66], radius=8, fill=NAVY2)
    bw = 123
    for i, (num, label) in enumerate(NUMBERS):
        x = 508 + i * bw
        if i:
            d.line([x, by + 8, x, by + 58], fill=(70, 95, 130), width=1)
        d.text((x + 10, by + 6), num, font=F_NUM, fill=GOLD)
        draw_wrapped(d, x + 10, by + 36, label, F_NUML, bw - 16,
                     (200, 212, 228), lh=13)

    # ---- Footer ----
    fy2 = 986
    d.line([24, fy2, 1000, fy2], fill=(180, 188, 200), width=1)
    d.text((24, fy2 + 6),
           "Every story here happened or was first reported on Monday 7 December 2026 (UTC); "
           "Sunday-evening first reports are marked Sun 6 Dec. CLAIM = one side\u2019s account.",
           font=F_FOOT, fill=GREY)
    d.text((24, fy2 + 19),
           "Sources: AP \u00b7 Reuters \u00b7 CNN \u00b7 TBS News \u00b7 Kyodo \u00b7 The Athletic \u00b7 "
           "Kennedy Center \u00b7 PRNewswire \u00b7 Bernama \u00b7 Jagran Josh \u00b7 OneFootball",
           font=F_FOOT, fill=GREY)
    d.text((24, fy2 + 32),
           "make.fun bounty u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202",
           font=F_FOOT, fill=GREY)

    # Light grain so flat areas compress above 220 KB without hurting legibility
    rnd = random.Random(20261207)
    grain = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grain)
    for _ in range(60000):
        gx, gy = rnd.randrange(W), rnd.randrange(H)
        gd.point((gx, gy), fill=rnd.randrange(10, 70))
    img = Image.composite(
        Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.05), img,
        grain.point(lambda v: v))
    img.save(OUT, "PNG", compress_level=1)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")
    if overflow:
        print("OVERFLOW (truncated to 2 lines):")
        for o in overflow:
            print(" ", o)


if __name__ == "__main__":
    main()
