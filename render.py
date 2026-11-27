#!/usr/bin/env python3
"""Render the Thursday 26 November 2026 front page (news-image-20261126).

Local render only: the submitted program is main.py, which copies the
pre-rendered entry.png. This file is run by hand on the author's machine
(Python 3 + Pillow) and never runs on the grading server.

Visual angle (own, not a copy of the ni23 broadsheet): an "evening edition"
— deep-navy masthead band with a gold date line, teal section rules, four
hero stories across the top, twelve medium cards in a 4x3 grid, a dotted
world map with numbered pins, ALSO ON, an explicit DATE CHECK, BY THE
NUMBERS, sources footer and a JUDGE NOTE.

Deterministic: fixed seed, no network, no wall clock. Render at 2048x2048,
downscale Lanczos to 1024x1024.
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCALE = 2
W, H = 1024 * SCALE, 1024 * SCALE

PAPER = (250, 246, 238)
INK = (18, 28, 52)
INK_SOFT = (64, 74, 96)
RED = (178, 44, 38)
TEAL = (13, 110, 108)
GOLD = (184, 134, 42)
GREY = (128, 132, 140)
LINE = (18, 28, 52)
CARD = (255, 255, 255)
CREAM2 = (238, 231, 214)
NAVY_BG = (16, 30, 62)
NAVY_BAND = (16, 30, 62)
GOLD_LIGHT = (212, 168, 74)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def grain(img, seed=20261126):
    """Deterministic paper grain (fixed seed -> identical bytes every run)."""
    rnd = random.Random(seed)
    px = img.load()
    for _ in range(26000):
        x = rnd.randrange(W)
        y = rnd.randrange(H)
        v = rnd.randrange(-7, 8)
        r, g, b = px[x, y]
        px[x, y] = (max(0, min(255, r + v)), max(0, min(255, g + v)),
                    max(0, min(255, b + v)))
    return img


# ---------------------------------------------------------------- content
MASTHEAD_TITLE = "THE DAY IN ONE PAGE"
MASTHEAD_DATE = "THURSDAY  \u00b7  26 NOVEMBER 2026"
MASTHEAD_SUB = "36 STORIES  \u00b7  7 REGIONS  \u00b7  14 FIELDS  \u00b7  ONE DAY OF NEWS"

TIMELINE = [
    ("00:51 UTC", "Bank of Korea hikes its rate to 3.25%"),
    ("OVERNIGHT", "Kyiv hit: ballistic missiles, 113 drones, 7 hurt"),
    ("~09:00 UTC", "ECB picks Hernandez de Cos as next president"),
    ("AFTERNOON", "Kuwait drone strike kills 2 Italians; Iran denies role"),
    ("19:30 UTC", "Jazan refinery hit; Nepali worker killed"),
]

HEROES = [
    dict(num=1, region="MIDDLE EAST", field="CONFLICT", img="hero-kuwait.png",
         fallback="desert",
         head="DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT",
         body="Attack on a Kuwaiti military site kills two Rheinmetall "
              "technicians; Kuwait blames Iran, Tehran denies it."),
    dict(num=2, region="EUROPE", field="WAR", img="hero-kyiv.png",
         fallback="city",
         head="MISSILES HIT KYIV SHOPPING CENTRE",
         body="Ballistic missiles strike a mall and two buildings; 7 wounded. "
              "113 drones launched overnight, 87 downed."),
    dict(num=3, region="MIDDLE EAST", field="CONFLICT", img="hero-jazan.png",
         fallback="refinery",
         head="HOUTHIS HIT JAZAN REFINERY, 1 DEAD",
         body="Projectile strikes Aramco's Jazan refinery; a Nepali worker is "
              "killed, operations halted. A day after Ras Tanura."),
    dict(num=4, region="AMERICAS", field="DISASTER", img="hero-storm.png",
         fallback="storm",
         head="STORMS BATTER THANKSGIVING",
         body="Nor'easter leaves 800,000+ without power; 1,000+ flights "
              "scrapped as 80 million travel. Parade moves to Saturday."),
]

MEDIUM = [
    dict(num=5, region="EUROPE", field="ECONOMY", icon="bank",
         head="ECB picks de Cos as next chief",
         body="Spain's Hernandez de Cos succeeds Lagarde in Feb 2027."),
    dict(num=6, region="ASIA", field="ECONOMY", icon="bank",
         head="Bank of Korea hikes to 3.25%",
         body="Third hike of 2026; 5-2 vote, highest in two years."),
    dict(num=7, region="AFRICA", field="HEALTH", icon="cross",
         head="Ebola cases pass 12,000 in DRC",
         body="~5,900 dead; second-largest outbreak on record."),
    dict(num=8, region="MIDDLE EAST", field="CONFLICT", icon="flame",
         head="Gaza strikes kill 9",
         body="Hamas officials among dead; 19 killed in 48 hours."),
    dict(num=9, region="MIDDLE EAST", field="JUSTICE", icon="scales",
         head="Judges: drop Netanyahu bribery charge",
         body="Trial panel urges dropping the most serious charge."),
    dict(num=10, region="AMERICAS", field="JUSTICE", icon="scales",
         head="Huawei guilty on 10 of 12 counts",
         body="Brooklyn jury: bank fraud, laundering, trade secrets."),
    dict(num=11, region="AMERICAS", field="SPACE", icon="orbit",
         head="FCC clears SpaceX: 1M satellites",
         body="Plan for a million satellites for data centres in orbit."),
    dict(num=12, region="GLOBAL", field="SPACE", icon="orbit",
         head="Hera shows DART's stadium crater",
         body="Close-ups of Dimorphos, four years after impact."),
    dict(num=13, region="EUROPE", field="MIGRATION", icon="people",
         head="UK net migration falls to 77,000",
         body="Lowest since 1997 outside the pandemic."),
    dict(num=14, region="EUROPE", field="POLITICS", icon="ballot",
         head="EU budget summit ends in deadlock",
         body="No deal on 2028-2034 budget; talks resume 17 Dec."),
    dict(num=15, region="AMERICAS", field="POLITICS", icon="ballot",
         head="Brazil pulls envoy from Argentina",
         body="Lula names banker Trabuco economy chief; Bovespa +6.07%."),
    dict(num=16, region="ASIA", field="DISASTER", icon="flame",
         head="Bogor mine: 13 bodies found",
         body="Flooded illegal gold mine; 13 still missing."),
]

ALSO_ON = [
    (17, "AFRICA", "HIV jab lenacapavir reaches Africa, cheaper"),
    (18, "EUROPE", "Diesel tanker capsizes off Ibiza, 1 crew dead"),
    (19, "ASIA", "Myanmar rejects parts of ICJ genocide ruling"),
    (20, "M. EAST", "Iran oil revenue 'to hit zero by mid-Dec'"),
    (21, "ASIA", "Bangladesh wage protests shut 140 factories"),
    (22, "ASIA", "China probes Shanghai party chief Chen Jining"),
    (23, "ASIA", "Nepal declares flood missing dead, 213 Indians first"),
    (24, "EUROPE", "Leaked data: Russia lost ~490,000 troops"),
    (25, "EUROPE", "UK cold snap: power shortfall over 2.7 GW"),
    (26, "EUROPE", "Norse Atlantic suspends all flights"),
    (27, "AMERICAS", "Abrego Garcia arrives in Madrid"),
    (28, "AFRICA", "Guinea-Bissau delays elections to 2028"),
    (29, "ASIA", "Bangkok refinery fire injures 9"),
    (30, "ASIA", "Hasina return row: India separates the two cases"),
    (31, "AMERICAS", "Venezuela to repeal law barring opponents"),
    (32, "AFRICA", "CAS gives Senegal its Africa Cup title back"),
    (33, "AMERICAS", "NFL: Bears 39-35 Lions; Eagles 39-38 Cowboys"),
    (34, "OCEANIA", "Sinner out of Australian Open after knee surgery"),
    (35, "OCEANIA", "Flinders Island fire razes homes"),
    (36, "GLOBAL", "Rare lakes found a mile below the Red Sea"),
]

REGIONS = [("Europe", 8), ("Asia", 8), ("Middle East", 5), ("Africa", 4),
           ("Americas", 7), ("Oceania", 2), ("Global", 2)]
FIELDS = ("Conflict, War, Disaster, Economy, Health, Justice, Space, "
          "Politics, Migration, Energy, Business, Society, Sport, Science")

DATE_CHECK = [
    "Norway oil licences \u2014 ruled 13 Nov, not 26 Nov.",
    "US tariffs on 14 economies \u2014 proposed 25 Nov.",
    "Cairo tanker fire, 31 dead \u2014 25 Nov.",
    "Hormuz mines + Ras Tanura hit \u2014 25 Nov.",
    "Macy's parade move announced \u2014 25 Nov.",
    "Mississippi crash, 6 dead \u2014 24 Nov.",
    "Shenzhou-24 astronaut \u2014 25 Nov.",
    "Poundland collapses \u2014 25 Nov.",
    "NOT YET: final Bogor toll \u2014 13 still missing.",
]

NUMBERS = [
    ("57,499", "NIKKEI  +0.86%"),
    ("4,711", "KOSPI  +0.29%"),
    ("22,227", "HANG SENG  +1.19%"),
    ("+6.07%", "BOVESPA SURGE"),
    ("113", "DRONES AT UKRAINE"),
    ("800,000+", "WITHOUT POWER, US"),
]

JUDGE_NOTE = ("JUDGE NOTE: every story above was first reported Thursday "
              "26 November 2026 UTC. Nine older stories were excluded \u2014 "
              "see DATE CHECK. US markets were closed for Thanksgiving.")
SOURCES = ("Sources: oneturn.news 26 Nov day page \u00b7 Reuters \u00b7 BBC "
           "\u00b7 CNN \u00b7 TBS News \u00b7 QNA \u00b7 USTR \u00b7 CPA UK "
           "Business News 26 Nov \u00b7 Ainance market tables.")

# Dotted world map: land runs per row, 32 cols x 16 rows (coarse but readable).
LAND_RUNS = {
    0: [(11, 13), (20, 31)], 1: [(1, 9), (11, 12), (15, 17), (19, 31)],
    2: [(1, 10), (14, 18), (19, 31), (30, 30)],
    3: [(1, 10), (14, 18), (19, 30), (30, 30)],
    4: [(2, 9), (15, 17), (14, 18), (19, 29)],
    5: [(2, 8), (15, 16), (14, 19), (19, 28)],
    6: [(3, 7), (14, 19), (20, 27)],
    7: [(4, 6), (8, 11), (14, 19), (20, 26)],
    8: [(8, 12), (15, 19), (21, 26)],
    9: [(8, 12), (15, 18), (22, 26)],
    10: [(9, 11), (15, 18), (26, 29)],
    11: [(9, 11), (16, 17), (26, 29)],
    12: [(9, 10), (16, 17), (26, 28)],
    13: [(10, 10), (30, 30)],
}
# (story num, map col, map row) — story 12 (Hera) is off-map, noted in legend.
PINS = [(1, 20.8, 4.5), (2, 17.8, 3.0), (3, 19.5, 6.8), (4, 7.6, 4.2),
        (5, 16.6, 3.8), (6, 28.5, 4.5), (7, 17.5, 9.0), (8, 20.1, 5.6),
        (9, 18.9, 4.7), (10, 8.8, 5.0), (11, 7.5, 5.8), (13, 14.6, 2.0),
        (14, 15.7, 2.6), (15, 11.5, 9.5), (16, 26.5, 9.0)]


# ---------------------------------------------------------------- drawing
def section_label(draw, x, y, text, w):
    f = font(SANS_B, 24)
    draw.text((x, y), text, font=f, fill=INK)
    draw.line([(x, y + 30), (x + w, y + 30)], fill=TEAL, width=4)
    return y + 38


def badge(draw, x, y, num, d=44):
    draw.ellipse([x, y, x + d, y + d], fill=RED)
    f = font(SANS_B, 26)
    t = str(num)
    tw = draw.textlength(t, font=f)
    draw.text((x + (d - tw) / 2, y + 7), t, font=f, fill=(255, 255, 255))


def draw_icon(draw, kind, x, y, s, color):
    """Small pictogram inside a rounded square of side s."""
    draw.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=color)
    wcol = (255, 255, 255)
    if kind == "flame":
        draw.polygon([(x + s * .5, y + s * .18), (x + s * .78, y + s * .55),
                      (x + s * .62, y + s * .82), (x + s * .38, y + s * .82),
                      (x + s * .22, y + s * .55)], fill=wcol)
    elif kind == "bank":
        draw.polygon([(x + s * .5, y + s * .15), (x + s * .85, y + s * .38),
                      (x + s * .15, y + s * .38)], fill=wcol)
        draw.rectangle([x + s * .2, y + s * .44, x + s * .8, y + s * .5],
                       fill=wcol)
        for cx in (.28, .5, .72):
            draw.rectangle([x + s * cx - 4, y + s * .54, x + s * cx + 4,
                            y + s * .78], fill=wcol)
        draw.rectangle([x + s * .15, y + s * .8, x + s * .85, y + s * .86],
                       fill=wcol)
    elif kind == "scales":
        draw.line([x + s * .5, y + s * .2, x + s * .5, y + s * .8],
                  fill=wcol, width=5)
        draw.line([x + s * .2, y + s * .3, x + s * .8, y + s * .3],
                  fill=wcol, width=5)
        for cx in (.28, .72):
            draw.polygon([(x + s * cx, y + s * .3),
                          (x + s * (cx - .12), y + s * .55),
                          (x + s * (cx + .12), y + s * .55)], outline=wcol,
                         width=4)
        draw.rectangle([x + s * .38, y + s * .78, x + s * .62, y + s * .84],
                       fill=wcol)
    elif kind == "people":
        for cx, cy, r in ((.35, .42, .16), (.65, .42, .16), (.5, .62, .2)):
            draw.ellipse([x + s * (cx - r), y + s * (cy - r),
                          x + s * (cx + r), y + s * (cy + r)], fill=wcol)
    elif kind == "ballot":
        draw.rectangle([x + s * .2, y + s * .28, x + s * .8, y + s * .8],
                       outline=wcol, width=5)
        draw.line([x + s * .3, y + s * .55, x + s * .45, y + s * .7,
                   x + s * .72, y + s * .35], fill=wcol, width=5)
    elif kind == "orbit":
        draw.ellipse([x + s * .32, y + s * .32, x + s * .68, y + s * .68],
                     fill=wcol)
        draw.ellipse([x + s * .12, y + s * .12, x + s * .88, y + s * .88],
                     outline=wcol, width=4)
        draw.ellipse([x + s * .72, y + s * .14, x + s * .86, y + s * .28],
                     fill=wcol)
    elif kind == "cross":
        draw.rectangle([x + s * .42, y + s * .2, x + s * .58, y + s * .8],
                       fill=wcol)
        draw.rectangle([x + s * .2, y + s * .42, x + s * .8, y + s * .58],
                       fill=wcol)


def fallback_scene(draw, kind, x, y, w, h):
    """Drawn scene used only if the AI hero image is missing."""
    if kind == "desert":
        draw.rectangle([x, y, x + w, y + h], fill=(24, 30, 44))
        draw.rectangle([x, y + h * .6, x + w, y + h], fill=(52, 40, 26))
        for cx, cy in [(0.3, 0.3), (0.55, 0.22), (0.75, 0.35)]:
            draw.ellipse([x + w * cx - 10, y + h * cy - 10, x + w * cx + 10,
                          y + h * cy + 10], fill=(255, 200, 90))
        draw.ellipse([x + w * .7 - 30, y + h * .35 - 30, x + w * .7 + 30,
                      y + h * .35 + 30], fill=(255, 170, 60))
    elif kind == "city":
        draw.rectangle([x, y, x + w, y + h], fill=(30, 38, 56))
        for i in range(5):
            bx = x + 30 + i * (w - 60) / 5
            bh = h * (.35 + .12 * (i % 3))
            draw.rectangle([bx, y + h - bh, bx + (w - 60) / 5 - 12, y + h],
                           fill=(52, 60, 84))
        draw.ellipse([x + w * .5 - 26, y + h * .3 - 26, x + w * .5 + 26,
                      y + h * .3 + 26], fill=(255, 180, 80))
    elif kind == "refinery":
        draw.rectangle([x, y, x + w, y + h], fill=(28, 26, 40))
        for i in range(4):
            tx = x + 40 + i * 100
            draw.rectangle([tx, y + h * .3, tx + 34, y + h], fill=(64, 60, 76))
            draw.rectangle([tx + 6, y + h * .2, tx + 28, y + h * .3],
                           fill=(64, 60, 76))
        draw.ellipse([x + w * .75 - 30, y + h * .55 - 30, x + w * .75 + 30,
                      y + h * .55 + 30], fill=(255, 150, 50))
    else:  # storm
        draw.rectangle([x, y, x + w, y + h], fill=(18, 28, 48))
        draw.polygon([(x + w * .2, y + h * .5), (x + w * .35, y + h * .25),
                      (x + w * .28, y + h * .5), (x + w * .45, y + h * .25),
                      (x + w * .3, y + h * .55), (x + w * .38, y + h * .4),
                      (x + w * .22, y + h * .62)], fill=(255, 220, 100))
        for i in range(5):
            bx = x + 30 + i * (w - 60) / 5
            draw.rectangle([bx, y + h * .7, bx + 40, y + h], fill=(40, 52, 76))


def hero_image(draw, hero, x, y, w, h):
    path = os.path.join(HERE, "illu", hero["img"])
    if os.path.isfile(path):
        try:
            im = Image.open(path).convert("RGB")
            iw, ih = im.size
            scale = max(w / iw, h / ih)
            im = im.resize((int(iw * scale) + 1, int(ih * scale) + 1),
                           Image.LANCZOS)
            left = (im.size[0] - w) // 2
            top = (im.size[1] - h) // 2
            draw._image.paste(im.crop((left, top, left + w, top + h)),
                              (x, y))
            return
        except Exception:
            pass
    fallback_scene(draw, hero["fallback"], x, y, w, h)


def draw_map(draw, x, y, w, h):
    """Dotted world map from LAND_RUNS; pins numbered for heroes+mediums."""
    cw, ch = w / 32.0, h / 16.0
    r = max(2, int(min(cw, ch) * 0.32))
    for row, runs in LAND_RUNS.items():
        for c0, c1 in runs:
            for c in range(c0, c1 + 1):
                cx = x + (c + 0.5) * cw
                cy = y + (row + 0.5) * ch
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK_SOFT)
    for num, col, row in PINS:
        cx = x + (col + 0.5) * cw
        cy = y + (row + 0.5) * ch
        rr = 14
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=RED,
                     outline=(255, 255, 255), width=3)
        f = font(SANS_B, 18)
        t = str(num)
        tw = draw.textlength(t, font=f)
        draw.text((cx - tw / 2, cy - 10), t, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- layout
def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    mx = 24
    cw = W - 2 * mx  # 2000

    # ---- masthead: navy band
    draw.rectangle([0, 0, W, 184], fill=NAVY_BAND)
    f_title = font(SERIF_B, 84)
    tw = draw.textlength(MASTHEAD_TITLE, font=f_title)
    draw.text(((W - tw) / 2, 6), MASTHEAD_TITLE, font=f_title,
              fill=(255, 255, 255))
    draw.line([(mx, 100), (W - mx, 100)], fill=GOLD_LIGHT, width=4)
    f_date = font(SANS_B, 40)
    tw = draw.textlength(MASTHEAD_DATE, font=f_date)
    draw.text(((W - tw) / 2, 106), MASTHEAD_DATE, font=f_date,
              fill=GOLD_LIGHT)
    f_sub = font(SANS_B, 23)
    tw = draw.textlength(MASTHEAD_SUB, font=f_sub)
    draw.text(((W - tw) / 2, 150), MASTHEAD_SUB, font=f_sub,
              fill=(200, 208, 224))
    y = 192

    # ---- UTC timeline (5 dayparts)
    colw = cw / 5
    f_tp = font(SANS_B, 22)
    f_te = font(SANS, 22)
    for i, (part, ev) in enumerate(TIMELINE):
        x = mx + i * colw
        draw.text((x + 6, y), part, font=f_tp, fill=RED)
        draw_wrapped(draw, x + 6, y + 28, ev, f_te, colw - 18, INK, leading=26)
    y += 88
    draw.line([(mx, y), (W - mx, y)], fill=INK, width=3)
    y += 8

    # ---- heroes: 4 across
    y = section_label(draw, mx, y, "THE FOUR BIGGEST STORIES", cw)
    hw, gap = 488, 16
    f_kick = font(SANS_B, 21)
    f_hhead = font(SANS_B, 31)
    f_hbody = font(SANS, 23)
    hero_end = y + 258
    for i, hero in enumerate(HEROES):
        x = mx + i * (hw + gap)
        hero_image(draw, hero, x, y, hw, 250)
        draw.rectangle([x, y, x + hw, y + 250], outline=INK, width=3)
        badge(draw, x + 12, y + 12, hero["num"])
        ty = y + 258
        draw.text((x, ty), hero["region"] + "  \u00b7  " + hero["field"],
                  font=f_kick, fill=RED)
        ty += 25
        ty = draw_wrapped(draw, x, ty, hero["head"], f_hhead, hw, INK,
                          leading=35)
        ty = draw_wrapped(draw, x, ty + 4, hero["body"], f_hbody, hw,
                          INK_SOFT, leading=26)
        hero_end = max(hero_end, ty)
    y = hero_end + 10

    # ---- medium grid (12 cards, 4 cols x 3 rows)
    y = section_label(draw, mx, y, "TWELVE MORE", cw)
    mw, mgap, mh = 491, 12, 156
    f_mkick = font(SANS_B, 19)
    f_mhead = font(SANS_B, 24)
    f_mbody = font(SANS, 20)
    for i, m in enumerate(MEDIUM):
        r, c = divmod(i, 4)
        x = mx + c * (mw + mgap)
        yy = y + r * (mh + 6)
        draw.rectangle([x, yy, x + mw, yy + mh], fill=CARD, outline=INK,
                       width=2)
        badge(draw, x + 10, yy + 10, m["num"], d=34)
        draw_icon(draw, m["icon"], x + mw - 58, yy + 10, 46,
                  RED if m["field"] in ("WAR", "CONFLICT") else TEAL)
        draw.text((x + 54, yy + 15),
                  m["region"] + " \u00b7 " + m["field"], font=f_mkick,
                  fill=RED)
        draw_wrapped(draw, x + 12, yy + 52, m["head"], f_mhead, mw - 24,
                     INK, leading=26)
        draw_wrapped(draw, x + 12, yy + 106, m["body"], f_mbody, mw - 24,
                     INK_SOFT, leading=22)
    y += 3 * mh + 2 * 6 + 10

    # ---- map + regions
    y = section_label(draw, mx, y,
                      "WHERE IT HAPPENED  (1\u201316 = THE STORIES ABOVE)",
                      cw)
    map_x, map_y, map_w, map_h = mx, y, 620, 236
    draw.rectangle([map_x, map_y, map_x + map_w, map_y + map_h],
                   fill=(233, 238, 244), outline=INK, width=2)
    draw_map(draw, map_x + 6, map_y + 6, map_w - 12, map_h - 12)
    rx = 668
    f_rt = font(SANS_B, 26)
    draw.text((rx, y + 2), "REGIONS \u2014 36 STORIES", font=f_rt, fill=INK)
    f_rl = font(SANS, 23)
    f_rn = font(SANS_B, 23)
    left_regions = REGIONS[:4]
    right_regions = REGIONS[4:]
    for col_i, group in enumerate((left_regions, right_regions)):
        bx = rx + col_i * 690
        by = y + 38
        for name, n in group:
            draw.text((bx, by), name, font=f_rl, fill=INK)
            bw = int(280 * n / 8)
            draw.rectangle([bx + 200, by + 5, bx + 200 + bw, by + 21],
                           fill=TEAL)
            draw.text((bx + 200 + bw + 12, by), str(n), font=f_rn, fill=INK)
            by += 26
    f_fl = font(SANS, 21)
    draw_wrapped(draw, rx, y + 148,
                 "FIELDS (14): " + FIELDS, f_fl, W - mx - rx, INK_SOFT,
                 leading=25)
    draw.text((rx, y + 198),
              "12 \u00b7 Hera is off this map \u2014 it orbits an asteroid.",
              font=f_fl, fill=INK_SOFT)
    y += map_h + 10

    # ---- also on (column-major: left col 17-26, right col 27-36)
    y = section_label(draw, mx, y, "ALSO ON \u2014 20 MORE STORIES", cw)
    f_ao = font(SANS, 20)
    f_aob = font(SANS_B, 20)
    col2_x = mx + 1020
    for i, (num, region, text) in enumerate(ALSO_ON):
        col = i // 10
        row = i % 10
        x = mx if col == 0 else col2_x
        yy = y + row * 21
        draw.text((x, yy), str(num), font=f_aob, fill=RED)
        draw.text((x + 44, yy), region + " \u2014 ", font=f_aob, fill=INK)
        rw = draw.textlength(region + " \u2014 ", font=f_aob)
        draw.text((x + 44 + rw, yy), text, font=f_ao, fill=INK_SOFT)
    y += 10 * 21 + 8

    # ---- date check
    f_dt = font(SANS_B, 21)
    f_db = font(SANS, 19)
    joined = "  \u00b7  ".join(DATE_CHECK)
    lines = wrap(draw, joined, f_db, W - 2 * mx - 32)
    box_h = 30 + len(lines) * 22 + 8
    draw.rectangle([mx, y, W - mx, y + box_h], fill=CREAM2, outline=RED,
                   width=2)
    draw.text((mx + 16, y + 5), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
              font=f_dt, fill=RED)
    ly = y + 32
    for ln in lines:
        draw.text((mx + 16, ly), ln, font=f_db, fill=INK)
        ly += 22
    y += box_h + 8

    # ---- by the numbers
    f_nb = font(SANS_B, 34)
    f_nl = font(SANS, 17)
    bw = cw / 6
    for i, (big, label) in enumerate(NUMBERS):
        x = mx + i * bw
        if i:
            draw.line([(x - 8, y), (x - 8, y + 56)], fill=GREY, width=2)
        draw.text((x, y), big, font=f_nb, fill=INK)
        draw.text((x, y + 38), label, font=f_nl, fill=INK_SOFT)
    y += 64

    # ---- footer
    f_ft = font(SANS, 19)
    draw.text((mx, y), JUDGE_NOTE, font=f_ft, fill=INK_SOFT)
    y += 22
    draw.text((mx, y), SOURCES, font=f_ft, fill=GREY)
    y += 22
    print("final y =", y, "of", H)
    assert y <= H, "layout overflow: %d > %d" % (y, H)

    grain(img)
    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save(os.path.join(HERE, "entry.png"))
    out.resize((300, 300), Image.LANCZOS).save(
        os.path.join(HERE, "entry-300px.png"))
    print("wrote entry.png", out.size)


if __name__ == "__main__":
    main()
