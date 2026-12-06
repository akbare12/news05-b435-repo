#!/usr/bin/env python3
"""Render the 5 December 2026 news front page (1024x1024) with PIL."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 26, 38); PAPER = (246, 241, 230); RED = (192, 32, 40)
TEAL = (13, 92, 99); GOLD = (214, 158, 44); MUT = (96, 104, 112)
CARD = (255, 252, 245); LINE = (206, 198, 180)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    for p in (FD + name, "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()
SER = lambda s: F("DejaVuSerif-Bold.ttf", s)
SAN = lambda s: F("DejaVuSans-Bold.ttf", s)
REG = lambda s: F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
rng = random.Random(43505)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def pill(x, y, label):
    col = {"CONFIRMED": TEAL, "REPORTED": GOLD, "CLAIM": RED}[label]
    f = SAN(10); w = d.textlength(label, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=col)
    text(x + w / 2, y + 9, label, f, (255, 255, 255), "mm")
    return w

def num_badge(x, y, n, col=RED):
    d.ellipse([x, y, x + 26, y + 26], fill=col)
    text(x + 13, y + 13, str(n), SAN(13), (255, 255, 255), "mm")

# ---------- scenes (simple vector vignettes) ----------
def scene(x, y, w, h, kind, seed):
    r = random.Random(seed)
    sky = [(24, 34, 58), (250, 214, 150), (70, 60, 80), (30, 44, 66),
           (150, 190, 220), (60, 40, 34), (120, 96, 70), (20, 24, 40),
           (176, 200, 214), (140, 180, 205), (52, 48, 60), (96, 70, 96)][kind % 12]
    d.rectangle([x, y, x + w, y + h], fill=sky)
    gy = y + h - max(14, h // 5)
    d.rectangle([x, gy, x + w, y + h], fill=(30, 30, 34))
    if kind == 0:  # Kyiv skyline + barrage
        for i in range(9):
            bw = w // 10; bx = x + 6 + i * bw; bh = r.randint(h // 3, h * 2 // 3)
            d.rectangle([bx, gy - bh, bx + bw - 4, gy], fill=(16, 20, 32))
            for _ in range(6):
                wx, wy = bx + r.randint(3, bw - 8), gy - r.randint(6, bh - 4)
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 110))
        for i in range(7):
            sx, sy = x + r.randint(10, w - 10), y + r.randint(6, h // 3)
            d.line([sx, sy, sx - 16, sy + 22], fill=(255, 170, 60), width=2)
            d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 220, 130))
        d.ellipse([x + w - 44, y + 10, x + w - 18, y + 36], fill=(240, 238, 220))
    elif kind == 1:  # Gambia marble vote
        d.rectangle([x + w // 2 - 34, y + 16, x + w // 2 + 34, gy], fill=(240, 234, 216))
        d.rectangle([x + w // 2 - 34, y + 16, x + w // 2 + 34, y + 34], fill=TEAL)
        for i in range(26):
            cx = x + w // 2 + r.randint(-26, 26); cy = gy - r.randint(6, h // 2)
            c = [(192, 32, 40), (13, 92, 99), (214, 158, 44), (40, 90, 180)][i % 4]
            d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=c)
        d.ellipse([x + w // 2 - 8, y + 2, x + w // 2 + 8, y + 18], fill=(192, 32, 40))
        for sx in (x + 26, x + w - 26):
            d.line([sx, gy, sx, y + 30], fill=(120, 84, 40), width=4)
            fx = sx if sx < x + w // 2 else sx - 30
            d.rectangle([fx, y + 30, fx + 30, y + 48], fill=(30, 130, 76))
    elif kind == 2:  # Fort Hood columns
        d.polygon([(x + 18, y + 34), (x + w - 18, y + 34), (x + w // 2, y + 10)], fill=(226, 220, 204))
        for i in range(6):
            cx = x + 30 + i * (w - 60) // 5
            d.rectangle([cx - 7, y + 40, cx + 7, gy - 8], fill=(232, 226, 210))
        d.rectangle([x + 14, gy - 8, x + w - 14, gy], fill=(200, 192, 172))
        d.rectangle([x + w // 2 - 16, y + h // 2, x + w // 2 + 16, gy - 8], fill=(40, 40, 48))
        text(x + w // 2, y + 20, "1 PM CST", SAN(13), INK, "ma")
    elif kind == 3:  # Riyadh missile arc
        d.arc([x + 8, y + 6, x + w - 8, y + h + 30], 200, 340, fill=(255, 190, 90), width=3)
        d.ellipse([x + w // 2 - 12, y + 12, x + w // 2 + 12, y + 36], fill=(255, 230, 150))
        for i in range(6):
            bx = x + 8 + i * w // 6
            d.rectangle([bx, gy - r.randint(18, 44), bx + w // 8, gy], fill=(24, 28, 40))
    elif kind == 4:  # F-16
        cx, cy = x + w // 2, y + h // 2
        d.polygon([(cx - 58, cy + 12), (cx + 52, cy - 8), (cx + 66, cy), (cx - 40, cy + 20)], fill=(210, 216, 224))
        d.polygon([(cx - 6, cy + 8), (cx - 34, cy + 40), (cx + 16, cy + 16)], fill=(160, 170, 182))
        d.polygon([(cx - 52, cy + 10), (cx - 70, cy - 16), (cx - 34, cy + 4)], fill=(120, 130, 144))
        d.ellipse([cx + 26, cy - 12, cx + 50, cy + 2], fill=(70, 120, 160))
        for i in range(4):
            d.line([x + 8, cy + 26 + i * 8, x + 52, cy + 26 + i * 8], fill=(255, 255, 255), width=2)
    elif kind == 5:  # tunnel fire
        d.rectangle([x + 14, y + 14, x + w - 14, gy], fill=(90, 88, 92))
        d.pieslice([x + w // 2 - 52, y + 22, x + w // 2 + 52, gy + 40], 180, 360, fill=(24, 18, 16))
        d.rectangle([x + w // 2 - 52, y + h // 2, x + w // 2 + 52, gy], fill=(24, 18, 16))
        for i in range(9):
            fx = x + w // 2 + r.randint(-42, 42); fh = r.randint(14, max(18, h - 10))
            d.polygon([(fx - 9, gy), (fx, gy - fh), (fx + 9, gy)], fill=(240, 120, 30) if i % 2 else (250, 190, 60))
    elif kind == 6:  # mine mountains
        d.polygon([(x, gy), (x + w // 3, y + 16), (x + 2 * w // 3, gy)], fill=(150, 116, 82))
        d.polygon([(x + w // 3, gy), (x + 2 * w // 3, y + 26), (x + w, gy)], fill=(120, 92, 64))
        d.rectangle([x + w // 2 - 20, gy - 26, x + w // 2 + 20, gy], fill=(40, 34, 28))
        d.line([x + w // 2, gy - 26, x + w // 2, y + 34], fill=(60, 50, 40), width=3)
    elif kind == 7:  # bitcoin
        cx, cy, rad = x + w // 3, y + h // 2, min(w, h) // 3
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(247, 147, 26))
        text(cx, cy, "B", SER(rad), (255, 255, 255), "mm")
        pts = [(x + w // 2 + i * w // 12, y + 18 + i * (h - 40) // 6 + r.randint(-4, 4)) for i in range(6)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(pts[-1][0], pts[-1][1] + 12), (pts[-1][0] - 8, pts[-1][1] - 2), (pts[-1][0] + 8, pts[-1][1] - 2)], fill=RED)
    elif kind == 8:  # power pylon dark
        cx = x + w // 2
        d.line([cx - 34, gy, cx, y + 14], fill=(200, 204, 210), width=3)
        d.line([cx + 34, gy, cx, y + 14], fill=(200, 204, 210), width=3)
        d.line([cx - 52, y + 30, cx + 52, y + 30], fill=(200, 204, 210), width=3)
        d.line([x, y + 22, cx - 52, y + 30], fill=(140, 146, 154), width=2)
        d.line([cx + 52, y + 30, x + w, y + 22], fill=(140, 146, 154), width=2)
        d.ellipse([x + w - 40, y + 8, x + w - 16, y + 32], fill=(230, 230, 215))
    elif kind == 9:  # Doha dome
        d.pieslice([x + w // 2 - 56, y + 8, x + w // 2 + 56, y + 96], 180, 360, fill=(240, 236, 224))
        d.rectangle([x + w // 2 - 56, y + h // 2, x + w // 2 + 56, gy], fill=(226, 218, 200))
        for i in range(5):
            ax = x + w // 2 - 42 + i * 21
            d.pieslice([ax, gy - 34, ax + 14, gy + 6], 180, 360, fill=(90, 80, 70))
        d.line([x + w // 2, y + 8, x + w // 2, y - 2 + 12], fill=GOLD, width=3)
    elif kind == 10:  # tanker
        d.rectangle([x + 14, gy - 22, x + w - 30, gy - 6], fill=(52, 60, 72))
        d.polygon([(x + w - 30, gy - 22), (x + w - 6, gy - 12), (x + w - 30, gy - 6)], fill=(52, 60, 72))
        d.rectangle([x + 22, gy - 44, x + 48, gy - 22], fill=(232, 230, 222))
        for i in range(4):
            tx = x + 58 + i * 26
            d.ellipse([tx, gy - 34, tx + 22, gy - 18], fill=(150, 156, 164))
        for i in range(6):
            fx = x + w // 2 + r.randint(-30, 40)
            d.polygon([(fx - 7, gy - 30), (fx, gy - r.randint(36, max(40, h - 4))), (fx + 7, gy - 30)], fill=(240, 120, 30))
        d.rectangle([x, gy - 6, x + w, y + h], fill=(28, 74, 104))
    else:  # podium / explosion town
        d.rectangle([x + w // 2 - 44, y + h // 2, x + w // 2 + 44, gy], fill=(104, 72, 52))
        d.rectangle([x + w // 2 - 52, y + h // 2 - 10, x + w // 2 + 52, y + h // 2], fill=(80, 54, 40))
        d.line([x + w // 2 - 18, y + h // 2, x + w // 2 - 30, y + 22], fill=(30, 30, 34), width=3)
        d.line([x + w // 2 + 18, y + h // 2, x + w // 2 + 30, y + 22], fill=(30, 30, 34), width=3)
        d.ellipse([x + w // 2 - 38, y + 12, x + w // 2 - 22, y + 28], fill=(30, 30, 34))
        d.ellipse([x + w // 2 + 22, y + 12, x + w // 2 + 38, y + 28], fill=(30, 30, 34))
        d.rectangle([x + 18, y + 8, x + 62, y + 32], fill=(30, 60, 140))
        for i in range(4):
            d.rectangle([x + 18, y + 8 + i * 6, x + 62, y + 11 + i * 6], fill=(200, 40, 50))

# ---------- masthead ----------
d.rectangle([0, 0, W, 116], fill=INK)
d.rectangle([0, 116, W, 121], fill=GOLD)
text(22, 10, "THE DAILY LEDGER  ·  WORLD EDITION", SAN(13), GOLD)
text(22, 30, "Saturday 5 December 2026", SER(46), (250, 246, 236))
text(1002, 16, "31 STORIES", SAN(19), (250, 246, 236), "ra")
text(1002, 42, "13 PICTURED", SAN(19), GOLD, "ra")
text(1002, 70, "6 REGIONS", SAN(14), (190, 198, 208), "ra")
text(1002, 92, "Statuses on every item", REG(11), (160, 168, 178), "ra")
d.rectangle([0, 121, W, 147], fill=RED)
text(14, 126, "LIVE  Kyiv barrage  ·  Gambia votes  ·  Fort Hood 1pm CST  ·  Riyadh 3rd night  ·  Fujian fire 26  ·  Bitcoin below $50k",
     SAN(14), (255, 255, 255))

# ---------- KPI strip (7) ----------
kpis = [("1.15M", "Gambia voters"), ("123", "drones on Kyiv"), ("25", "cruise missiles"),
        ("26", "dead, Fujian fire"), ("3rd", "night over Riyadh"), ("1961", "last US execution"),
        ("<$50k", "Bitcoin range")]
kw = W // 7
for i, (v, lab) in enumerate(kpis):
    x = i * kw
    d.rectangle([x + 3, 151, x + kw - 3, 199], fill=(255, 252, 245), outline=LINE)
    text(x + kw // 2, 155, v, SER(24), RED if i % 2 else TEAL, "ma")
    text(x + kw // 2, 184, lab, REG(10.5 if False else 10), MUT, "ma")

# ---------- hero cards ----------
heroes = [
    (1, "EUROPE · WAR", "Russian barrage hits Kyiv and Kaniv overnight",
     "123 drones, 25 cruise missiles, 4 killed. WHY: defences and grid face a winter test.",
     "CONFIRMED", "Wire reports", 0),
    (2, "AFRICA · ELECTION", "Gambia votes as Barrow seeks a third term",
     "1.15M voters drop marbles for 7 candidates. WHY: a marble-ballot test of incumbency.",
     "CONFIRMED", "Election officials", 1),
    (3, "AMERICAS · JUSTICE", "Fort Hood firing squad set for 1pm CST",
     "Scheduled, not yet carried out. First US military execution since 1961; 13 killed in 2009.",
     "CONFIRMED", "Army statement", 2),
]
hy, hh, hw = 205, 240, (W - 32) // 3
for i, (n, kick, head, deck, st, src, kind) in enumerate(heroes):
    x = 8 + i * (hw + 8)
    d.rectangle([x, hy, x + hw, hy + hh], fill=CARD, outline=LINE, width=2)
    scene(x + 4, hy + 4, hw - 8, 104, kind, 100 + n)
    num_badge(x + 10, hy + 10, n)
    text(x + 10, hy + 114, kick, SAN(11), TEAL)
    yy = hy + 130
    for ln in wrap(head, SER(21), hw - 20)[:2]:
        text(x + 10, yy, ln, SER(21)); yy += 25
    for ln in wrap(deck, REG(12), hw - 20)[:3]:
        text(x + 10, yy + 2, ln, REG(12), (52, 58, 66)); yy += 15
    pill(x + 10, hy + hh - 24, st)
    text(x + hw - 10, hy + hh - 22, src, REG(10), MUT, "ra")

# ---------- 10 small cards ----------
cards = [
    (4, "MIDDLE EAST · DEFENCE", "Missile downed over Riyadh", "3rd night; Farasan pier hit, limited damage.", "REPORTED", 3),
    (5, "MIDDLE EAST · AIR", "US F-16 down near Hormuz", "Off Oman; pilot rescued by drone boat.", "CLAIM", 4),
    (6, "ASIA · DISASTER", "Fujian tunnel fire: 26 dead", "Truck blaze in road tunnel; toll confirmed.", "CONFIRMED", 5),
    (7, "ASIA · SECURITY", "Reko Diq attack: 5 killed", "~24-30 hostages incl. foreigners; 950+ secured.", "REPORTED", 6),
    (8, "MARKETS · CRYPTO", "Bitcoin below $50k", "~$41-45k intraday range; quantum fears cited.", "REPORTED", 7),
    (9, "EUROPE · ENERGY", "Ukraine all-day power cuts", "Grid strikes force nationwide rationing.", "CONFIRMED", 8),
    (10, "MIDDLE EAST · DIPLOMACY", "Doha Forum opens", "Iran/US stalemate; Araghchi attends.", "REPORTED", 9),
    (11, "MIDDLE EAST · SHIPPING", "Tankers hit off Fujairah", "Fire reported near Hormuz shipping lanes.", "REPORTED", 10),
    (12, "EUROPE · INCIDENT", "Sarov explosion kills 5", "Radiation levels reported normal.", "REPORTED", 5),
    (13, "AMERICAS · POLITICS", "Waltz named press secretary", "White House role reported Saturday.", "REPORTED", 11),
]
cy, chh, cw = 451, 146, (W - 40) // 5
for i, (n, kick, head, deck, st, kind) in enumerate(cards):
    x = 8 + (i % 5) * (cw + 6); y = cy + (i // 5) * (chh + 6)
    d.rectangle([x, y, x + cw, y + chh], fill=CARD, outline=LINE)
    scene(x + 3, y + 3, cw - 6, 44, kind, 200 + n)
    num_badge(x + 7, y + 7, n, TEAL)
    text(x + 7, y + 51, kick, SAN(8), TEAL)
    yy = y + 63
    for ln in wrap(head, SAN(13), cw - 14)[:2]:
        text(x + 7, yy, ln, SAN(13)); yy += 16
    yy = y + 97
    for ln in wrap(deck, REG(10), cw - 14)[:2]:
        text(x + 7, yy, ln, REG(10), (52, 58, 66)); yy += 12
    pill(x + 7, y + chh - 22, st)

# ---------- map + ALSO ----------
my, mh = 755, 194
d.rectangle([8, my, 512, my + mh], fill=(222, 234, 238), outline=LINE, width=2)
text(18, my + 6, "WHERE IT HAPPENED — pins match story numbers", SAN(11), INK)
# rough continents (lon/lat -> xy)
def proj(lon, lat):
    return (18 + (lon + 170) / 340 * 484, my + 30 + (78 - lat) / 138 * (mh - 42))
continents = [
    [(-165, 68), (-140, 70), (-115, 69), (-95, 69), (-82, 66), (-78, 58), (-65, 50), (-70, 42), (-76, 35), (-81, 26), (-90, 21), (-97, 16), (-105, 20), (-114, 29), (-122, 37), (-124, 47), (-133, 57), (-152, 60)],
    [(-78, 9), (-68, 11), (-55, 6), (-44, -3), (-35, -9), (-40, -20), (-48, -27), (-56, -35), (-65, -41), (-69, -52), (-72, -44), (-73, -32), (-70, -19), (-76, -14), (-80, -4)],
    [(-16, 16), (-10, 30), (-5, 35), (10, 37), (22, 33), (32, 31), (35, 24), (43, 12), (51, 11), (48, 4), (40, -8), (37, -19), (32, -27), (26, -34), (19, -34), (15, -27), (13, -17), (9, -3), (6, 4), (-4, 5), (-13, 8)],
    [(-9, 43), (-2, 44), (-5, 49), (2, 51), (8, 55), (13, 56), (19, 55), (24, 59), (30, 62), (33, 70), (45, 68), (41, 61), (36, 54), (30, 46), (24, 41), (19, 40), (15, 38), (9, 44), (3, 43), (-9, 37)],
    [(45, 68), (70, 72), (105, 74), (140, 72), (170, 66), (178, 65), (162, 60), (150, 55), (141, 46), (132, 43), (126, 38), (122, 31), (114, 23), (108, 15), (103, 7), (98, 10), (93, 17), (89, 22), (81, 14), (76, 10), (72, 20), (64, 25), (57, 27), (52, 26), (49, 30), (44, 38), (37, 42), (40, 55)],
    [(114, -22), (122, -17), (132, -11), (142, -11), (146, -15), (150, -22), (153, -28), (150, -37), (144, -38), (138, -35), (130, -32), (118, -35), (115, -32)],
]
for poly in continents:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=(168, 196, 164), outline=(120, 150, 120))
pins = [(1, 30.5, 50.4), (2, -15.5, 13.4), (3, -97.8, 31.1), (4, 46.7, 24.6),
        (5, 56.3, 26.5), (6, 118, 26), (7, 62, 29.8), (9, 32, 48.5),
        (10, 51.5, 25.3), (11, 56.3, 25.1), (12, 43.3, 54.9), (13, -77, 38.9)]
offsets = {1: (-13, -9), 9: (13, 9), 4: (-14, 6), 10: (2, 14), 11: (16, 4), 5: (10, -13)}
for n, lon, lat in pins:
    px, py = proj(lon, lat)
    dx, dy = offsets.get(n, (0, 0)); px += dx; py += dy
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
    text(px, py, str(n), SAN(9), (255, 255, 255), "mm")
text(18, my + mh - 18, "8 Bitcoin: global markets, no single pin.", REG(10), MUT)

also = [
    (14, "Hezbollah protest campaign", "REPORTED"),
    (15, "Artex hackers claim; China denies", "CLAIM"),
    (16, "Farasan pier: limited damage", "REPORTED"),
    (17, "Kaniv dam hit claim", "CLAIM"),
    (18, "Drone boat rescues F-16 pilot", "REPORTED"),
    (19, "Marble ballots in Gambia", "CONFIRMED"),
    (20, "Seven candidates vs Barrow", "CONFIRMED"),
    (21, "950+ secured at Reko Diq", "REPORTED"),
    (22, "Araghchi at Doha Forum", "REPORTED"),
    (23, "Sarov radiation normal", "REPORTED"),
    (24, "123 drones over Kyiv", "CONFIRMED"),
    (25, "25 cruise missiles fired", "CONFIRMED"),
    (26, "Last US execution: 1961", "CONFIRMED"),
    (27, "1.15M Gambian voters", "CONFIRMED"),
    (28, "Quantum fears hit Bitcoin", "REPORTED"),
    (29, "Iran friendly-fire claim", "CLAIM"),
    (30, "US: SAM downed the F-16", "CLAIM"),
    (31, "Kaniv crossing shut", "REPORTED"),
]
ax = 520
d.rectangle([ax, my, W - 8, my + mh], fill=INK)
text(ax + 12, my + 7, "ALSO TODAY — numbered, sourced, statused", SAN(12), GOLD)
colw = (W - 8 - ax - 20) // 2
for i, (n, s, st) in enumerate(also):
    x = ax + 12 + (i // 9) * colw; y = my + 31 + (i % 9) * 19
    text(x, y, f"{n}.", SAN(10), GOLD)
    lines = wrap(s, REG(10), colw - 58)
    text(x + 24, y, lines[0], REG(10), (240, 238, 230))
    tag = {"CONFIRMED": "CONF", "REPORTED": "REP", "CLAIM": "CLAIM"}[st]
    text(x + colw - 6, y, tag, SAN(8), (150, 210, 200) if st == "CONFIRMED" else (240, 200, 120), "ra")

# ---------- footer / date check ----------
fy = my + mh + 6
d.rectangle([8, fy, W - 8, H - 8], fill=(255, 248, 226), outline=GOLD, width=2)
text(18, fy + 5, "DATE CHECK:", SAN(12), RED)
text(118, fy + 5, "Bolton 6-month sentence, US jobs -6,000 and Tunisia migrants 23 dead were 4 Dec finals — kept out of today's leads.",
     REG(11.5 if False else 11))
text(18, fy + 23, "Hormuz F-16 cause and Kaniv dam remain CLAIM, not settled fact. Fort Hood execution was scheduled, not confirmed done.",
     REG(11))
text(18, fy + 40, "Legend: CONFIRMED = verified · REPORTED = credible, unconfirmed · CLAIM = disputed. Sources: wire + official statements.",
     REG(10), MUT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
