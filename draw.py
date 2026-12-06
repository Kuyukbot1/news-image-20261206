#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 world front page (1024x1024 PNG).

Deterministic: fixed data, no randomness, no network, no clock reads.
Output: entry.png next to this file.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
INK = (32, 28, 24)
RED = (178, 34, 34)
DARK = (28, 32, 48)
GOLD = (201, 162, 39)
TEAL = (24, 110, 110)
GREY = (110, 102, 92)
CARD = (255, 252, 244)
LINE = (200, 190, 168)

FONT_PATHS = {
    "bold": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
             "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"],
    "reg": ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/dejavu/DejaVuSans.ttf"],
    "serif": ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
              "/usr/share/fonts/dejavu/DejaVuSerif-Bold.ttf"],
}


def font(kind, size):
    for p in FONT_PATHS[kind]:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


# --- Verified stories for Sunday 6 December 2026 (see RESEARCH_6DEC.md) ---
# (number, location, region, status, headline, summary lines, source, icon)
MAINS = [
    (1, "ABU DHABI, UAE", "MIDDLE EAST", "ONGOING",
     "F1 finale closes the season at Yas Marina",
     ["58 laps from 13:00 UTC. Antonelli already champion",
      "on 427 pts; Red Bull and McLaren level on 456."],
     "F1 / Reuters", "sun"),
    (2, "GENEVA, SWITZERLAND", "EUROPE", "ONGOING",
     "World chess Game 10: Sindarov leads 5.5-3.5",
     ["Gukesh has White from 14:00 UTC. Sindarov needs",
      "2.0 more points to reach 7.5 and the title."],
     "FIDE", "pawn"),
    (3, "JERUSALEM, ISRAEL", "MIDDLE EAST", "ONGOING",
     "Eisenkot mandate expires at midnight",
     ["His bloc holds 48 of 120 seats; 61 needed, so 13",
      "short. Knesset vote expected next week."],
     "Israeli press", "clock"),
    (4, "BANJUL, GAMBIA", "AFRICA", "ONGOING",
     "Gambia awaits results after Saturday vote",
     ["Results due tonight. 1.15M registered voters,",
      "1,773 polling stations, single round."],
     "Election reports", "ballot"),
    (5, "TIRUPATI / MADURAI, INDIA", "SOUTH ASIA", "ONGOING",
     "Modi closes police chiefs' meet, visits temple",
     ["61st DGPs/IGPs conference ends today; Madurai",
      "temple visit at 16:45 IST (11:15 UTC)."],
     "PIB / Indian press", "temple"),
    (6, "DOHA, QATAR", "MIDDLE EAST", "ONGOING",
     "Doha Forum day two: Yemen and Libya sessions",
     ["6,750 participants, 126 countries. Today: Yemen",
      "panel and UN Libya envoy conversation."],
     "QNC News", "globe"),
    (7, "UNITED STATES", "NORTH AMERICA", "ONGOING",
     "College football Selection Sunday at noon ET",
     ["12-team playoff bracket revealed in the first",
      "30 minutes, from 17:00 UTC on ESPN/ABC."],
     "CFP / ESPN", "bracket"),
    (8, "NAGPUR, INDIA", "SOUTH ASIA", "ONGOING",
     "SMAT final: Baroda meet Andhra",
     ["T20 final from 11:00 UTC. Both unbeaten in the",
      "Super League; Andhra in a first final."],
     "BCCI", "bat"),
    (9, "LONDON, ENGLAND", "EUROPE", "ONGOING",
     "North London derby: Tottenham v Arsenal",
     ["Premier League kick-off 16:30 UTC at Tottenham",
      "Hotspur Stadium."],
     "Premier League", "ball"),
    (10, "MELBOURNE, AUSTRALIA", "OCEANIA", "ONGOING",
     "Niemann leads Australian Open by four",
     ["Final round today: Niemann -13, Smylie, Leishman",
      "and An at -9. McIlroy nine back."],
     "Reuters / AAP", "flag"),
    (11, "ALBANY, BAHAMAS", "NORTH AMERICA", "ONGOING",
     "Scheffler and Burns tied at Hero finale",
     ["Both -14 after three rounds; final group 17:30",
      "UTC. Host Woods last at +9 on his return."],
     "AP / NBC Sports", "flag"),
    (12, "VALENCIA, SPAIN", "EUROPE", "ONGOING",
     "Valencia Marathon: record bid on fast course",
     ["46th edition, ~35,000 runners from 07:15 UTC.",
      "Tesfay chases world record; Bekele fastest man."],
     "Watch Athletics", "shoe"),
    (13, "TURIN, ITALY", "EUROPE", "ONGOING",
     "Juventus host Udinese in Serie A",
     ["Kick-off 17:00 UTC. Juventus 21 pts, Udinese",
      "9 pts — a 12-point gap."],
     "Serie A", "ball"),
]

BRIEFS = [
    (14, "Everton v Fulham, Premier League 14:00 UTC", "EUROPE"),
    (15, "Newcastle v Sunderland, Tyne-Wear derby 14:00 UTC", "EUROPE"),
    (16, "Genoa v Torino, Serie A 11:30 UTC", "EUROPE"),
    (17, "Lazio v Atalanta, Serie A 14:00 UTC", "EUROPE"),
    (18, "AC Milan v Parma, Serie A 19:45 UTC", "EUROPE"),
    (19, "Athletic Club v Real Madrid, La Liga 15:15 UTC", "EUROPE"),
    (20, "Atletico Madrid v Real Betis, La Liga 20:00 UTC", "EUROPE"),
    (21, "Osasuna v Elche, La Liga 13:00 UTC", "EUROPE"),
    (22, "Getafe v Valencia, La Liga 17:30 UTC", "EUROPE"),
    (23, "Schalke v Dortmund, Ruhr derby 14:30 UTC", "EUROPE"),
    (24, "Guadalajara v Monterrey, Liga MX semi leg 2 (0-0)", "LATIN AMERICA"),
    (25, "J1 League Sunday: four matches from 05:00 UTC", "EAST ASIA"),
    (26, "World Champions Cup golf final, Clearwater FL", "NORTH AMERICA"),
    (27, "NBA Sunday: seven games from 3:30pm ET", "NORTH AMERICA"),
    (28, "NFL Week 13 Sunday; Texans at Steelers tonight", "NORTH AMERICA"),
    (29, "NHL Sunday: four games from 3pm ET", "NORTH AMERICA"),
]

REGIONS = [("EUROPE", 14), ("N. AMERICA", 6), ("MIDDLE EAST", 3),
           ("S. ASIA", 2), ("AFRICA", 1), ("OCEANIA", 1),
           ("LATIN AM.", 1), ("EAST ASIA", 1)]

NUMBERS = [
    ("427", "Antonelli F1 points, champion"),
    ("5.5-3.5", "Sindarov chess lead after 9"),
    ("48/120", "Eisenkot seats; 61 needed"),
    ("1.15M", "Gambia registered voters"),
    ("6,750", "Doha Forum participants"),
    ("35,000", "Valencia Marathon runners"),
]

DATECHECK = [
    "MI6 Doha speech — Sat 5 Dec",
    "Hasan executed, Fort Hood — 5 Dec",
    "Fujian tunnel fire, 26 dead — 4 Dec",
    "Reko Diq attack, 8 killed — 5 Dec",
    "Saudi-Houthi strikes — 5 Dec",
    "F1 qualifying, Hadjar pole — 5 Dec",
    "TSMC Arizona fab event — 4 Dec",
    "Waltz named press secretary — 4 Dec",
    "UNESCO Henna adopted — 3 Dec",
    "Bali forum $194B pipeline — 3-4 Dec",
]
NOTYET = "Not yet: Duterte ICC trial resumes Mon 7 Dec"

TIMELINE = [(5, "J1"), (7.25, "Marathon"), (11, "SMAT"), (13, "F1"),
            (14, "Chess"), (16.5, "Derby"), (17, "CFP"), (17.5, "Hero"),
            (20, "Atletico")]

# Rough continent blocks for the dot-matrix map (col, row, w, h) on a 30x14 grid.
LAND = [(1, 2, 6, 3), (2, 5, 4, 2), (4, 7, 3, 4), (13, 1, 5, 2),
        (14, 3, 4, 3), (13, 6, 5, 4), (19, 2, 7, 3), (20, 5, 5, 3),
        (22, 9, 4, 2), (26, 10, 3, 2)]
# Pin positions (grid col, row) for main stories 1-13.
PINS = [(20, 4), (14, 2), (19, 4), (13, 6), (22, 5), (20, 5), (3, 3),
        (22, 6), (14, 3), (27, 11), (5, 4), (13, 3), (15, 3)]


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s=30):
    cx, cy = x + s // 2, y + s // 2
    if kind == "sun":
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)
        for dx, dy in [(0, -11), (0, 11), (-11, 0), (11, 0), (-8, -8), (8, -8), (-8, 8), (8, 8)]:
            d.line([cx + dx * 0.6, cy + dy * 0.6, cx + dx, cy + dy], fill=GOLD, width=2)
    elif kind == "pawn":
        d.ellipse([cx - 5, cy - 11, cx + 5, cy - 1], fill=INK)
        d.polygon([(cx - 8, cy + 10), (cx + 8, cy + 10), (cx + 4, cy - 1), (cx - 4, cy - 1)], fill=INK)
    elif kind == "clock":
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=RED, width=2)
        d.line([cx, cy, cx, cy - 7], fill=RED, width=2)
        d.line([cx, cy, cx + 5, cy + 2], fill=RED, width=2)
    elif kind == "ballot":
        d.rectangle([cx - 9, cy - 7, cx + 9, cy + 9], outline=TEAL, width=2)
        d.line([cx - 5, cy, cx - 1, cy + 5], fill=TEAL, width=2)
        d.line([cx - 1, cy + 5, cx + 6, cy - 4], fill=TEAL, width=2)
    elif kind == "temple":
        d.polygon([(cx - 11, cy - 4), (cx + 11, cy - 4), (cx, cy - 12)], fill=GOLD)
        for i in (-8, -3, 3, 8):
            d.line([cx + i, cy - 3, cx + i, cy + 8], fill=GOLD, width=2)
        d.line([cx - 11, cy + 9, cx + 11, cy + 9], fill=GOLD, width=2)
    elif kind == "globe":
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=TEAL, width=2)
        d.line([cx - 10, cy, cx + 10, cy], fill=TEAL, width=1)
        d.line([cx, cy - 10, cx, cy + 10], fill=TEAL, width=1)
    elif kind == "bracket":
        for i, yy in enumerate((cy - 9, cy - 3, cy + 3)):
            d.line([cx - 10, yy, cx - 3, yy], fill=INK, width=2)
        d.line([cx - 3, cy - 9, cx - 3, cy + 3], fill=INK, width=2)
        d.line([cx - 3, cy - 3, cx + 4, cy - 3], fill=RED, width=2)
        d.ellipse([cx + 5, cy - 6, cx + 11, cy], fill=RED)
    elif kind == "bat":
        d.rectangle([cx - 11, cy - 3, cx + 3, cy + 3], fill=GOLD)
        d.ellipse([cx + 4, cy - 5, cx + 12, cy + 3], fill=RED)
    elif kind == "ball":
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=INK, width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=INK)
    elif kind == "flag":
        d.line([cx - 6, cy - 11, cx - 6, cy + 11], fill=INK, width=2)
        d.polygon([(cx - 6, cy - 11), (cx + 9, cy - 7), (cx - 6, cy - 3)], fill=RED)
    elif kind == "shoe":
        d.polygon([(cx - 11, cy + 5), (cx - 4, cy - 6), (cx + 2, cy - 2),
                   (cx + 11, cy + 2), (cx + 11, cy + 5)], fill=TEAL)
    else:
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    f_title = font("serif", 46)
    f_eye = font("bold", 11)
    f_sub = font("reg", 12)
    f_deck = font("bold", 13)
    f_chip = font("bold", 10)
    f_head = font("bold", 13)
    f_sum = font("reg", 10)
    f_small = font("reg", 8)
    f_loc = font("bold", 8)
    f_brief = font("reg", 10)
    f_num = font("bold", 15)

    # Masthead
    d.text((24, 16), "WORLD FRONT PAGE — VERIFIED FOR THE DAY", font=f_eye, fill=RED)
    d.text((1000, 16), "No. 6 DEC", font=f_eye, fill=GREY, anchor="ra")
    d.text((24, 34), "Sunday 6 December 2026", font=f_title, fill=INK)
    d.text((24, 90), "29 verified stories · 8 regions · scheduled events shown as ONGOING, no result claimed",
           font=f_sub, fill=GREY)
    d.line([24, 104, 1000, 104], fill=INK, width=2)

    # Red deck: three leads
    d.rectangle([24, 110, 1000, 140], fill=RED)
    deck = "Eisenkot clock runs out at midnight  ·  Gambia counts its votes  ·  F1 finale in Abu Dhabi"
    d.text((512, 125), deck, font=f_deck, fill=(255, 255, 255), anchor="mm")

    # Region chips (counts sum to 29)
    x = 24
    for name, n in REGIONS:
        label = f"{name} {n}"
        wdt = int(d.textlength(label, font=f_chip)) + 18
        d.rounded_rectangle([x, 148, x + wdt, 172], radius=11, outline=INK, width=1, fill=CARD)
        d.text((x + wdt / 2, 160), label, font=f_chip, fill=INK, anchor="mm")
        x += wdt + 8

    # UTC timeline ruler
    d.text((24, 180), "TODAY IN UTC", font=f_eye, fill=INK)
    tx0, tx1, ty = 24, 1000, 202
    d.line([tx0, ty, tx1, ty], fill=INK, width=2)
    for hr in (0, 6, 12, 18, 24):
        px = tx0 + (tx1 - tx0) * hr / 24
        d.line([px, ty - 5, px, ty + 5], fill=INK, width=2)
        d.text((px, ty + 8), f"{hr:02d}", font=f_small, fill=GREY, anchor="ma")
    for i, (hr, lab) in enumerate(TIMELINE):
        px = tx0 + (tx1 - tx0) * hr / 24
        d.ellipse([px - 3, ty - 3, px + 3, ty + 3], fill=RED)
        d.text((px, ty - 16 if i % 2 == 0 else ty - 26), lab, font=f_small, fill=RED, anchor="ma")

    # Main panels (left)
    py = 226
    for (num, loc, reg, status, head, sums, src, icon) in MAINS:
        d.rectangle([24, py, 648, py + 40], fill=CARD, outline=LINE, width=1)
        d.rectangle([24, py, 30, py + 40], fill=RED if num <= 3 else TEAL)
        draw_icon(d, icon, 34, py + 5, 30)
        d.ellipse([70, py + 4, 88, py + 22], fill=INK)
        d.text((79, py + 13), str(num), font=f_loc, fill=(255, 255, 255), anchor="mm")
        d.text((94, py + 2), f"{loc} · {reg}", font=f_loc, fill=GREY)
        d.text((94, py + 11), head, font=f_head, fill=INK)
        full = sums[0] + " " + sums[1]
        for j, ln in enumerate(wrap(d, full, font("reg", 9), 440)[:2]):
            d.text((94, py + 25 + j * 9), ln, font=font("reg", 9), fill=INK)
        # status badge + source on the right of the panel
        bw = int(d.textlength(status, font=f_loc)) + 12
        d.rounded_rectangle([640 - bw, py + 4, 640, py + 18], radius=6, fill=GOLD)
        d.text((640 - bw / 2, py + 11), status, font=f_loc, fill=INK, anchor="mm")
        d.text((640, py + 32), src, font=f_small, fill=GREY, anchor="ra")
        py += 42

    # Right column: day in numbers
    rx0, rx1 = 660, 1000
    d.rectangle([rx0, 226, rx1, 392], fill=DARK)
    d.text((rx0 + 14, 236), "THE DAY IN NUMBERS", font=f_eye, fill=GOLD)
    ny = 258
    for val, lab in NUMBERS:
        d.text((rx0 + 14, ny), val, font=f_num, fill=(255, 255, 255))
        d.text((rx0 + 110, ny + 3), lab, font=f_sum, fill=(220, 220, 220))
        ny += 22

    # Dot-matrix world map with numbered pins
    my0 = 402
    d.rectangle([rx0, my0, rx1, my0 + 168], fill=CARD, outline=LINE, width=1)
    d.text((rx0 + 14, my0 + 8), "WHERE IT HAPPENS", font=f_eye, fill=INK)
    gx, gy, cell = rx0 + 16, my0 + 30, 10
    land = set()
    for (c0, r0, cw, ch) in LAND:
        for cc in range(c0, c0 + cw):
            for rr in range(r0, r0 + ch):
                land.add((cc, rr))
    for cc in range(30):
        for rr in range(14):
            px, pyy = gx + cc * cell, gy + rr * cell
            if (cc, rr) in land:
                d.ellipse([px, pyy, px + 4, pyy + 4], fill=(170, 160, 140))
    for i, (cc, rr) in enumerate(PINS, start=1):
        px, pyy = gx + cc * cell - 2, gy + rr * cell - 2
        d.ellipse([px, pyy, px + 9, pyy + 9], fill=RED)
        d.text((px + 4.5, pyy + 4.5), str(i), font=f_small, fill=(255, 255, 255), anchor="mm")

    # Date check box
    dy0 = 580
    d.rectangle([rx0, dy0, rx1, dy0 + 190], fill=(255, 248, 240), outline=RED, width=2)
    d.text((rx0 + 14, dy0 + 8), "DATE CHECK — LEFT OUT AS OLDER NEWS", font=f_eye, fill=RED)
    ly = dy0 + 28
    for item in DATECHECK:
        d.text((rx0 + 14, ly), "✕ " + item, font=f_sum, fill=INK)
        ly += 14
    d.line([rx0 + 14, ly + 2, rx1 - 14, ly + 2], fill=RED, width=1)
    d.text((rx0 + 14, ly + 8), NOTYET, font=f_sum, fill=RED)

    # Briefs (bottom, two columns)
    by = 782
    d.text((24, by), "ALSO TODAY — BRIEFS 14-29", font=f_eye, fill=INK)
    d.line([24, by + 16, 1000, by + 16], fill=INK, width=1)
    colx = [24, 512]
    for i, (num, text, reg) in enumerate(BRIEFS):
        cx = colx[i // 8]
        yy = by + 24 + (i % 8) * 21
        d.ellipse([cx, yy, cx + 18, yy + 18], fill=TEAL)
        d.text((cx + 9, yy + 9), str(num), font=f_small, fill=(255, 255, 255), anchor="mm")
        d.text((cx + 24, yy + 2), text, font=f_brief, fill=INK)

    # Footer legend
    d.line([24, 992, 1000, 992], fill=LINE, width=1)
    d.text((24, 998),
           "ONGOING = happening today, outcome not yet known · Times UTC unless local shown · Full sources in RESEARCH_6DEC.md",
           font=f_small, fill=GREY)

    img.save("entry.png", format="PNG", optimize=False)


if __name__ == "__main__":
    main()
