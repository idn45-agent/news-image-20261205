#!/usr/bin/env python3
"""Generator gambar berita satu hari: Sabtu 5 Desember 2026 (1024x1024 JPEG).

Geometri panel: masthead besar, 1 hero, 6 panel besar, strip 26 brief
(10 brief 2 baris + 16 brief 1 baris, tipe tetap 20px).
Total 33 cerita. Semua teks diukur dengan font asli dan di-assert muat
di kotaknya; render gagal keras bila ada teks meluber.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os, sys

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

FB = lambda s: font("DejaVuSans-Bold.ttf", s)
FR = lambda s: font("DejaVuSans.ttf", s)

PAPER = (247, 243, 234)
INK = (20, 33, 61)
NAVY = (13, 27, 46)
RED = (179, 0, 27)
GOLD = (201, 138, 20)
TEAL = (13, 110, 110)
GREY = (90, 96, 110)
WHITE = (255, 255, 255)
SKY = (168, 205, 235)
PANEL_BG = (255, 253, 247)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, f):
    return d.textlength(text, font=f)

def wrap(text, f, maxw, maxlines, label):
    """Wrap per kata; assert jumlah baris <= maxlines dan tiap baris muat."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, f) <= maxw:
            cur = t
        else:
            assert cur, f"kata terlalu panjang: {label}: {w}"
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    assert len(lines) <= maxlines, f"{label}: {len(lines)} baris > {maxlines}: {text!r}"
    for ln in lines:
        assert tw(ln, f) <= maxw + 0.5, f"{label}: baris meluber: {ln!r}"
    return lines

def draw_lines(x, y, lines, f, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill); y += lh
    return y

def wrap_mixed(prefix, rest, fpre, frest, maxw, maxlines, label):
    """Wrap teks dengan prefix bold: lebar prefix diukur font bold asli."""
    pw = tw(prefix, fpre)
    assert pw < maxw, f"{label}: prefix terlalu lebar"
    words = rest.split()
    lines, cur, first = [], "", True
    for w in words:
        avail = maxw - (pw if first else 0)
        t = (cur + " " + w).strip()
        if tw(t, frest) <= avail:
            cur = t
        else:
            lines.append(cur); cur = w; first = False
    if cur: lines.append(cur)
    assert len(lines) <= maxlines, f"{label}: {len(lines)} baris > {maxlines}: {prefix} {rest!r}"
    return lines

# ---------------- MASTHEAD ----------------
d.rectangle([0, 0, W, 90], fill=NAVY)
mast = "SATURDAY 5 DECEMBER 2026"
fm = FB(50)
assert tw(mast, fm) <= W - 40
d.text(((W - tw(mast, fm)) / 2, 8), mast, font=fm, fill=WHITE)
sub = "The world on Saturday 5 December 2026  ·  33 stories  ·  10 regions"
fs = FR(21)
assert tw(sub, fs) <= W - 40
d.text(((W - tw(sub, fs)) / 2, 60), sub, font=fs, fill=(210, 220, 240))

# ---------------- HERO: KYIV ----------------
HX, HY, HW, HH = 16, 98, 992, 158
d.rectangle([HX, HY, HX + HW, HY + HH], fill=PANEL_BG, outline=INK, width=2)
# scene hero (kiri, terkurung 400x178)
SX, SY, SW, SH = HX + 8, HY + 8, 396, HH - 16
d.rectangle([SX, SY, SX + SW, SY + SH], fill=(30, 42, 72))
# bulan + bintang
d.ellipse([SX + 330, SY + 14, SX + 362, SY + 46], fill=(240, 230, 190))
for bx, by in [(40, 20), (110, 34), (210, 16), (280, 40), (70, 60), (170, 52)]:
    d.ellipse([SX + bx, SY + by, SX + bx + 4, SY + by + 4], fill=WHITE)
# skyline gedung
buildings = [(8, 70, 44), (56, 96, 38), (98, 58, 48), (150, 88, 40), (194, 66, 46), (244, 100, 40), (288, 74, 44), (336, 92, 48)]
for bx, bh, bw in buildings:
    x0, y1 = SX + bx, SY + SH - 6
    d.rectangle([x0, y1 - bh, x0 + bw, y1], fill=(16, 22, 40))
    for wy in range(y1 - bh + 8, y1 - 8, 14):
        for wx in range(x0 + 6, x0 + bw - 6, 12):
            if (wx * 7 + wy * 13) % 3:
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(250, 205, 90))
# lintasan misil + ledakan (mulai di kanan chip label agar tidak menimpa chip)
for x0, y0, x1, y1 in [(170, 8, 250, 104), (250, 10, 340, 92), (90, 44, 150, 96)]:
    d.line([SX + x0, SY + y0, SX + x1, SY + y1], fill=(255, 150, 60), width=3)
    d.ellipse([SX + x1 - 5, SY + y1 - 5, SX + x1 + 5, SY + y1 + 5], fill=(255, 190, 70))
for cx, cy, r in [(150, 100, 17), (250, 108, 20), (340, 96, 15)]:
    for a in range(0, 360, 30):
        ex = SX + cx + r * math.cos(math.radians(a)); ey = SY + cy + r * math.sin(math.radians(a))
        d.line([SX + cx, SY + cy, ex, ey], fill=(255, 120, 40), width=3)
    d.ellipse([SX + cx - 7, SY + cy - 7, SX + cx + 7, SY + cy + 7], fill=(255, 220, 120))
# chip label scene
chip = "KYIV, UKRAINE"
fc = FB(19); cw = tw(chip, fc) + 18
d.rectangle([SX + 8, SY + 8, SX + 8 + cw, SY + 38], fill=RED)
d.text((SX + 17, SY + 12), chip, font=fc, fill=WHITE)
assert SX + 8 + cw <= SX + SW - 40, "chip hero menimpa bulan"
# teks hero (kanan)
TX = HX + 420; TW_ = HX + HW - TX - 14
fh = FB(35)
hlines = wrap("KYIV: 2 DEAD, 17 WOUNDED", fh, TW_, 1, "hero headline")
y = draw_lines(TX, HY + 10, hlines, fh, RED, 42)
ff = FR(21)
facts = ("Ballistic missiles hit homes overnight into Saturday, officials say. "
         "Six buildings struck in Dnipro district; Ukraine says 92 drones and "
         "25 cruise missiles intercepted. Russia says it hit military targets.")
flines = wrap(facts, ff, TW_, 4, "hero facts")
yend = draw_lines(TX, y + 4, flines, ff, INK, 23)
assert yend <= HY + HH - 4, "teks hero meluber bawah"

# ---------------- PANEL ----------------
# (label, headline, fakta, warna scene, jenis ikon)
PANELS = [
    ("STRAIT OF HORMUZ", "US F-16 DOWN, PILOT SAVED",
     "Pilot rescued by drone boat. Cause under investigation.",
     (20, 90, 140), "jet"),
    ("FUJIAN, CHINA", "TUNNEL FIRE KILLS 26",
     "Truck fire 23:50 Fri trapped a bus. 10 injured.",
     (140, 60, 20), "tunnel"),
    ("REKO DIQ, PAKISTAN", "MINE ATTACK: 9 DEAD",
     "8 hostages, 1 soldier killed; 7 attackers dead.",
     (110, 80, 20), "mine"),
    ("GAZA", "GAZA FORCE: 500 TROOPS",
     "500 troops in 60 days. Floods wreck aid tents.",
     (13, 110, 110), "tent"),
    ("FORT HOOD, TEXAS", "FORT HOOD: EXECUTED",
     "Killed 13 in 2009; first US firing squad since WWII.",
     (70, 70, 90), "star"),
    ("SPACE · CHINA", "CHINA SAMPLES TINY ASTEROID",
     "First samples 5 Dec 03:59 UTC; return due late 2027.",
     (30, 30, 70), "asteroid"),
]

def scene_icon(kind, x, y, w, h, col):
    d.rectangle([x, y, x + w, y + h], fill=col)
    cx, cy = x + w // 2, y + h // 2
    if kind == "jet":
        d.polygon([(cx - 26, cy + 8), (cx + 24, cy - 2), (cx + 30, cy + 4), (cx - 8, cy + 10)], fill=WHITE)
        d.polygon([(cx - 26, cy + 8), (cx - 34, cy - 8), (cx - 14, cy + 2)], fill=(200, 220, 240))
        d.line([x + 8, y + h - 7, x + w - 8, y + h - 7], fill=(140, 200, 240), width=3)
    elif kind == "tunnel":
        d.arc([cx - 30, cy - 12, cx + 30, cy + 26], 180, 360, fill=WHITE, width=5)
        d.polygon([(cx, cy - 12), (cx - 9, cy + 8), (cx + 9, cy + 8)], fill=(255, 160, 40))
        d.ellipse([cx - 4, cy + 2, cx + 4, cy + 12], fill=(255, 220, 120))
    elif kind == "mine":
        d.polygon([(cx - 32, cy + 12), (cx - 10, cy - 12), (cx + 6, cy + 12)], fill=(210, 180, 120))
        d.polygon([(cx - 2, cy + 12), (cx + 16, cy - 8), (cx + 32, cy + 12)], fill=(190, 155, 95))
        d.line([cx + 8, cy - 14, cx + 24, cy + 4], fill=WHITE, width=4)
    elif kind == "tent":
        d.polygon([(cx - 28, cy + 12), (cx, cy - 14), (cx + 28, cy + 12)], fill=WHITE)
        d.polygon([(cx - 8, cy + 12), (cx, cy - 2), (cx + 8, cy + 12)], fill=col)
        d.line([x + 8, y + h - 6, x + w - 8, y + h - 6], fill=(140, 220, 220), width=3)
    elif kind == "star":
        pts = []
        for i in range(10):
            r = 15 if i % 2 == 0 else 6
            a = math.radians(-90 + i * 36)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.polygon(pts, fill=(240, 210, 110))
    elif kind == "asteroid":
        d.polygon([(cx - 26, cy - 4), (cx - 10, cy - 14), (cx + 14, cy - 12), (cx + 26, cy + 2), (cx + 12, cy + 13), (cx - 14, cy + 12)], fill=(190, 190, 200))
        d.ellipse([cx - 8, cy - 6, cx, cy + 2], fill=(140, 140, 155))
        d.rectangle([cx + 20, cy - 16, cx + 34, cy - 10], fill=(250, 210, 90))
        d.line([cx + 20, cy - 10, cx + 8, cy - 2], fill=WHITE, width=3)

PY = 264; PW = 324; PH = 150; GAP = 8
for i, (label, head, fact, col, icon) in enumerate(PANELS):
    px = 16 + (i % 3) * (PW + GAP); py = PY + (i // 3) * (PH + GAP)
    d.rectangle([px, py, px + PW, py + PH], fill=PANEL_BG, outline=INK, width=2)
    scene_icon(icon, px + 8, py + 7, 92, 36, col)
    fl = FB(18)
    assert tw(label, fl) <= PW - 112, f"panel label meluber: {label}"
    d.text((px + 108, py + 15), label, font=fl, fill=col)
    fh2 = FB(28)
    hlines = wrap(head, fh2, PW - 16, 2, f"panel {i} headline")
    y = draw_lines(px + 8, py + 45, hlines, fh2, INK, 29)
    ff2 = FR(20)
    flines = wrap(fact, ff2, PW - 16, 2, f"panel {i} fact")
    yend = draw_lines(px + 8, y + 1, flines, ff2, (45, 52, 70), 21)
    assert yend <= py + PH - 2, f"panel {i} fakta meluber bawah"

# ---------------- STRIP ----------------
SY2 = PY + 2 * PH + GAP + 8
d.rectangle([16, SY2, 1008, SY2 + 34], fill=NAVY)
sh = "AROUND THE WORLD — SATURDAY 5 DECEMBER 2026 · 33 stories, 10 regions"
fsh = FB(21)
assert tw(sh, fsh) <= 992 - 20
d.text((26, SY2 + 6), sh, font=fsh, fill=WHITE)

# Brief per kolom: (prefix, teks, maks baris). Pola kolom 2,1,1,2,1,1,2,1,1,2,1,1,2
# -> 5 brief 2 baris (210px) + 8 brief 1 baris (168px) = 378px per kolom.
COL_L = [
    ("DOHA · MI6:", "600,000+ Russian troops killed, MI6 chief says; 1.6m casualties.", 2),
    ("MERCOSUR:", "Lula warns Brazil may deal alone.", 1),
    ("US JOBS:", "Nov payrolls -6,000; jobless 4.0%.", 1),
    ("GAMBIA:", "1.15m vote by marble as Barrow seeks 3rd term; results Sunday.", 2),
    ("SUDAN:", "UN slams strike on Nyala aid house.", 1),
    ("CUBA:", "Leaflets over Havana demand elections.", 1),
    ("NIGERIA:", "30+ killed, 1,000 homes burnt in Plateau attacks, group says.", 2),
    ("YEMEN:", "Houthi hits Saudi; Sanaa evacuation.", 1),
    ("HORMUZ:", "Iran: 3 tankers mined, unverified.", 1),
    ("LEBANON:", "Hezbollah chief vows protest campaign; 80+ security hurt.", 2),
    ("EUROPE:", "Lagarde offered Davos chair 2027.", 1),
    ("UK · NATO:", "Backs downing Russian missiles.", 1),
    ("MARKETS:", "Fri close: Nvidia -7.8%; S&P 500 -1.47%, Nasdaq -2.37%.", 2),
]
COL_R = [
    ("CRYPTO:", "Bitcoin under $50,000 first time since 2024; slide deepens Sat.", 2),
    ("GERMANY:", "AfD seeks 1st premier, 3 short.", 1),
    ("BELGIUM:", "PM sets Monday coalition talks.", 1),
    ("TUNISIA:", "23 migrants dead incl. 4 children; boat sinks, 14 rescued.", 2),
    ("BALI:", "Asia Forum: $194bn pipeline, 30+ deals.", 1),
    ("SPORT:", "Chelsea 3-0 Liverpool; Barca 4-1 Celta", 1),
    ("PAPUA:", "64 dead, 11,100+ displaced after riots, police say.", 2),
    ("US SPORT:", "Utah 34-33 Texas Tech on late TD.", 1),
    ("WOMEN'S WC:", "Ghana 7-0 PNG, SA 3-0 Uzbek.", 1),
    ("BANGLADESH:", "Talks open to free 3 hostages; ambush killed 4 guards.", 2),
    ("JAPAN:", "Bird flu hits Kyushu; 53,000 culled.", 1),
    ("MEXICO:", "Troops kill 8 gunmen in Sinaloa clash.", 1),
    ("CHIPS:", "TSMC adds $100bn US investment; total now $365bn.", 2),
]
assert len(COL_L) + len(COL_R) == 26
BY = SY2 + 38; BW = 492; LH = 21; STRIP_H = 378
fb = FB(20); fr = FR(20)

def word_font(w):
    return fb if any(ch.isdigit() for ch in w) else fr

def wrap_brief(pre, rest, maxw, maxlines, label):
    """Wrap brief: prefix bold + token berangka bold; lebar diukur per font token."""
    tokens = [(pre + " ", fb)] + [(w + " ", word_font(w)) for w in rest.split()]
    lines, cur, curw = [], [], 0.0
    for txt, f in tokens:
        wdt = tw(txt, f)
        if curw + wdt <= maxw or not cur:
            cur.append((txt, f)); curw += wdt
        else:
            lines.append(cur); cur = [(txt, f)]; curw = wdt
    if cur: lines.append(cur)
    assert len(lines) <= maxlines, f"{label}: {len(lines)} baris > {maxlines}: {pre} {rest!r}"
    for ln in lines:
        assert sum(tw(t, f) for t, f in ln) <= maxw + 0.5, f"{label}: baris meluber"
    return lines

for ci, col in enumerate((COL_L, COL_R)):
    bx = 16 + ci * (BW + 8); by = BY
    for bi, (pre, rest, ml) in enumerate(col):
        lines = wrap_brief(pre, rest, BW, ml, f"brief c{ci}#{bi}")
        for li, ln in enumerate(lines):
            x = bx
            for txt, f in ln:
                d.text((x, by + li * LH), txt, font=f, fill=RED if txt.startswith(pre) else INK)
                x += tw(txt, f)
        by += len(lines) * LH
    assert by - BY <= STRIP_H, f"kolom {ci} meluber bawah: {by - BY}px > {STRIP_H}"

# ---------------- FOOTER ----------------
fy = BY + STRIP_H + 4
assert fy + 18 <= H - 4, f"footer meluber: {fy}"
foot = "Sources, 5 Dec 2026: AP · Reuters · AFP · CCTV/Xinhua · CNSA/SpaceNews · BLS · Gov. of Pakistan · UN/WMO · Al Jazeera"
ff3 = FR(15)
assert tw(foot, ff3) <= 992
d.text((16, fy), foot, font=ff3, fill=GREY)

out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
q = int(sys.argv[2]) if len(sys.argv) > 2 else 82
img.save(out, "JPEG", quality=q, optimize=True)
print(f"saved {out} q={q} bytes={os.path.getsize(out)}")
