#!/usr/bin/env python3
"""Friday 4 December 2026 - a one-day world front page (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (15, 42, 68); NAVY2 = (22, 61, 96); PAPER = (247, 243, 234)
INK = (26, 26, 26); MUT = (95, 95, 95); RED = (192, 57, 43)
TEAL = (18, 120, 110); GOLD = (201, 150, 39); WHITE = (255, 255, 255)
CREAM = (238, 228, 205); LINE = (205, 198, 182)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"]
def font(name, size):
    for d in FONT_DIRS:
        p = d + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def serif(size, bold=True):
    return font("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf", size)
def sans(size, bold=False):
    return font("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, maxw, leading, max_lines=9):
    for i, ln in enumerate(wrap(text, fnt, maxw)[:max_lines]):
        d.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return y + min(len(wrap(text, fnt, maxw)), max_lines) * leading

def chip(x, y, label):
    col = {"CONFIRMED": TEAL, "OFFICIAL": NAVY2, "CLAIM": RED}[label]
    f = sans(9, True); w = int(d.textlength(label, font=f)) + 14
    d.rounded_rectangle([x, y, x + w, y + 16], 8, fill=col)
    d.text((x + 7, y + 2), label, font=f, fill=WHITE)
    return w

def art(x, y, w, h, kind, bg):
    """Simple, tidy vector scene per story kind (clipped to its strip)."""
    global d
    target_h = h
    draw_h = 60 if h < 40 else h
    layer = Image.new("RGB", (w, draw_h), bg)
    real, d = d, ImageDraw.Draw(layer)
    real_x, real_y = x, y
    x, y = 0, 0
    h = draw_h
    cx, cy = x + w // 2, y + h // 2
    if kind == "flag":  # half-mast flag
        d.line([cx - 40, y + 8, cx - 40, y + h - 6], fill=WHITE, width=4)
        d.rectangle([cx - 40, cy - 4, cx + 34, cy + 14], fill=(70, 130, 200))
        d.rectangle([cx - 40, cy + 5, cx + 34, cy + 14], fill=(240, 200, 60))
        for bx, bh in [(cx + 52, 22), (cx + 72, 32), (cx + 94, 18)]:
            d.rectangle([bx, y + h - 6 - bh, bx + 16, y + h - 6], fill=(35, 70, 105))
    elif kind == "chart_up":
        for i, bh in enumerate([14, 24, 20, 38]):
            bx = cx - 62 + i * 34
            d.rectangle([bx, y + h - 8 - bh, bx + 22, y + h - 8], fill=WHITE)
        d.line([cx - 66, y + h - 20, cx + 62, y + 10], fill=GOLD, width=4)
        d.polygon([(cx + 62, y + 8), (cx + 46, y + 10), (cx + 60, y + 24)], fill=GOLD)
    elif kind == "tanker":
        d.polygon([(cx - 70, cy + 12), (cx + 70, cy + 12), (cx + 52, cy + 26), (cx - 52, cy + 26)], fill=WHITE)
        d.rectangle([cx - 46, cy - 8, cx + 30, cy + 12], fill=GOLD)
        d.rectangle([cx + 38, cy - 18, cx + 56, cy + 12], fill=WHITE)
        for i in range(5):
            wx = x + 18 + i * (w - 36) // 4
            d.arc([wx - 14, y + h - 16, wx + 14, y + h - 2], 180, 360, fill=(150, 200, 230), width=3)
        d.ellipse([cx - 88, cy + 16, cx - 72, cy + 32], fill=RED)
    elif kind == "train":
        d.rounded_rectangle([cx - 64, cy - 18, cx + 64, cy + 16], 8, fill=WHITE)
        for i in range(5):
            d.rectangle([cx - 54 + i * 24, cy - 10, cx - 38 + i * 24, cy + 2], fill=NAVY2)
        d.line([x + 10, y + h - 8, x + w - 10, y + h - 8], fill=WHITE, width=3)
        for i in range(9):
            tx = x + 16 + i * (w - 32) // 8
            d.line([tx, y + h - 12, tx, y + h - 4], fill=WHITE, width=2)
    elif kind == "gavel":
        d.line([cx - 8, cy + 2, cx + 44, cy + 22], fill=WHITE, width=7)
        d.rounded_rectangle([cx - 46, cy - 20, cx + 2, cy + 2], 5, fill=GOLD)
        d.rectangle([cx - 58, cy + 20, cx + 10, cy + 26], fill=WHITE)
    elif kind == "missile":
        d.line([cx - 58, cy + 20, cx + 30, cy - 18], fill=WHITE, width=5)
        d.polygon([(cx + 30, cy - 18), (cx + 12, cy - 16), (cx + 26, cy - 2)], fill=GOLD)
        for r in (10, 18, 26):
            d.arc([cx + 40 - r, cy - 24 - r // 2, cx + 40 + r, cy - 24 + r // 2], 300, 80, fill=RED, width=3)
        d.rectangle([x + 12, y + h - 14, x + 44, y + h - 4], fill=WHITE)
        d.rectangle([x + 50, y + h - 22, x + 74, y + h - 4], fill=WHITE)
    elif kind == "sun":
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(245, 180, 40))
        for dx, dy in [(0, -32), (0, 32), (-32, 0), (32, 0), (-23, -23), (23, -23), (-23, 23), (23, 23)]:
            d.line([cx + dx * 0.75, cy + dy * 0.75, cx + dx, cy + dy], fill=(245, 180, 40), width=4)
    elif kind == "chart_down":
        pts = [(cx - 64, cy - 16), (cx - 30, cy - 22), (cx + 2, cy - 4), (cx + 34, cy + 6), (cx + 64, cy + 20)]
        d.line(pts, fill=RED, width=5)
        d.polygon([(cx + 64, cy + 22), (cx + 46, cy + 20), (cx + 60, cy + 6)], fill=RED)
        d.line([cx - 70, y + h - 8, cx + 70, y + h - 8], fill=WHITE, width=2)
    elif kind == "chart_wave":
        pts = [(cx - 66, cy + 18), (cx - 34, cy - 20), (cx - 4, cy - 24), (cx + 28, cy + 2), (cx + 62, cy + 16)]
        d.line(pts, fill=WHITE, width=5)
        d.ellipse([cx - 10, cy - 30, cx + 2, cy - 18], fill=GOLD)
    elif kind == "jobs":
        for i, bh in enumerate([30, 26, 32, 12]):
            bx = cx - 60 + i * 32
            d.rectangle([bx, y + h - 8 - bh, bx + 20, y + h - 8], fill=RED if i == 3 else WHITE)
    elif kind == "music":
        d.ellipse([cx - 30, cy + 6, cx - 8, cy + 24], fill=WHITE)
        d.ellipse([cx + 22, cy + 2, cx + 44, cy + 20], fill=WHITE)
        d.line([cx - 10, cy + 12, cx - 10, cy - 22], fill=WHITE, width=4)
        d.line([cx + 42, cy + 8, cx + 42, cy - 26], fill=WHITE, width=4)
        d.polygon([(cx - 10, cy - 22), (cx + 42, cy - 26), (cx + 42, cy - 14), (cx - 10, cy - 10)], fill=GOLD)
    elif kind == "summit":
        d.ellipse([cx - 44, cy - 22, cx - 16, cy + 6], fill=WHITE)
        d.ellipse([cx + 16, cy - 22, cx + 44, cy + 6], fill=GOLD)
        d.arc([cx - 30, cy - 6, cx + 30, cy + 34], 20, 160, fill=WHITE, width=5)
        d.rectangle([cx - 62, cy + 22, cx + 62, cy + 27], fill=WHITE)
    elif kind == "strike":
        d.rounded_rectangle([cx - 58, cy - 14, cx + 20, cy + 14], 7, fill=WHITE)
        d.line([cx - 52, cy + 22, cx + 58, cy - 22], fill=RED, width=6)
        d.ellipse([cx + 34, cy - 14, cx + 62, cy + 14], outline=WHITE, width=3)
        d.line([cx + 48, cy - 20, cx + 48, cy + 2], fill=WHITE, width=3)
    if draw_h != target_h:
        layer = layer.resize((w, target_h))
    img.paste(layer, (real_x, real_y))
    d = real

# ---------- Header ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 122], fill=GOLD)
d.text((24, 13), "T H E   W O R L D   I N   O N E   D A Y", font=sans(13, True), fill=(240, 205, 120))
d.text((24, 34), "Friday 4 December 2026", font=serif(47), fill=WHITE)
d.text((24, 92), "Every story below happened, or was first reported, on this date.", font=sans(12), fill=(190, 205, 225))
d.rectangle([836, 16, 1000, 102], outline=(120, 150, 185), width=2)
d.text((918, 26), "13", font=serif(34), fill=WHITE, anchor="ma")
d.text((918, 68), "STORIES  ·  1 DAY", font=sans(11, True), fill=(240, 205, 120), anchor="ma")

# ---------- Subline ----------
d.rectangle([0, 122, W, 150], fill=CREAM)
sub = "Kyiv mourns 13   ·   India raises rates   ·   Hormuz mine claim   ·   Sydney hits 41.7°C"
d.text((512, 128), sub, font=sans(14, True), fill=NAVY, anchor="ma")

# ---------- Numbers strip ----------
d.rectangle([24, 158, 1000, 210], fill=WHITE, outline=LINE, width=1)
d.rectangle([24, 158, 148, 210], fill=NAVY)
text_block(34, 166, "FRIDAY IN NUMBERS", sans(12, True), WHITE, 108, 16, 2)
numbers = [("13", "Kyiv dead"), ("6.00%", "India repo rate"), ("~20%", "OpenAI rev. gap"),
           ("+21%", "Kospi from Nov low"), ("41.7°C", "Sydney airport"), ("5–3", "chess, after Game 9")]
for i, (val, lab) in enumerate(numbers):
    x = 148 + i * 142
    if i:
        d.line([x, 166, x, 202], fill=LINE, width=1)
    d.text((x + 71, 163), val, font=serif(25), fill=RED if i in (0, 4) else NAVY, anchor="ma")
    d.text((x + 71, 193), lab, font=sans(10), fill=MUT, anchor="ma")

# ---------- Lead cards ----------
leads = [
    ("flag", NAVY2, "1 · KYIV, UKRAINE", "Kyiv mourns 13 killed",
     "Flags flew at half-mast and entertainment was cancelled after strikes on 2–3 Dec hit homes and the Obolon mall.",
     "Thirteen civilians dead in two days.", "Kyiv City Admin / Reuters", "CONFIRMED"),
    ("chart_up", TEAL, "2 · NEW DELHI, INDIA", "India surprises with a rate rise",
     "The RBI lifted the repo rate to 6.00% from 5.50% (+0.50) as inflation ran above the 6% ceiling; growth outlook 7.5%.",
     "Borrowing costs shift for 1.4 billion people.", "RBI / Reuters", "OFFICIAL"),
    ("tanker", (30, 90, 130), "3 · STRAIT OF HORMUZ", "Iran says more tankers hit mines",
     "The IRGC claimed more tankers struck sea mines amid the US blockade. No ship was named; the claim is unverified.",
     "A fifth of the world's oil passes Hormuz.", "IRGC / CBS / CENTCOM", "CLAIM"),
]
for i, (kind, bg, place, head, detail, why, src, tag) in enumerate(leads):
    x = 24 + i * 328; y = 218; w = 320; h = 252
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    d.rectangle([x, y, x + w, y + 6], fill=RED if i == 0 else (TEAL if i == 1 else GOLD))
    art(x, y + 6, w, 58, kind, bg)
    d.text((x + 14, y + 70), place, font=sans(10, True), fill=RED)
    yy = text_block(x + 14, y + 86, head, serif(21), INK, w - 28, 25, 2)
    yy = text_block(x + 14, max(yy + 2, y + 138), detail, sans(11.5), (55, 55, 55), w - 28, 15, 4)
    d.rectangle([x + 14, y + 198, x + w - 14, y + 198 + 26], fill=(244, 238, 224))
    d.text((x + 20, y + 203), "WHY IT MATTERS  ", font=sans(9, True), fill=NAVY)
    text_block(x + 20 + 104, y + 201, why, sans(10.5), INK, w - 28 - 110, 13, 2)
    d.text((x + 14, y + 232), src, font=sans(10), fill=MUT)
    chip(x + w - 14 - (92 if tag == "CONFIRMED" else 74 if tag == "OFFICIAL" else 58), y + 230, tag)

# ---------- Small cards (10) ----------
cards = [
    ("train", (70, 90, 120), "4 · PYONGYANG", "Kim home by train at dawn",
     "First state visit to China ends with a dawn arrival.", "KCNA", "OFFICIAL"),
    ("gavel", (110, 70, 90), "5 · MANILA", "Sara Duterte takes the stand",
     "Vice-president faces impeachment-trial questioning.", "Philstar / Nikkei", "CONFIRMED"),
    ("missile", (90, 90, 60), "6 · RIYADH", "Missile downed over Riyadh",
     "Saudis intercept a Houthi missile, a second night.", "SPA", "OFFICIAL"),
    ("strike", (60, 110, 90), "7 · ITALY", "Strike halts trains, hits flights",
     "A 24-hour general strike stops rail, disrupts air.", "Wire reports", "CONFIRMED"),
    ("sun", (190, 110, 40), "8 · SYDNEY", "Sydney swelters at 41.7°C",
     "Airport heat peak; total fire bans in force.", "BoM", "OFFICIAL"),
    ("chart_down", (70, 70, 110), "9 · WALL STREET", "AI stocks slide on OpenAI gap",
     "Revenue ~20% below internal goal, WSJ reports.", "WSJ", "CLAIM"),
    ("chart_wave", (40, 120, 130), "10 · SEOUL", "Kospi soars, then sinks 5%",
     "+21% from its Nov low, then a 5% closing fall.", "Yonhap", "CONFIRMED"),
    ("jobs", (100, 80, 60), "11 · WASHINGTON", "US payrolls shrink by 6,000",
     "Forecast was +90,000; jobless rate 4.0%.", "BLS", "OFFICIAL"),
    ("music", (120, 60, 110), "12 · KAMPALA", "Kampala farewells Chameleone",
     "Requiem and tribute honours for the singer.", "Monitor", "CONFIRMED"),
    ("summit", (50, 130, 90), "13 · MONTEVIDEO", "Mercosur summit opens",
     "Milei and Lula meet in Uruguay's capital.", "Reuters", "CONFIRMED"),
]
for i, (kind, bg, place, head, detail, src, tag) in enumerate(cards):
    col, row = i % 5, i // 5
    x = 24 + col * 197; y = 478 + row * 126; w = 188; h = 118
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    art(x, y, w, 30, kind, bg)
    pw = int(d.textlength(place, font=sans(9.5, True))) + 14
    d.rounded_rectangle([x + 5, y + 5, x + 5 + pw, y + 25], 6, fill=NAVY)
    d.text((x + 12, y + 8), place, font=sans(9.5, True), fill=WHITE)
    yy = text_block(x + 9, y + 36, head, serif(13.5), INK, w - 18, 16, 2)
    text_block(x + 9, max(yy + 1, y + 70), detail, sans(10), (60, 60, 60), w - 18, 13, 2)
    d.text((x + 9, y + 100), src, font=sans(9), fill=MUT)
    cw = 84 if tag == "CONFIRMED" else 68 if tag == "OFFICIAL" else 52
    chip(x + w - 9 - cw, y + 98, tag)

# ---------- Map + ALSO ----------
my = 738
d.rectangle([24, my, 544, my + 208], fill=(225, 236, 242), outline=LINE, width=1)
d.text((38, my + 10), "WHERE IT HAPPENED", font=sans(12, True), fill=NAVY)
# crude continents as soft polygons inside map box (x 38..530, y my+36..my+196)
def poly(pts, fill=(170, 195, 165)):
    d.polygon([(38 + px * 492, my + 36 + py * 160) for px, py in pts], fill=fill)
poly([(0.02,0.18),(0.16,0.08),(0.27,0.14),(0.26,0.34),(0.19,0.44),(0.10,0.40),(0.03,0.30)])          # N America
poly([(0.20,0.50),(0.29,0.52),(0.30,0.72),(0.25,0.94),(0.21,0.78),(0.18,0.60)])                        # S America
poly([(0.44,0.16),(0.56,0.10),(0.60,0.24),(0.52,0.34),(0.45,0.30)])                                    # Europe
poly([(0.45,0.38),(0.58,0.36),(0.62,0.55),(0.55,0.78),(0.49,0.70),(0.44,0.52)])                        # Africa
poly([(0.60,0.12),(0.86,0.08),(0.94,0.24),(0.88,0.42),(0.74,0.50),(0.63,0.36),(0.59,0.24)])            # Asia
poly([(0.80,0.66),(0.93,0.62),(0.95,0.80),(0.84,0.86),(0.79,0.76)])                                    # Australia
pins = [(0.535,0.24),(0.685,0.40),(0.615,0.36),(0.845,0.30),(0.835,0.46),(0.585,0.40),(0.50,0.28),
        (0.915,0.80),(0.13,0.30),(0.855,0.33),(0.22,0.32),(0.545,0.58),(0.265,0.80)]
for n, (px, py) in enumerate(pins, 1):
    cxp, cyp = 38 + px * 492, my + 36 + py * 160
    d.ellipse([cxp - 10, cyp - 10, cxp + 10, cyp + 10], fill=RED, outline=WHITE, width=2)
    d.text((cxp, cyp - 6), str(n), font=sans(10, True), fill=WHITE, anchor="ma")
d.text((38, my + 188), "Pins match story numbers 1–13 above.", font=sans(9.5), fill=MUT)

ax = 556
d.rectangle([ax, my, 1000, my + 208], fill=NAVY)
d.text((ax + 16, my + 10), "ALSO ON FRIDAY", font=sans(12, True), fill=(240, 205, 120))
also = [
    "Chess: Sindarov leads 5–3 after Game 9",
    "Bolton sentencing in Maryland",
    "ICC: Duterte trial, day five",
    "Rubio meets UK, French, German aides",
    "Hanukkah: first candle at sundown",
    "Gambia vote eve; Barrow seeks 3rd term",
    "South Africa: storm warnings, 8 provinces",
    "Yoon drone-case term cut to 23 years",
    "Court: Woolworths discounts misled",
    "COSAFA U-17 opens in Maputo",
]
for i, line in enumerate(also):
    yy = my + 36 + i * 17
    d.ellipse([ax + 16, yy + 4, ax + 22, yy + 10], fill=GOLD)
    d.text((ax + 30, yy), line, font=sans(11.5), fill=WHITE)

# ---------- Footer ----------
fy = 954
d.rectangle([24, fy, 1000, 1008], fill=WHITE, outline=LINE, width=1)
d.text((38, fy + 7), "DATE CHECK — left out, not 4 Dec:", font=sans(10.5, True), fill=RED)
excl = ("Bitcoin plunge (3 Dec) · Darfur drone (3 Dec) · England flu (3 Dec) · Riyadh tower debris (3 Dec) · "
        "Gaza force (3 Dec) · WMO El Niño (3 Dec) · Warren Buffett dies (1 Dec)")
text_block(38, fy + 24, excl, sans(10), (60, 60, 60), 640, 13, 2)
lx = 700
for tag in ("CONFIRMED", "OFFICIAL", "CLAIM"):
    lx += chip(lx, fy + 8, tag) + 8
d.text((700, fy + 30), "chip = how firm the report is", font=sans(9.5), fill=MUT)

# Layout note: every panel sits on a 24px margin grid; story numbers
# 1-13 on the cards match the pins on the map panel exactly.
# Chips grade how firm each report is: CONFIRMED, OFFICIAL, or CLAIM.
def save():
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"), optimize=True)
    try:
        os.makedirs("/output", exist_ok=True)
        img.save("/output/entry.png", optimize=True)
    except OSError:
        pass

if __name__ == "__main__":
    save()
