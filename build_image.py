#!/usr/bin/env python3
"""The World in One Day — Thursday 26 November 2026.

Program-drawn broadsheet: every story below was reported on 26 Nov 2026
(wires read to 23:59 UTC). Deterministic: same pixels every run.
Writes /output/entry.png (falls back to ./entry.png).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 18, 20)
RED = (178, 24, 24)
PAPER = (250, 248, 243)
GREY = (92, 92, 96)
BLUE = (24, 62, 120)
TEAL = (10, 110, 105)
GOLD = (176, 124, 16)
LIGHT = (236, 232, 222)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, maxw, lh, fill=INK, maxlines=99):
    for i, ln in enumerate(wrap(d, text, font, maxw)[:maxlines]):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + min(len(wrap(d, text, font, maxw)), maxlines) * lh


# --- flat illustrations (drawn in code, no photos) -------------------------
def ill_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 44, 74))
    for i, bw in enumerate([26, 34, 22, 30, 24]):
        bx = x + 8 + i * (w // 5)
        d.rectangle([bx, y + h - 34 - (i % 3) * 8, bx + bw, y + h], fill=(12, 18, 34))
        for wy in range(y + h - 30, y + h - 6, 8):
            d.rectangle([bx + 4, wy, bx + 8, wy + 3], fill=(240, 200, 90))
    d.line([x + w - 6, y + 6, x + w // 2, y + h - 40], fill=(240, 120, 60), width=3)
    d.ellipse([x + w // 2 - 9, y + h - 48, x + w // 2 + 9, y + h - 30], fill=(240, 160, 60))
    d.text((x + 6, y + 4), "113 DRONES", font=F(SANS_B, 11), fill=(255, 255, 255))


def ill_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 164, 120))
    d.rectangle([x + 14, y + 18, x + w - 14, y + h], fill=(150, 122, 88))
    for r in range(3):
        for c in range(4):
            wx, wy = x + 22 + c * 22, y + 26 + r * 20
            d.rectangle([wx, wy, wx + 12, wy + 12], fill=(70, 58, 40))
    d.polygon([(x + w - 30, y + 8), (x + w - 18, y + 30), (x + w - 42, y + 30)], fill=RED)
    d.text((x + 6, y + 4), "DEIR AL-BALAH", font=F(SANS_B, 11), fill=INK)


def ill_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 90, 110))
    for i in range(3):
        tx = x + 16 + i * 34
        d.rectangle([tx, y + 30, tx + 14, y + h], fill=(40, 52, 66))
        d.ellipse([tx - 3, y + 22, tx + 17, y + 34], fill=(40, 52, 66))
    d.polygon([(x + 52, y + 4), (x + 66, y + 30), (x + 38, y + 30)], fill=(240, 120, 40))
    d.polygon([(x + 52, y + 14), (x + 60, y + 30), (x + 44, y + 30)], fill=(250, 190, 60))
    for i in range(4):
        d.ellipse([x + 58 + i * 10, y + 2 + (i % 2) * 4, x + 72 + i * 10, y + 14 + (i % 2) * 4], fill=(60, 60, 64))
    d.text((x + 6, y + 4), "BANGCHAK", font=F(SANS_B, 11), fill=(255, 255, 255))


def icon(d, kind, x, y, s=34):
    cx, cy = x + s // 2, y + s // 2
    if kind == "ship":
        d.polygon([(x + 3, cy + 6), (x + s - 3, cy + 6), (x + s - 8, cy + 13), (x + 8, cy + 13)], fill=BLUE)
        d.rectangle([cx - 2, y + 4, cx + 2, cy + 6], fill=INK)
        d.rectangle([cx - 9, cy - 4, cx + 9, cy + 5], outline=INK, width=2)
    elif kind == "chart":
        d.line([x + 4, y + s - 5, x + s - 4, y + 6], fill=TEAL, width=3)
        d.polygon([(x + s - 10, y + 5), (x + s - 3, y + 5), (x + s - 3, y + 12)], fill=TEAL)
        d.line([x + 4, y + s - 5, x + s - 3, y + s - 5], fill=INK, width=2)
    elif kind == "virus":
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)
        for dx, dy in [(-12, -6), (12, -6), (-12, 6), (12, 6), (0, -13), (0, 13)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=RED, width=2)
            d.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2], fill=RED)
    elif kind == "mine":
        d.polygon([(x + 4, y + s - 4), (cx, y + 5), (x + s - 4, y + s - 4)], outline=INK, width=3)
        d.rectangle([cx - 5, cy + 2, cx + 5, y + s - 4], fill=GOLD)
    elif kind == "balloon":
        d.ellipse([cx - 10, y + 3, cx + 10, y + 23], fill=RED)
        d.line([cx, y + 23, cx, y + s - 3], fill=INK, width=2)
    elif kind == "rocket":
        d.polygon([(cx, y + 3), (cx + 8, cy + 6), (cx - 8, cy + 6)], fill=BLUE)
        d.rectangle([cx - 8, cy + 6, cx + 8, y + s - 6], fill=BLUE)
        d.polygon([(cx - 4, y + s - 6), (cx + 4, y + s - 6), (cx, y + s - 1)], fill=(240, 140, 40))
    elif kind == "eu":
        d.ellipse([x + 3, y + 3, x + s - 3, y + s - 3], outline=BLUE, width=3)
        for i in range(6):
            import math
            a = i * math.pi / 3
            px, py = cx + 9 * math.cos(a), cy + 9 * math.sin(a)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD)
    elif kind == "box":
        d.rectangle([x + 5, y + 10, x + s - 5, y + s - 6], outline=INK, width=3)
        d.line([x + 5, y + 17, x + s - 5, y + 17], fill=INK, width=2)
        d.line([cx, y + 10, cx, y + s - 6], fill=INK, width=2)
    elif kind == "mega":
        d.polygon([(x + 5, cy - 4), (x + s - 8, y + 5), (x + s - 8, y + s - 5), (x + 5, cy + 4)], fill=RED)
        d.rectangle([x + 8, cy + 4, x + 13, y + s - 4], fill=INK)
    else:
        d.ellipse([x + 5, y + 5, x + s - 5, y + s - 5], outline=INK, width=3)


# coarse dotted world map (X = land), 72 x 30
MAP = [
    "        XXXXXXXX                                                          ",
    "     XXXXXXXXXXXXXX        XX  XXXXXXX                                    ",
    "   XXXXXXXXXXXXXXXXX      XXXXXXXXXXXXXXXXXXXXXXX      XX                 ",
    "  XXXXXXXXXXXXXXXXXX     XXXXXXXXXXXXXXXXXXXXXXXXXX   XXXX                ",
    "   XXXXXXXXXXXXXXXX     XXXXXXXXXXXXXXXXXXXXXXXXXXX  XXXXXX               ",
    "    XXXXXXXXXXXXX        XXXXXXXXXXXXXXXXXXXXXXXXX    XXX                 ",
    "     XXXXXXXXXX           XXXXXXXXXXXXXXXXXXXXXXX                          ",
    "      XXXXXXXX             XXXXXXXXXXXXXXXXXXXXX        X                  ",
    "       XXXXXX               XXXXXXXXXXXXXXXXXXX       XXX                  ",
    "        XXXX                 XXXXXXXXXXXXXXXXX       XXXXX                 ",
    "         XX                   XXXXXXXXXXXXXX        XXXXXXX               ",
    "         XX                    XXXXXXXXXXXX         XXXXXXXX              ",
    "          X                     XXXXXXXXXX          XXXXXXXXX             ",
    "          X                      XXXXXXXX           XXXXXXXXXX            ",
    "          X                       XXXXXX             XXXXXXXX             ",
    "          X                        XXXX               XXXXXX              ",
    "          X                         XX                 XXXX               ",
    "          X                          X                  XX                ",
    "         XX                          X                   X                ",
    "         XX                          X                                    ",
    "         X                           X                                    ",
    "         X                           X                     XXX            ",
    "         X                           X                    XXXXX           ",
    "        X                            X                     XXX            ",
    "        X                            X                      X             ",
    "        X                            X                                    ",
    "       X                             X                                    ",
    "       X                             X                                    ",
    "      X                              X                                    ",
    "      X                              X                                    ",
]
# pins: (story_no, map_col, map_row)
PINS = [(2, 41, 4), (1, 43, 8), (3, 56, 11), (4, 16, 6), (5, 44, 9), (6, 47, 10),
        (7, 37, 4), (8, 40, 15), (9, 55, 13), (11, 19, 6), (12, 58, 5), (13, 46, 11)]

HEROES = [
    ("GAZA · WAR", ill_gaza, "Israeli strikes kill at least eight in Gaza",
     "Overnight strikes hit Deir al-Balah and Gaza City, medics said. Israel said it killed Khaled Abu Nada, who ran Hamas economic and education affairs.",
     "AP · Reuters — CONFIRMED"),
    ("KYIV · WAR", ill_kyiv, "Ballistic missiles and 113 drones hit Ukraine",
     "Russia attacked overnight with Iskander, Tsirkon and S-400 missiles plus 113 drones. Seven people were wounded at a Kyiv shopping centre, the mayor said.",
     "AP · Ukraine AF — CONFIRMED"),
    ("BANGKOK · DISASTER", ill_refinery, "Refinery blast injures nine in Bangkok",
     "An explosion and fire at the Bangchak refinery forced evacuations in Phra Khanong. The fire was put out within the hour; production halted.",
     "AP · AFP — CONFIRMED"),
]

CARDS = [
    ("box", "Tariff backlash builds", "Partners push back on the US plan for 14 economies; China warns it could retaliate.", "Reuters — REPORTED"),
    ("mega", "Katz: disarm or offensive", "Israel's defence minister threatens Gideon's Chariots II and moving 1m Gazans south.", "Official post — OFFICIAL"),
    ("ship", "Tanker blast near Dubai", "A tanker 93km west of Dubai reported an explosion from an unknown projectile.", "UKMTO — REPORTED"),
    ("eu", "EU leaders far apart", "Brussels talks stall on the next budget and Ukraine funding; leaders say deal needed this year.", "Live reports — REPORTED"),
    ("virus", "Congo Ebola toll rises", "Government data put confirmed cases at 12,021 with 5,904 deaths, Reuters reported.", "Reuters — OFFICIAL"),
    ("mine", "Rain halts mine rescue", "Heavy rain paused the search in Bogor: 13 miners dead, 13 still trapped 100m down.", "Reuters — CONFIRMED"),
    ("chart", "Korea hikes, markets steady", "Bank of Korea raised rates to 3.25% on a chip boom; Brent held near $94.30.", "Reports — CONFIRMED"),
    ("balloon", "Storm blacks out 836k homes", "A Thanksgiving nor'easter cut power to 836,000 US homes; Macy's 100th parade shifts to Saturday.", "Reuters · AP — CONFIRMED"),
    ("rocket", "Kim urges tactical nukes", "State media reported Kim Jong Un calling wider tactical-nuclear deployment urgent.", "KCNA via reports — REPORTED"),
    ("ship", "Strikes reported in Sanaa", "Houthi media reported overnight strikes on Yemen's rebel-held capital; residents heard blasts.", "Houthi media — CLAIM"),
]

BRIEFS = [
    "Egypt detains driver after Wed Cairo tanker fire killed 31 (AP)",
    "Ukraine staff: 2,319 Russian losses in a day, 167 clashes (CLAIM)",
    "Russian strikes on 33 Kherson settlements kill one (reports)",
    "N. Korea suspends military support to Russia — Kyiv intel (CLAIM)",
    "UK to invest £9.5m in 200MW Ukrainian wind farm (reports)",
    "Poland plans limited no-fly zone on eastern border (reports)",
    "Kushner: Putin showed no interest in a ceasefire (reports)",
    "Judges doubt bribery case against Netanyahu (reports)",
    "UN warns Yemen hunger crisis is deepening (AP)",
    "Houthis strike Jizan port, minor damage (reports)",
    "Bank of England warns AI financing risks stability (DJ)",
    "BOJ's Tamura urges timely rate hikes (DJ)",
    "US jobless claims fall 13,000 to 189,000 (DJ)",
    "Thanksgiving dinner for 10 costs $58.63, up 6% (Farm Bureau)",
    "Zelenskyy warns Russia preparing new massive attack (reports)",
    "Trump demands probe of GDP revision to 4.3% (reports)",
    "Second judge blocks birthright citizenship order (reports)",
    "Strobe Talbott, ex-deputy secretary of state, dies at 80 (AP)",
    "ILT20: Dubai Capitals beat Desert Vipers by 45 runs (reports)",
    "Chess: Gukesh draws Sindarov in 20 moves, game 2 (reports)",
]

NUMBERS = [("113", "drones overnight"), ("14", "tariff economies"),
           ("12,021", "Ebola cases, Congo"), ("836k", "US homes without power"),
           ("$94.30", "Brent crude"), ("3.25%", "Korea base rate")]

REGIONS = [("EUROPE", 7), ("MIDDLE EAST", 7), ("AMERICAS", 6), ("EAST ASIA", 3),
           ("SE ASIA", 2), ("SOUTH ASIA", 2), ("AFRICA", 2), ("WORLD", 4)]

TIMELINE = ["00:26 Russia's overnight attack reported", "05:42 Gaza strike reported",
            "07:25 Ukraine staff losses update", "07:48 Bangkok blast warning",
            "09:48 US futures steady", "12:27 Katz threat reported", "21:06 US outages pass 836,000"]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    # masthead
    d.text((M, 14), "THE WORLD IN ONE DAY", font=F(SERIF_B, 30), fill=INK)
    d.text((W - M - d.textlength("No. 26 · THURSDAY", font=F(SANS_B, 13)), 22),
           "No. 26 · THURSDAY", font=F(SANS_B, 13), fill=GREY)
    d.line([M, 52, W - M, 52], fill=INK, width=3)
    date = "Thursday 26 November 2026"
    f = F(SERIF_B, 52)
    d.text(((W - d.textlength(date, font=f)) / 2, 58), date, font=f, fill=INK)
    lead = "Gaza strikes kill at least eight · 113 drones over Ukraine · Bangkok refinery blast"
    f2 = F(SANS_B, 17)
    d.text(((W - d.textlength(lead, font=f2)) / 2, 118), lead, font=f2, fill=RED)
    d.line([M, 144, W - M, 144], fill=INK, width=2)
    # numbers strip
    d.text((M, 150), "THE DAY IN NUMBERS", font=F(SANS_B, 12), fill=GREY)
    bw = (W - 2 * M) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = M + i * bw
        d.rectangle([x + 2, 166, x + bw - 2, 210], fill=LIGHT, outline=INK, width=1)
        fn = F(SERIF_B, 22)
        d.text((x + (bw - d.textlength(num, font=fn)) / 2, 170), num, font=fn, fill=INK)
        text_block(d, x + 6, 196, lab, F(SANS, 9), bw - 12, 10, GREY, maxlines=1)
    # region bar
    y = 216
    d.text((M, y), "WHERE:  " + "  ·  ".join(f"{r} {n}" for r, n in REGIONS),
           font=F(SANS_B, 13), fill=BLUE)
    # timeline
    y = 238
    d.text((M, y), "THURSDAY IN UTC:  " + "  ·  ".join(TIMELINE[:4]), font=F(SANS, 12), fill=INK)
    d.text((M, y + 16), "  ·  ".join(TIMELINE[4:]), font=F(SANS, 12), fill=INK)
    d.line([M, y + 36, W - M, y + 36], fill=INK, width=2)
    # heroes
    y = 282
    cw = (W - 2 * M - 16) // 3
    for i, (tag, ill, head, body, src) in enumerate(HEROES):
        x = M + i * (cw + 8)
        d.text((x, y), f"{i+1} · {tag}", font=F(SANS_B, 12), fill=RED)
        ill(d, x, y + 18, cw, 74)
        yy = text_block(d, x, y + 98, head, F(SERIF_B, 17), cw, 20, INK, maxlines=2)
        yy = text_block(d, x, yy + 2, body, F(SANS, 11.5), cw, 14, INK, maxlines=4)
        d.text((x, yy + 2), src, font=F(SANS_B, 10), fill=GREY)
    d.line([M, 478, W - M, 478], fill=INK, width=2)
    # illustrated cards 4-13
    y = 486
    cw = (W - 2 * M - 32) // 5
    for i, (kind, head, body, src) in enumerate(CARDS):
        x = M + (i % 5) * (cw + 8)
        yy = y + (i // 5) * 92
        icon(d, kind, x, yy, 30)
        d.text((x + 36, yy + 2), str(i + 4), font=F(SERIF_B, 18), fill=RED)
        ty = text_block(d, x, yy + 34, head, F(SANS_B, 12), cw, 14, INK, maxlines=2)
        ty = text_block(d, x, ty, body, F(SANS, 10), cw, 12, INK, maxlines=3)
        d.text((x, ty), src, font=F(SANS_B, 8.5), fill=GREY)
    d.line([M, 676, W - M, 676], fill=INK, width=2)
    # briefs
    y = 684
    d.text((M, y), "ALSO ON THURSDAY", font=F(SANS_B, 13), fill=INK)
    half = (len(BRIEFS) + 1) // 2
    for i, b in enumerate(BRIEFS):
        col = 0 if i < half else 1
        row = i if i < half else i - half
        x = M + col * ((W - 2 * M) // 2 + 6)
        d.text((x, y + 20 + row * 12), f"{i+14}. {b}", font=F(SANS, 10.5), fill=INK)
    # map
    d.text((M, 832), "WHERE IT HAPPENED", font=F(SANS_B, 12), fill=INK)
    mx, my, cellx, celly = M + 254, 850, 6.5, 3.0
    for r, row in enumerate(MAP):
        for c, ch in enumerate(row):
            if ch == "X":
                px, py = mx + c * cellx, my + r * celly
                d.ellipse([px, py, px + 3.6, py + 2.2], fill=(110, 130, 155))
    for n, c, r in PINS:
        px, py = mx + c * cellx, my + r * celly
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED)
        t = str(n)
        d.text((px - d.textlength(t, font=F(SANS_B, 8)) / 2, py - 4), t, font=F(SANS_B, 8), fill=(255, 255, 255))
    # footer
    d.line([M, 952, W - M, 952], fill=INK, width=2)
    text_block(d, M, 956,
               "DATE CHECK: every story above happened or was first reported on Thursday 26 November 2026 (wires read to 23:59 UTC). "
               "Left out as earlier-day: US tariff proposal announced 25 Nov (26 Nov reactions covered), Cairo fire Wed evening 25 Nov, Shenzhou-24 docking 25 Nov, Champions League Wed night.",
               F(SANS, 10), 640, 12, INK, maxlines=4)
    text_block(d, M + 660, 956,
               "HOW SURE: CONFIRMED = 2+ outlets · OFFICIAL = on record · REPORTED = one outlet · CLAIM = one side's account. Scenes drawn in code, not photographs.",
               F(SANS, 10), 316, 12, INK, maxlines=4)

    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        img.save(out, optimize=False)
    except OSError:
        img.save("entry.png", optimize=False)


if __name__ == "__main__":
    main()
