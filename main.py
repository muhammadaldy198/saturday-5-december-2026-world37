#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Saturday 5 December 2026.
A deterministic 1024x1024 illustrated front page: 29 stories
(3 leads, 10 illustrated cards, 16 briefs), a world-map strip
with labelled pins, an IN NUMBERS strip and a date-check strip.
Drawn entirely with PIL flat shapes; no external assets.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 240, 220)
CARD = (255, 250, 235)
NAVY = (20, 33, 61)
INK = (34, 36, 42)
RUST = (184, 74, 43)
GOLD = (201, 148, 44)
TEAL = (38, 102, 110)
SKY = (183, 205, 219)
SAND = (232, 213, 170)
MUTED = (96, 92, 82)
LINE = (176, 164, 138)

SERIF_B = ["/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]
SERIF = ["/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]
SANS_B = ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
SANS = ["/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def font(size, serif=False, bold=False):
    paths = (SERIF_B if bold else SERIF) if serif else (SANS_B if bold else SANS)
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, fnt, max_w, fill, leading):
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- scenes
def P(x, y, w, h, fx, fy):
    return (x + fx * w, y + fy * h)


def scene(d, kind, x, y, w, h):
    """One flat, bold, consistent-style illustration inside the box."""
    bg = {"jet": SKY, "drum": SAND, "fort": (222, 196, 160), "kyiv": (196, 205, 216),
          "mine": (216, 199, 168), "atom": NAVY, "tunnel": (52, 50, 56),
          "coin": (238, 226, 196), "boat": (168, 196, 205), "crowd": (230, 214, 182),
          "plane": SKY, "chart": (240, 233, 210), "ballot": (214, 224, 205)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=bg)

    if kind == "jet":
        d.ellipse([x + .86 * w, y + .07 * h, x + .86 * w + .34 * h, y + .41 * h], fill=GOLD)
        d.rectangle([x, y + .68 * h, x + w, y + h], fill=TEAL)          # sea
        for i in range(6):                                                # wave ticks
            wx = x + (.06 + .16 * i) * w
            d.arc([wx, y + .74 * h, wx + .09 * w, y + .86 * h], 180, 360, fill=PAPER, width=3)
        for i in range(5):                                                # smoke trail
            r = 4 + i * 2.2
            cx, cy = x + (.16 + .075 * i) * w, y + (.14 + .07 * i) * h
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 240, 238))
        jet = [P(x, y, w, h, .44, .52), P(x, y, w, h, .72, .34), P(x, y, w, h, .80, .38),
               P(x, y, w, h, .62, .52), P(x, y, w, h, .66, .66), P(x, y, w, h, .54, .60),
               P(x, y, w, h, .46, .66)]
        d.polygon(jet, fill=NAVY)                                         # F-16 silhouette
        d.polygon([P(x, y, w, h, .44, .52), P(x, y, w, h, .40, .38),
                   P(x, y, w, h, .50, .50)], fill=RUST)                  # tail fin
        bx, by = x + .66 * w, y + .80 * h                                 # drone boat
        d.polygon([(bx, by), (bx + .24 * w, by), (bx + .19 * w, by + .13 * h),
                   (bx + .05 * w, by + .13 * h)], fill=RUST)
        d.line([bx + .12 * w, by, bx + .12 * w, by - .20 * h], fill=NAVY, width=4)
        d.ellipse([bx + .09 * w, by - .27 * h, bx + .15 * w, by - .19 * h], fill=NAVY)
        d.line([bx - .10 * w, by + .10 * h, bx, by + .10 * h], fill=PAPER, width=3)

    elif kind == "drum":
        for i, c in enumerate([(178, 34, 52), (255, 250, 235), (36, 70, 140),
                               (255, 250, 235), (58, 122, 64)]):         # flag stripes
            d.rectangle([x, y + i * h / 5, x + .16 * w, y + (i + 1) * h / 5], fill=c)
        dx, dw, dy, dh = x + .38 * w, .34 * w, y + .30 * h, .62 * h      # ballot drum
        d.rectangle([dx, dy, dx + dw, dy + dh], fill=(36, 70, 140))
        d.rectangle([dx, dy + .34 * dh, dx + dw, dy + .55 * dh], fill=RUST)
        d.rectangle([dx, dy + .72 * dh, dx + dw, dy + dh], fill=(58, 122, 64))
        d.ellipse([dx, dy - .09 * h, dx + dw, dy + .09 * h], fill=(240, 240, 238),
                  outline=NAVY, width=3)
        d.ellipse([dx + .38 * dw, dy - .035 * h, dx + .62 * dw, dy + .035 * h], fill=NAVY)
        for fx, fy, c in [(.30, .16, GOLD), (.47, .07, RUST), (.63, .15, TEAL),
                          (.55, .20, GOLD), (.84, .30, RUST), (.88, .52, GOLD),
                          (.84, .74, TEAL)]:                              # marbles
            r = .030 * w
            d.ellipse([x + fx * w - r, y + fy * h - r, x + fx * w + r, y + fy * h + r],
                      fill=c, outline=NAVY, width=2)

    elif kind == "fort":
        d.rectangle([x, y + .78 * h, x + w, y + h], fill=(150, 116, 78))  # ground
        fx0, fy0, fw, fh = x + .14 * w, y + .34 * h, .72 * w, .46 * h    # fort wall
        d.rectangle([fx0, fy0, fx0 + fw, fy0 + fh], fill=(196, 158, 110))
        for i in range(7):                                                # battlements
            bx = fx0 + i * fw / 7
            d.rectangle([bx + 3, fy0 - .13 * h, bx + fw / 7 - 3, fy0], fill=(196, 158, 110))
        d.rectangle([x + .44 * w, y + .55 * h, x + .56 * w, y + .80 * h], fill=NAVY)  # gate
        cx, cy, r = x + .50 * w, y + .30 * h, .15 * h                    # lone star
        star = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * .45
            star.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        d.polygon(star, fill=RUST)
        d.line([x + .80 * w, y + .80 * h, x + .80 * w, y + .14 * h], fill=NAVY, width=4)
        d.rectangle([x + .80 * w, y + .14 * h, x + .95 * w, y + .30 * h], fill=NAVY)
        d.rectangle([x + .80 * w, y + .22 * h, x + .95 * w, y + .30 * h], fill=RUST)

    elif kind == "kyiv":
        for i, (fx, fh) in enumerate([(.04, .52), (.20, .68), (.38, .44),
                                      (.56, .62), (.74, .48), (.88, .58)]):
            bx = x + fx * w
            d.rectangle([bx, y + (1 - fh) * h, bx + .13 * w, y + h], fill=NAVY)
            for r in range(3):
                for c in range(2):
                    d.rectangle([bx + (.025 + .05 * c) * w, y + (1 - fh + .08 + .13 * r) * h,
                                 bx + (.05 + .05 * c) * w, y + (1 - fh + .15 + .13 * r) * h],
                                fill=GOLD)
        pts = [(x + (.06 + .05 * i) * w, y + (.30 - .20 * math.sin(i / 11 * math.pi)) * h)
               for i in range(12)]                                        # missile arc
        for i in range(0, 11, 2):
            d.line([pts[i], pts[i + 1]], fill=RUST, width=4)
        ex, ey = x + .66 * w, y + .30 * h                                 # burst
        for a in range(8):
            ang = a * math.pi / 4
            d.line([ex, ey, ex + .09 * w * math.cos(ang), ey + .16 * h * math.sin(ang)],
                   fill=RUST, width=5)
        d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=GOLD)

    elif kind == "mine":
        d.polygon([P(x, y, w, h, 0, 1), P(x, y, w, h, .34, .18), P(x, y, w, h, .62, 1)],
                  fill=(150, 116, 78))
        d.polygon([P(x, y, w, h, .42, 1), P(x, y, w, h, .72, .30), P(x, y, w, h, 1, 1)],
                  fill=(122, 92, 60))
        d.polygon([P(x, y, w, h, .27, .34), P(x, y, w, h, .34, .18), P(x, y, w, h, .41, .34)],
                  fill=PAPER)                                             # snow cap
        d.pieslice([x + .24 * w, y + .58 * h, x + .46 * w, y + 1.02 * h], 180, 360, fill=INK)
        d.rectangle([x + .24 * w, y + .80 * h, x + .46 * w, y + h], fill=INK)  # mine mouth
        hx = x + .68 * w                                                  # headframe
        d.line([hx, y + h, hx + .08 * w, y + .42 * h], fill=NAVY, width=5)
        d.line([hx + .18 * w, y + h, hx + .08 * w, y + .42 * h], fill=NAVY, width=5)
        d.line([hx + .02 * w, y + .72 * h, hx + .15 * w, y + .72 * h], fill=NAVY, width=4)
        d.ellipse([hx + .05 * w, y + .36 * h, hx + .11 * w, y + .48 * h], fill=RUST)

    elif kind == "atom":
        cx, cy = x + .5 * w, y + .5 * h
        for tilt in (0, 60, 120):                                         # electron orbits
            pts = []
            for i in range(49):
                t = i / 48 * 2 * math.pi
                ex, ey = .42 * math.cos(t), .16 * math.sin(t)
                a = math.radians(tilt)
                pts.append((cx + (ex * math.cos(a) - ey * math.sin(a)) * w,
                            cy + (ex * math.sin(a) + ey * math.cos(a)) * h))
            d.line(pts, fill=SKY, width=3)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=RUST)        # nucleus
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=GOLD)

    elif kind == "tunnel":
        d.pieslice([x + .16 * w, y + .06 * h, x + .84 * w, y + 1.30 * h], 180, 360,
                   fill=(24, 24, 28))                                     # tunnel arch
        d.rectangle([x + .16 * w, y + .68 * h, x + .84 * w, y + h], fill=(24, 24, 28))
        d.polygon([P(x, y, w, h, .38, 1), P(x, y, w, h, .47, .72),
                   P(x, y, w, h, .53, .72), P(x, y, w, h, .62, 1)], fill=(90, 90, 96))
        for fx, fh, c in [(.50, .62, RUST), (.42, .46, (224, 122, 44)),
                          (.58, .50, (224, 122, 44)), (.50, .40, GOLD)]:  # flames
            d.polygon([(x + (fx - .07) * w, y + .74 * h), (x + fx * w, y + (.74 - fh) * h),
                       (x + (fx + .07) * w, y + .74 * h)], fill=c)
        d.rectangle([x + .36 * w, y + .74 * h, x + .64 * w, y + .88 * h], fill=NAVY)  # truck
        for fx in (.41, .57):
            d.ellipse([x + fx * w - 6, y + .86 * h, x + fx * w + 6, y + .86 * h + 12],
                      fill=INK)

    elif kind == "coin":
        cx, cy, r = x + .42 * w, y + .50 * h, .34 * h
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(150, 108, 26), width=4)
        fnt = font(int(r * 1.15), serif=True, bold=True)
        tw = d.textlength("B", font=fnt)
        d.text((cx - tw / 2, cy - r * .62), "B", font=fnt, fill=NAVY)
        d.line([x + .62 * w, y + .22 * h, x + .80 * w, y + .58 * h], fill=RUST, width=9)
        d.polygon([P(x, y, w, h, .70, .62), P(x, y, w, h, .92, .62),
                   P(x, y, w, h, .81, .86)], fill=RUST)                  # down arrowhead

    elif kind == "boat":
        d.rectangle([x, y + .62 * h, x + w, y + h], fill=TEAL)
        for i in range(5):
            wx = x + (.04 + .19 * i) * w
            d.arc([wx, y + .70 * h, wx + .14 * w, y + .88 * h], 180, 360, fill=PAPER, width=3)
        d.polygon([P(x, y, w, h, .22, .58), P(x, y, w, h, .78, .44),
                   P(x, y, w, h, .68, .66), P(x, y, w, h, .34, .74)], fill=RUST)  # hull
        d.line([x + .50 * w, y + .52 * h, x + .44 * w, y + .12 * h], fill=NAVY, width=5)
        d.polygon([P(x, y, w, h, .44, .14), P(x, y, w, h, .44, .48),
                   P(x, y, w, h, .64, .46)], fill=PAPER)                 # sail

    elif kind == "crowd":
        for fx, c in [(.18, GOLD), (.50, (58, 122, 64)), (.82, GOLD)]:    # flags
            d.line([x + fx * w, y + .62 * h, x + fx * w, y + .10 * h], fill=NAVY, width=4)
            d.polygon([(x + fx * w, y + .10 * h), (x + (fx + .16) * w, y + .18 * h),
                       (x + fx * w, y + .28 * h)], fill=c)
        for row, fy in enumerate((.66, .84)):                             # crowd heads
            for i in range(7):
                cx = x + (.08 + .14 * i + .05 * row) * w
                r = .055 * w
                d.ellipse([cx - r, y + fy * h - r, cx + r, y + fy * h + r],
                          fill=NAVY if (i + row) % 3 else RUST)
                d.rectangle([cx - r, y + fy * h + r * .7, cx + r, y + h],
                            fill=NAVY if (i + row) % 3 else RUST)

    elif kind == "plane":
        for i, fh in enumerate((.30, .42, .26, .38, .30)):                # rooftops
            bx = x + i * .2 * w
            d.rectangle([bx + 2, y + (1 - fh) * h, bx + .2 * w - 2, y + h], fill=NAVY)
        d.polygon([P(x, y, w, h, .18, .30), P(x, y, w, h, .62, .16),
                   P(x, y, w, h, .78, .20), P(x, y, w, h, .44, .34),
                   P(x, y, w, h, .48, .46), P(x, y, w, h, .36, .40),
                   P(x, y, w, h, .24, .44)], fill=RUST)                  # plane
        for fx, fy in [(.30, .52), (.46, .60), (.62, .50), (.74, .62), (.38, .70)]:
            d.polygon([(x + fx * w, y + fy * h), (x + (fx + .07) * w, y + (fy + .03) * h),
                       (x + (fx + .05) * w, y + (fy + .13) * h),
                       (x + (fx - .02) * w, y + (fy + .10) * h)],
                      fill=PAPER, outline=NAVY)                          # leaflets

    elif kind == "chart":
        d.line([x + .12 * w, y + .12 * h, x + .12 * w, y + .86 * h], fill=NAVY, width=4)
        d.line([x + .12 * w, y + .86 * h, x + .94 * w, y + .86 * h], fill=NAVY, width=4)
        for i, fh in enumerate((.58, .50, .42, .30, .16)):                # falling bars
            bx = x + (.20 + .15 * i) * w
            d.rectangle([bx, y + (.86 - fh) * h, bx + .10 * w, y + .86 * h],
                        fill=TEAL if i < 4 else RUST)
        pts = [(x + (.25 + .15 * i) * w, y + (.24 + .13 * i) * h) for i in range(5)]
        d.line(pts, fill=RUST, width=5)                                   # plunge line

    elif kind == "ballot":
        d.rectangle([x + .40 * w, y + .10 * h, x + .60 * w, y + .46 * h],
                    fill=PAPER, outline=NAVY, width=3)                    # ballot paper
        d.line([x + .45 * w, y + .30 * h, x + .50 * w, y + .38 * h], fill=TEAL, width=5)
        d.line([x + .50 * w, y + .38 * h, x + .57 * w, y + .20 * h], fill=TEAL, width=5)
        d.polygon([P(x, y, w, h, .24, .52), P(x, y, w, h, .76, .52),
                   P(x, y, w, h, .70, .92), P(x, y, w, h, .30, .92)], fill=NAVY)  # box
        d.rectangle([x + .38 * w, y + .48 * h, x + .62 * w, y + .56 * h], fill=RUST)


# ---------------------------------------------------------------- layout
LEADS = [
    ("1 - MIDDLE EAST", "F-16 DOWN NEAR HORMUZ", "jet",
     'US jet crashes off Oman; pilot rescued by drone boat, "in good shape". Cause unknown.'),
    ("2 - WEST AFRICA", "THE GAMBIA VOTES", "drum",
     "Marble ballots drop into painted drums as President Barrow seeks a third term. Seven candidates stand."),
    ("3 - UNITED STATES", "FORT HOOD EXECUTION SET", "fort",
     "Firing squad to execute Nidal Hasan, who killed 13 in 2009 - first US military execution since 1961. Supreme Court won't block."),
]
CARDS = [
    ("4 - UKRAINE", "KYIV STRUCK AGAIN", "kyiv", "Russian attack kills 2, wounds 11 or more."),
    ("5 - PAKISTAN", "HOSTAGES AT REKO DIQ", "mine",
     "Separatists seize 30 at Barrick mine, incl. 2 Australians."),
    ("6 - RUSSIA", "BLAST AT SAROV", "atom",
     "Explosion at nuclear research centre kills 5; officials say no radiation threat."),
    ("7 - CHINA", "TUNNEL FIRE KILLS 26", "tunnel",
     "Truck fire in Fujian; most victims died from smoke."),
    ("8 - MARKETS", "BITCOIN FALLS TO $45,194", "coin",
     "Down 12.2% in 24h, below $50,000, on AI encryption fears."),
    ("9 - TUNISIA", "BOAT SINKS OFF TUNISIA", "boat",
     "23 dead, incl. 4 children; 15 people rescued."),
    ("10 - LEBANON", 'BEIRUT "DAY OF RAGE"', "crowd",
     "Hezbollah clashes with the army over disarmament."),
    ("11 - CUBA", "LEAFLETS OVER HAVANA", "plane",
     "Plane drops calls for free elections over the capital."),
    ("12 - US ECONOMY", "US JOBS SHOCK: -6,000", "chart",
     "November vs +90,000 expected; Nasdaq -2.37%, Nvidia plunges."),
    ("13 - SOUTH SUDAN", "SOUTH SUDAN REGISTERS", "ballot",
     "Voter registration closes at 3,161 centres."),
]
BRIEFS = [
    ("WALTZ:", "Mike Waltz named White House press secretary from Jan 1."),
    ("BOLTON:", "John Bolton sentenced to 6 months over classified documents."),
    ("NVIDIA:", 'Jensen Huang says "I don\'t know" 250+ times in hearing.'),
    ("LAGARDE:", "Christine Lagarde elected World Economic Forum chair."),
    ("FAKE CALL:", "France/UK denounce Moscow's fake Macron-Burnham call."),
    ("TALKS OFFER:", "Pakistan PM offers to host US-Iran talks."),
    ("SAN ANTONIO:", "ICE agent shoots man, left in critical condition."),
    ("HOLIDAY PARDON:", "Trump pardons Billie Holiday posthumously."),
    ("TSMC:", "Pledges another $100B for US chipmaking."),
    ("CANADA:", "Abandons climate targets under Carney."),
    ("PAPUA:", "Police protect 4,000 residents after Jayapura riot."),
    ("MALANG:", "Bullying death sparks riots and debate in Indonesia."),
    ("MEASLES:", "US cases highest since 1991."),
    ("CHEETAH CUBS:", "Botswana-born cheetah births 4 cubs in India."),
    ("BILLIONAIRES:", "Pass 3,000; wealth near $20 trillion."),
    ("YEN:", "Slips to 161.17 per dollar."),
]
NUMBERS = [
    ("$45,194", "Bitcoin, -12.2% in 24h"),
    ("26", "dead in Fujian tunnel fire"),
    ("30", "hostages at Reko Diq mine"),
    ("3,161", "South Sudan registration centres"),
    ("40%", "Hormuz traffic vs normal"),
]
# (label, lon, lat, label dx, label dy, anchor)
PINS = [
    ("Fort Hood", -97.7, 31.1, -6, -20, "ra"),
    ("Havana", -82.4, 23.1, 8, 2, "la"),
    ("Gambia", -15.5, 13.4, -8, 4, "ra"),
    ("Tunisia", 10.2, 36.8, -10, -20, "ra"),
    ("Kyiv", 30.5, 50.4, -4, -21, "ra"),
    ("Beirut", 35.5, 33.9, -12, 6, "ra"),
    ("Sarov", 43.3, 54.9, 7, -20, "la"),
    ("Hormuz", 56.5, 26.5, 2, 8, "la"),
    ("Reko Diq", 66.0, 29.0, 6, -19, "la"),
    ("Fujian", 118.0, 26.0, 7, -20, "la"),
]
# Simplified continent outlines as (lon, lat) polygons.
LAND = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42), (-74, 39), (-76, 35),
     (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22),
     (-94, 18), (-90, 21), (-87, 21), (-88, 16), (-83, 9), (-79, 9), (-83, 15),
     (-92, 15), (-97, 16), (-105, 20), (-110, 24), (-114, 30), (-117, 33),
     (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -15),
     (-48, -26), (-52, -33), (-58, -39), (-65, -45), (-68, -52), (-71, -54),
     (-74, -48), (-73, -40), (-71, -30), (-70, -20), (-75, -15), (-80, -5), (-80, 1)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28),
     (38, 22), (43, 12), (51, 12), (48, 5), (42, -5), (40, -15), (36, -22),
     (33, -27), (26, -34), (19, -35), (15, -27), (12, -18), (13, -10), (9, -2),
     (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 43), (-2, 44), (-5, 48), (0, 50), (5, 53), (8, 55), (8, 57), (18, 56),
     (21, 60), (25, 60), (30, 60), (28, 66), (32, 70), (45, 68), (60, 69),
     (75, 72), (95, 76), (115, 73), (135, 72), (155, 70), (170, 67), (178, 65),
     (170, 60), (158, 52), (142, 50), (140, 40), (135, 35), (129, 33), (122, 31),
     (120, 25), (110, 20), (108, 12), (104, 8), (100, 6), (98, 10), (94, 17),
     (89, 22), (86, 20), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25),
     (57, 27), (52, 26), (50, 29), (48, 30), (44, 29), (43, 12), (39, 21),
     (35, 29), (36, 36), (30, 36), (27, 37), (23, 36), (19, 42), (15, 40),
     (12, 44), (7, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25),
     (151, -20), (146, -19), (143, -15), (142, -11), (141, -13), (136, -12),
     (132, -11), (126, -14), (122, -17), (117, -20)],
]


def card(d, x, y, w, h, tag, headline, kind, deck, lead=False):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=2)
    ih = 98 if lead else 50
    scene(d, kind, x + 2, y + 2, w - 4, ih)
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=2)
    ty = y + ih + 7
    d.text((x + 10, ty), tag, font=font(13, bold=True), fill=RUST)
    ty += 16
    hf = font(21 if lead else 16, serif=True, bold=True)
    ty = text_block(d, x + 10, ty, headline, hf, w - 20, NAVY, 23 if lead else 18)
    ty += 2
    text_block(d, x + 10, ty, deck, font(14 if lead else 13), w - 20, INK,
               17 if lead else 15)


def brief(d, x, y, w, num, prefix, body):
    """Number + bold prefix + regular body, wrapped as one paragraph."""
    f_b, f_r = font(13, bold=True), font(13)
    tokens = [(f"{num} ", font(13, bold=True), RUST)]
    tokens += [(t + " ", f_b, NAVY) for t in prefix.split()]
    tokens += [(t + " ", f_r, INK) for t in body.split()]
    cx, cy = x, y
    for tok, fnt, fill in tokens:
        tw = d.textlength(tok, font=fnt)
        if cx + tw > x + w and cx > x:
            cx, cy = x, cy + 16
        d.text((cx, cy), tok, font=fnt, fill=fill)
        cx += tw


def build():
    # Grid first, stories second: every block below sits on fixed rows so nothing can drift.
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 24                      # page margin
    uw = W - 2 * m              # usable width = 976
    d.rectangle([6, 6, W - 7, H - 7], outline=NAVY, width=3)

    # --- masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(54, serif=True, bold=True)
    d.text(((W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=NAVY)
    date = "Saturday 5 December 2026"
    df = font(27, serif=True, bold=True)
    d.text((m, 72), date, font=df, fill=RUST)
    sub = "29 STORIES · 6 CONTINENTS · 13 SCENES"
    sf = font(16, bold=True)
    d.text((W - m - d.textlength(sub, font=sf), 80), sub, font=sf, fill=NAVY)
    d.line([m, 106, W - m, 106], fill=NAVY, width=3)
    d.line([m, 111, W - m, 111], fill=RUST, width=1)

    # --- date-check strip
    d.rectangle([m, 116, W - m, 142], fill=NAVY)
    strip = "Every story happened or was first reported on Saturday 5 December 2026"
    stf = font(16, bold=True)
    d.text(((W - d.textlength(strip, font=stf)) / 2, 121), strip, font=stf, fill=PAPER)

    # --- 3 leads
    gap = 12
    lw = (uw - 2 * gap) / 3
    for i, (tag, head, kind, deck) in enumerate(LEADS):
        card(d, m + i * (lw + gap), 150, lw, 228, tag, head, kind, deck, lead=True)

    # --- 10 illustrated cards, 5 x 2
    cw = (uw - 4 * 8) / 5
    for i, (tag, head, kind, deck) in enumerate(CARDS):
        cx = m + (i % 5) * (cw + 8)
        cy = 384 + (i // 5) * (160 + 6)
        card(d, cx, cy, cw, 160, tag, head, kind, deck)

    # --- 16 briefs, 4 x 4
    hy = 720
    d.text((m, hy), "ALSO TODAY - 16 BRIEFS", font=font(14, bold=True), fill=RUST)
    d.line([m + 196, hy + 9, W - m, hy + 9], fill=LINE, width=2)
    bw = (uw - 3 * 16) / 4
    for i, (prefix, body) in enumerate(BRIEFS):
        bx = m + (i % 4) * (bw + 16)
        by = 742 + (i // 4) * 34
        brief(d, bx, by, bw, 14 + i, prefix, body)
        if i % 4:
            d.line([bx - 8, by + 2, bx - 8, by + 30], fill=LINE, width=1)

    # --- bottom strip: world map (left) + IN NUMBERS (right)
    by0, bh = 882, 122
    map_w = 600
    d.rectangle([m, by0, m + map_w, by0 + bh], fill=(190, 212, 224), outline=LINE, width=2)
    d.text((m + 10, by0 + 6), "WHERE IT HAPPENED", font=font(13, bold=True), fill=NAVY)

    def proj(lon, lat):
        px = m + 8 + (lon + 170) / 360 * (map_w - 16)
        py = by0 + 22 + (72 - lat) / 114 * (bh - 26)
        return px, min(py, by0 + bh - 3)

    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(216, 188, 128),
                  outline=(138, 120, 82))
    pf = font(13, bold=True)
    for label, lon, lat, dx, dy, anchor in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RUST, outline=PAPER, width=1)
        tx, ty = px + dx, py + dy
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):   # cream halo
            d.text((tx + ox, ty + oy), label, font=pf, fill=PAPER, anchor=anchor)
        d.text((tx, ty), label, font=pf, fill=NAVY, anchor=anchor)

    nx = m + map_w + 12
    nw = W - m - nx
    d.rectangle([nx, by0, nx + nw, by0 + bh], fill=NAVY)
    d.text((nx + 12, by0 + 7), "IN NUMBERS", font=font(15, bold=True), fill=GOLD)
    ny = by0 + 30
    for value, label in NUMBERS:
        vf = font(16, serif=True, bold=True)
        d.text((nx + 12, ny), value, font=vf, fill=PAPER)
        d.text((nx + 92, ny + 2), label, font=font(13), fill=(220, 224, 235))
        ny += 18
    return img


def main():
    img = build()
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"))
    try:
        os.makedirs("/output", exist_ok=True)
        img.save("/output/entry.png")
    except OSError:
        pass    # local run without /output: the beside-script copy stands


if __name__ == "__main__":
    main()
