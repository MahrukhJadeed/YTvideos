import sys, os, math, json, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
OUT = os.environ.get("VID_DIR", os.getcwd())
GP = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(name, size):
    k = (name, size)
    if k not in _fc:
        path = name if name.startswith("/") else GP + name
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]
BOLD, SEMI, REG = "Poppins-Bold.ttf", "Poppins-Medium.ttf", "Poppins-Regular.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

BG = (4, 8, 14); GREEN = (52, 255, 140); CYAN = (34, 211, 238); RED = (255, 72, 92)
WHITE = (255, 255, 255); MUTED = (150, 165, 185); CARD = (12, 22, 32); GOLD = (251, 191, 36)
SKIN = (244, 200, 168); SHIRT = (124, 92, 255)

T = json.load(open(OUT + "/timing.json"))
CUES, DURS, LINES = T["cues"], T["durs"], T["lines"]
TOTAL = sum(DURS)
BADGE = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cyrukh-watermark.png')).convert('RGBA').resize((58, 58), Image.LANCZOS)

def clamp(x): return max(0.0, min(1.0, x))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------- backgrounds (themes) ----------
# Pick a theme per chapter so videos don't all look the same: put the name in theme.txt in the
# build folder (or set THEME=...). Themes: matrix, neon, ocean, sunset, midnight, circuit, aurora, vault.
THEMES = {
    "matrix":   dict(base=(4, 8, 14),  glow=[(0, 70, 60), (10, 40, 80)],  accent=(52, 255, 140),  motif="rain"),
    "neon":     dict(base=(10, 4, 22), glow=[(85, 12, 95), (22, 20, 115)], accent=(236, 72, 153), motif="hex"),
    "ocean":    dict(base=(2, 10, 26), glow=[(0, 62, 105), (0, 92, 92)],  accent=(34, 211, 238),  motif="bubbles"),
    "sunset":   dict(base=(22, 6, 18), glow=[(125, 45, 20), (95, 12, 75)], accent=(251, 146, 60), motif="bokeh"),
    "midnight": dict(base=(3, 6, 24),  glow=[(22, 32, 95), (55, 22, 95)], accent=(147, 197, 253), motif="stars"),
    "circuit":  dict(base=(4, 12, 10), glow=[(0, 62, 42), (32, 62, 0)],   accent=(163, 230, 53),  motif="circuit"),
    "aurora":   dict(base=(4, 8, 22),  glow=[(10, 80, 90), (70, 26, 110)], accent=(94, 234, 212),  motif="aurora"),
    "vault":    dict(base=(6, 9, 20),  glow=[(92, 64, 8), (12, 48, 92)],  accent=(253, 224, 71),  motif="coins"),
    "cipher":   dict(base=(3, 14, 16), glow=[(0, 88, 70), (16, 40, 110)], accent=(45, 212, 191),  motif="hex"),
}
_tf = os.path.join(OUT, "theme.txt")
THEME = os.environ.get("THEME") or (open(_tf).read().strip() if os.path.exists(_tf) else "matrix")
TH = THEMES.get(THEME, THEMES["matrix"])
BG = TH["base"]; ACC = TH["accent"]

random.seed(11)
GLOWB = Image.new("RGB", (216, 384), BG)
gdd = ImageDraw.Draw(GLOWB)
gdd.ellipse([-60, -40, 140, 160], fill=TH["glow"][0]); gdd.ellipse([90, 230, 290, 430], fill=TH["glow"][1])
GLOWB = GLOWB.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR).convert("RGBA")
GRID = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(GRID)
for x in range(0, W, 90): gd.line([(x, 0), (x, H)], fill=ACC + (9,), width=2)
for y in range(0, H, 90): gd.line([(0, y), (W, y)], fill=ACC + (9,), width=2)
VIG = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(VIG); vd.ellipse([-300, -200, W + 300, H + 200], fill=255)
VIG = VIG.filter(ImageFilter.GaussianBlur(220))
REDV = Image.new("RGBA", (W, H), RED + (0,))
REDV.putalpha(VIG.point(lambda v: int((255 - v) * 0.75)))

MOTIF = TH["motif"]
LAYER = Image.new("RGBA", (W, H * 2), (0, 0, 0, 0)); ld = ImageDraw.Draw(LAYER)
PARTS = []
if MOTIF == "rain":
    mf = F(MONO, 30)
    for col in range(0, W, 54):
        a0 = random.randint(18, 55); y = random.randint(0, H * 2)
        for j in range(80):
            yy = (y + j * 40) % (H * 2)
            ld.text((col + 8, yy), random.choice("01ABCDEF<>/{}#$%&*"), font=mf, fill=ACC + (a0 if j % 7 else a0 + 40,))
elif MOTIF == "hex":
    r = 70; hh = r * math.sqrt(3)
    for row in range(int(H * 2 / hh) + 2):
        for col in range(int(W / (r * 1.5)) + 2):
            cx = col * r * 1.5; cy = row * hh + (hh / 2 if col % 2 else 0)
            al = random.choice([10, 14, 18, 40]) if random.random() < 0.9 else 70
            ld.polygon([(cx + r * 0.92 * math.cos(math.radians(60 * k)), cy + r * 0.92 * math.sin(math.radians(60 * k))) for k in range(6)], outline=ACC + (al,), width=2)
elif MOTIF == "bokeh":
    for _ in range(26):
        x, y, r = random.randint(0, W), random.randint(0, H * 2), random.randint(40, 150)
        c = random.choice([ACC, (236, 72, 153), GOLD])
        ld.ellipse([x - r, y - r, x + r, y + r], fill=c + (random.randint(14, 34),))
    LAYER = LAYER.filter(ImageFilter.GaussianBlur(14))
elif MOTIF == "stars":
    pts = [(random.randint(0, W), random.randint(0, H * 2)) for _ in range(70)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            if math.dist(p, q) < 230: ld.line([p, q], fill=ACC + (22,), width=2)
    for p in pts: ld.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=ACC + (90,))
    for _ in range(260):
        x, y = random.randint(0, W), random.randint(0, H * 2); ld.point((x, y), fill=(255, 255, 255, random.randint(40, 140)))
    PARTS = [(random.randint(0, W), random.randint(0, H), random.random() * 6.28) for _ in range(30)]
elif MOTIF == "circuit":
    for _ in range(46):
        x, y = random.randrange(0, W, 45), random.randrange(0, H * 2, 45)
        path = [(x, y)]
        for _ in range(random.randint(2, 5)):
            if random.random() < 0.5: x += random.choice([-1, 1]) * random.randint(2, 7) * 45
            else: y += random.choice([-1, 1]) * random.randint(2, 7) * 45
            path.append((x, y))
        ld.line(path, fill=ACC + (34,), width=3, joint="curve")
        for p in (path[0], path[-1]): ld.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], outline=ACC + (70,), width=3)
        PARTS.append(path)
elif MOTIF == "aurora":
    for k in range(9):
        c = [ACC, (167, 139, 250), (52, 211, 153)][k % 3]
        y0 = random.randint(0, H * 2); amp = random.randint(60, 160); wl = random.randint(500, 900); ph = random.random() * 6.28
        pts = [(x, y0 + amp * math.sin(x / wl * 6.28 + ph)) for x in range(-40, W + 60, 30)]
        for wdt, al in ((70, 16), (34, 26), (10, 46)):
            ld.line(pts, fill=c + (al,), width=wdt, joint="curve")
            ld.line([(x, y - H * 2) for x, y in pts], fill=c + (al,), width=wdt, joint="curve")
            ld.line([(x, y + H * 2) for x, y in pts], fill=c + (al,), width=wdt, joint="curve")
    LAYER = LAYER.filter(ImageFilter.GaussianBlur(10))
elif MOTIF == "coins":
    for _ in range(34):
        x, y, r = random.randint(0, W), random.randint(0, H * 2), random.randint(22, 70)
        al = random.randint(26, 60)
        for yy in (y, y - H * 2 if y > H else y + H * 2):
            ld.ellipse([x - r, yy - r, x + r, yy + r], outline=ACC + (al,), width=4)
            ld.ellipse([x - r * 0.62, yy - r * 0.62, x + r * 0.62, yy + r * 0.62], outline=ACC + (al // 2,), width=3)
    for _ in range(40):
        x, y = random.randint(0, W), random.randint(0, H * 2); k = random.randint(6, 14)
        ld.polygon([(x, y - k), (x + k, y), (x, y + k), (x - k, y)], fill=(255, 255, 255, random.randint(20, 60)))
elif MOTIF == "bubbles":
    PARTS = [(random.randint(0, W), random.random() * H, random.randint(6, 26), random.uniform(40, 110), random.random() * 6.28) for _ in range(38)]
SPEED = {"rain": 90, "hex": 22, "bokeh": 30, "stars": 10, "circuit": 14, "aurora": 16, "coins": 26, "bubbles": 0}[MOTIF]

def background(tg, red=0.0):
    im = GLOWB.copy()
    if MOTIF != "bubbles":
        off = int((tg * SPEED) % H)
        im.alpha_composite(LAYER.crop((0, H - off, W, 2 * H - off)))
    im.alpha_composite(GRID)
    d = ImageDraw.Draw(im)
    if MOTIF == "bubbles":
        for x, y0, r, sp, ph in PARTS:
            y = (y0 - tg * sp) % (H + 80) - 40; xx = x + 18 * math.sin(tg * 1.3 + ph)
            d.ellipse([xx - r, y - r, xx + r, y + r], outline=ACC + (60,), width=3)
            d.ellipse([xx - r * 0.45, y - r * 0.55, xx - r * 0.1, y - r * 0.2], fill=(255, 255, 255, 50))
    elif MOTIF == "stars":
        for x, y, ph in PARTS:
            tw = 0.5 + 0.5 * math.sin(tg * 3 + ph); r = 2 + 3 * tw
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(60 + 150 * tw)))
    elif MOTIF == "circuit":
        off = int((tg * SPEED) % H)
        for k, path in enumerate(PARTS[:24]):
            segs = list(zip(path, path[1:])); L = sum(math.dist(a, b) for a, b in segs) or 1
            u = ((tg * 220 + k * 137) % L)
            for a, b in segs:
                s_ = math.dist(a, b)
                if u <= s_:
                    px = a[0] + (b[0] - a[0]) * u / max(s_, 1); py = a[1] + (b[1] - a[1]) * u / max(s_, 1) - (H - off)
                    if -20 < py < H + 20: d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=ACC + (200,))
                    break
                u -= s_
    sy = int((tg * 420) % (H + 200)) - 100
    d.rectangle([0, sy, W, sy + 3], fill=ACC + (40,))
    if red > 0:
        rv = REDV.copy(); rv.putalpha(REDV.split()[3].point(lambda v: int(v * red)))
        im.alpha_composite(rv)
    return im

# ---------- lip-sync: mouth openness from voice.wav, one value per video frame ----------
# Scene time t in scene i  ->  tg = sum(DURS[:i]) + t  ->  mouth(tg). The voice track and the
# scenes share the same timeline (both are shifted by the 0.4 s intro in the final mix).
def _mouth_track(who=None):
    p = os.path.join(OUT, f"voice_{who}.wav" if who else "voice.wav")
    if not os.path.exists(p): return None
    import numpy as np, soundfile as sf
    a, sr = sf.read(p, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    hop = sr // FPS; n = len(a) // hop
    fr_ = a[: n * hop].reshape(n, hop)
    rms = np.sqrt((fr_ ** 2).mean(1))
    zcr = (np.abs(np.diff(np.sign(fr_), axis=1)) > 0).mean(1)
    ref = np.percentile(rms[rms > 1e-4], 92) if (rms > 1e-4).any() else 1.0
    o = np.clip((rms / ref - 0.07) / 0.85, 0, 1) ** 0.8
    sm = np.zeros_like(o)
    for i in range(n): sm[i] = o[i] if i == 0 else (0.7 * o[i] + 0.3 * sm[i - 1])
    wide = np.clip((zcr - 0.04) / 0.22, 0, 1)
    return sm, wide
_MOUTHS = {}
def mouth(tg, who="sara"):
    """(open 0..1, wide 0..1) of `who`'s voice at global time tg; (0, 0) when silent.
    Uses voice_<who>.wav (written by tts_gen.py); falls back to voice.wav for old builds."""
    if who not in _MOUTHS:
        _MOUTHS[who] = _mouth_track(who) or _mouth_track()
    M = _MOUTHS[who]
    if M is None: return (0.0, 0.0)
    k = int(round(tg * FPS))
    if k < 0 or k >= len(M[0]): return (0.0, 0.0)
    return (float(M[0][k]), float(M[1][k]))

class Frame:
    def __init__(self):
        self.ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.ov)
    def text(self, s, y, size, color=WHITE, font=BOLD, a=1.0, dy=0, x=None, anchor="mm"):
        if a <= 0.01: return
        xx = W // 2 if x is None else x
        self.d.text((xx, y + dy), s, font=F(font, size), fill=color + (int(255 * a),), anchor=anchor)
    def glitch(self, s, y, size, color, a=1.0, t=0.0, strength=1.0, x=None):
        if a <= 0.01: return
        xx = W // 2 if x is None else x
        g = strength * (1 if (int(t * 12) % 5 == 0) else 0.25)
        f = F(BOLD, size)
        self.d.text((xx - 7 * g, y), s, font=f, fill=RED + (int(170 * a * min(1, g)),), anchor="mm")
        self.d.text((xx + 7 * g, y), s, font=f, fill=CYAN + (int(170 * a * min(1, g)),), anchor="mm")
        self.d.text((xx, y), s, font=f, fill=color + (int(255 * a),), anchor="mm")
    def glow(self, s, y, size, color, a=1.0, dy=0, scale=1.0, blur=26, x=None):
        if a <= 0.01: return
        f = F(BOLD, size); l, t_, r, b = f.getbbox(s)
        w, h = r - l + blur * 4, b - t_ + blur * 4
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((w / 2, h / 2), s, font=f, fill=color + (255,), anchor="mm")
        g = lay.filter(ImageFilter.GaussianBlur(blur))
        comb = Image.new("RGBA", (w, h), (0, 0, 0, 0)); comb.alpha_composite(g); comb.alpha_composite(g); comb.alpha_composite(lay)
        if scale != 1.0: comb = comb.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.BILINEAR)
        if a < 1: comb.putalpha(comb.split()[3].point(lambda v: int(v * a)))
        xx = W / 2 if x is None else x
        self.ov.alpha_composite(comb, (int(xx - comb.width / 2), int(y + dy - comb.height / 2)))
    def rrect(self, box, color, a=1.0, r=36, outline=None, width=4):
        if a <= 0.01: return
        oc = outline + (int(255 * a),) if outline else None
        self.d.rounded_rectangle(box, r, fill=color + (int(235 * a),), outline=oc, width=width)

def pop(t, start, dur=0.55):
    return ease((t - start) / (dur * 0.6)), (1 - back((t - start) / dur)) * 90

def A(c, a): return c + (int(255 * clamp(a)),)

# ---------- characters ----------
HAIR = (128, 78, 44); HAIR_HI = (170, 110, 66); EYE = (60, 34, 22); BLUSH = (246, 150, 160)

def sara(fr, cx, cy, a=1.0, expr="smile", phone=True, s=1.0, t=0.0, finger=0.0, shake=0.0, talk=None):
    """Cute flat character. cx,cy = neck point. Returns phone screen box.
    talk = mouth(tg) makes her speak in sync with the voice (mouth, head bob, brows)."""
    op, wd = talk if talk else (0.0, 0.0)
    d = fr.d
    if a <= 0.01: return None
    cy = cy + 4 * math.sin(t * 2.2)
    hx, hy, hr = cx, cy - 118*s - 6*s*op, 108*s
    # long back hair
    d.ellipse([hx - hr*1.18, hy - hr*1.12, hx + hr*1.18, hy + hr*0.9], fill=A(HAIR, a))
    d.rounded_rectangle([hx - hr*1.18, hy - hr*0.2, hx + hr*1.18, cy + 90*s], int(60*s), fill=A(HAIR, a))
    # body + collar
    d.rounded_rectangle([cx - 128*s, cy + 8*s, cx + 128*s, cy + 320*s], int(95*s), fill=A(SHIRT, a))
    d.polygon([(cx - 40*s, cy + 10*s), (cx, cy + 55*s), (cx + 40*s, cy + 10*s)], fill=A(WHITE, a))
    d.rounded_rectangle([cx - 20*s, cy - 25*s, cx + 20*s, cy + 22*s], 10, fill=A(SKIN, a))
    # head
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=A(SKIN, a))
    # fringe (swept bangs)
    pts = []
    for k in range(0, 21):
        ang = math.radians(195 + k * 7.5)
        pts.append((hx + math.cos(ang) * hr * 1.06, hy + math.sin(ang) * hr * 1.06))
    pts += [(hx + hr*0.98, hy - hr*0.05), (hx + hr*0.62, hy - hr*0.42), (hx + hr*0.25, hy - hr*0.30),
            (hx - hr*0.05, hy - hr*0.52), (hx - hr*0.45, hy - hr*0.34), (hx - hr*0.98, hy - hr*0.05)]
    d.polygon(pts, fill=A(HAIR, a))
    d.arc([hx - hr*0.75, hy - hr*0.98, hx + hr*0.2, hy - hr*0.35], 200, 280, fill=A(HAIR_HI, a), width=int(9*s))
    # hair clip
    d.rounded_rectangle([hx + hr*0.45, hy - hr*0.78, hx + hr*0.85, hy - hr*0.62], int(8*s), fill=A(GREEN, a))
    # eyes
    ey = hy + hr*0.12
    blink = (int(t * 10) % 37 == 0) and expr != "shock"
    for side in (-1, 1):
        ex = hx + side * hr * 0.38
        if blink:
            d.arc([ex - 16*s, ey - 10*s, ex + 16*s, ey + 10*s], 20, 160, fill=A(EYE, a), width=int(5*s))
            continue
        ew, eh = (19*s, 25*s) if expr != "shock" else (22*s, 28*s)
        d.ellipse([ex - ew, ey - eh, ex + ew, ey + eh], fill=A(EYE, a))
        d.ellipse([ex - ew*0.15, ey - eh*0.72, ex + ew*0.55, ey - eh*0.05], fill=A(WHITE, a))
        d.ellipse([ex - ew*0.6, ey + eh*0.25, ex - ew*0.2, ey + eh*0.58], fill=A(WHITE, a))
        # lash
        ox = ex + side * ew * 0.85
        d.line([(ox, ey - eh*0.55), (ox + side * 12*s, ey - eh*0.9)], fill=A(EYE, a), width=int(5*s))
        # brows
        by = ey - eh - 18*s
        if expr == "shock":
            d.line([(ex - 18*s, by - 10*s), (ex + 18*s, by - 14*s)], fill=A(HAIR, a), width=int(6*s))
        elif expr == "worry":
            d.line([(ex - side*18*s, by - 2*s), (ex + side*18*s, by + 8*s)][::1], fill=A(HAIR, a), width=int(6*s))
    # blush
    for side in (-1, 1):
        bx = hx + side * hr * 0.62
        d.ellipse([bx - 20*s, ey + 30*s, bx + 20*s, ey + 44*s], fill=A(BLUSH, a))
    # mouth
    my = hy + hr*0.55
    if talk and expr != "shock":
        # talking brows lift a little with loud syllables
        for side in (-1, 1):
            bx = hx + side * hr * 0.38; by = ey - 25*s - 22*s - 7*s*op
            d.arc([bx - 20*s, by - 6*s, bx + 20*s, by + 14*s], 200, 340, fill=A(HAIR, a), width=int(6*s))
        if op > 0.08:
            mw = (15 + 9 * wd - 3 * op) * s; mh = (6 + 26 * op) * s
            box_m = [hx - mw, my - mh * 0.3, hx + mw, my + mh * 0.7]
            d.ellipse(box_m, fill=A((96, 28, 40), a))
            if op > 0.25:
                d.chord([hx - mw * 0.8, my - mh * 0.3, hx + mw * 0.8, my + mh * 0.25], 180, 360, fill=A(WHITE, a))
                d.chord([hx - mw * 0.6, my + mh * 0.1, hx + mw * 0.6, my + mh * 0.7], 0, 180, fill=A((236, 110, 125), a))
        else:
            d.arc([hx - 15*s, my - 8*s, hx + 15*s, my + 8*s], 15, 165, fill=A((150, 50, 60), a), width=int(5*s))
    elif expr == "shock":
        d.ellipse([hx - 14*s, my - 14*s, hx + 14*s, my + 16*s], fill=A((110, 40, 50), a))
    elif expr == "worry":
        d.arc([hx - 16*s, my, hx + 16*s, my + 20*s], 200, 340, fill=A((110, 40, 50), a), width=int(5*s))
    else:
        d.pieslice([hx - 18*s, my - 14*s, hx + 18*s, my + 14*s], 0, 180, fill=A((150, 50, 60), a))
    box = None
    if phone:
        px, py = cx + 175*s + shake, cy + 60*s
        d.line([(cx + 100*s, cy + 70*s), (px - 20*s, py + 90*s)], fill=A(SHIRT, a), width=int(46*s))
        box = [px - 70*s, py - 120*s, px + 70*s, py + 120*s]
        d.rounded_rectangle(box, int(22*s), fill=A((15, 20, 30), a), outline=A(CYAN, a), width=int(5*s))
        d.ellipse([px - 40*s, py + 80*s, px + 0*s, py + 120*s], fill=A(SKIN, a))
        if finger > 0:
            fx = cx - 60*s + (px - (cx - 60*s)) * finger * 0.92
            fy = cy + 160*s + (py - (cy + 160*s)) * finger * 0.95
            d.line([(cx - 90*s, cy + 80*s), (fx, fy)], fill=A(SHIRT, a), width=int(42*s))
            d.ellipse([fx - 26*s, fy - 26*s, fx + 26*s, fy + 26*s], fill=A(SKIN, a))
    return box

def hacker(fr, cx, cy, a=1.0, t=0.0, s=1.0):
    d = fr.d
    if a <= 0.01: return
    d.pieslice([cx - 170*s, cy - 200*s, cx + 170*s, cy + 140*s], 180, 360, fill=A((28, 30, 42), a))
    d.rounded_rectangle([cx - 170*s, cy - 40*s, cx + 170*s, cy + 330*s], int(70*s), fill=A((28, 30, 42), a))
    d.ellipse([cx - 95*s, cy - 140*s, cx + 95*s, cy + 40*s], fill=A((5, 5, 10), a))
    glow = 0.7 + 0.3 * math.sin(t * 8)
    for ex in (-38, 38):
        d.ellipse([cx + ex*s - 16*s, cy - 60*s, cx + ex*s + 16*s, cy - 44*s], fill=A(RED, a * glow))
    # laptop
    d.polygon([(cx - 200*s, cy + 170*s), (cx + 200*s, cy + 170*s), (cx + 240*s, cy + 230*s), (cx - 240*s, cy + 230*s)], fill=A((60, 66, 80), a))
    d.rounded_rectangle([cx - 190*s, cy + 20*s, cx + 190*s, cy + 172*s], 12, fill=A((10, 30, 20), a), outline=A(GREEN, a), width=4)
    for i in range(5):
        w = (60 + (i * 53 + int(t * 9) * 17) % 230) * s
        d.line([(cx - 165*s, cy + 45*s + i * 25*s), (cx - 165*s + w, cy + 45*s + i * 25*s)], fill=A(GREEN, a * 0.9), width=6)

def icon(fr, kind, x, y, r, a):
    d = fr.d
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((18, 34, 48), a), outline=A(CYAN, a), width=4)
    k = r * 0.5
    if kind == "bank":
        d.polygon([(x - k, y - k*0.3), (x, y - k*0.95), (x + k, y - k*0.3)], fill=A(GOLD, a))
        for dx in (-0.65, 0, 0.65):
            d.rectangle([x + dx*k - k*0.13, y - k*0.25, x + dx*k + k*0.13, y + k*0.55], fill=A(GOLD, a))
        d.rectangle([x - k, y + k*0.6, x + k, y + k*0.8], fill=A(GOLD, a))
    elif kind == "photo":
        d.rounded_rectangle([x - k, y - k*0.75, x + k, y + k*0.75], 8, outline=A(GREEN, a), width=5)
        d.polygon([(x - k*0.8, y + k*0.6), (x - k*0.2, y - k*0.15), (x + k*0.3, y + k*0.6)], fill=A(GREEN, a))
        d.ellipse([x + k*0.35, y - k*0.55, x + k*0.7, y - k*0.2], fill=A(GOLD, a))
    elif kind == "chat":
        d.rounded_rectangle([x - k, y - k*0.75, x + k, y + k*0.45], 14, fill=A(CYAN, a))
        d.polygon([(x - k*0.5, y + k*0.4), (x - k*0.75, y + k*0.9), (x - k*0.05, y + k*0.4)], fill=A(CYAN, a))
        for dx in (-0.5, 0, 0.5):
            d.ellipse([x + dx*k - 6, y - k*0.15 - 6, x + dx*k + 6, y - k*0.15 + 6], fill=A(BG, a))

def shield(fr, cx, cy, r, a, prog=1.0, color=GREEN):
    d = fr.d
    pts = [(cx, cy - r), (cx + r*0.85, cy - r*0.62), (cx + r*0.78, cy + r*0.25), (cx, cy + r), (cx - r*0.78, cy + r*0.25), (cx - r*0.85, cy - r*0.62)]
    n = len(pts)
    segs = prog * n
    for i in range(n):
        u = clamp(segs - i)
        if u <= 0: break
        p0, p1 = pts[i], pts[(i + 1) % n]
        d.line([p0, (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)], fill=A(color, a), width=10)


def lock(fr, cx, cy, s, a, shut=1.0, color=GREEN):
    d = fr.d; lift = 18 * s * (1 - shut)
    d.arc([cx - 30*s, cy - 46*s - lift, cx + 30*s, cy + 14*s - lift], 180, 360, fill=A(color, a), width=int(9*s))
    d.line([(cx + 30*s, cy - 16*s - lift), (cx + 30*s, cy - 6*s)], fill=A(color, a), width=int(9*s))
    d.line([(cx - 30*s, cy - 16*s - lift), (cx - 30*s, cy - 6*s)], fill=A(color, a), width=int(9*s))
    d.rounded_rectangle([cx - 45*s, cy - 12*s, cx + 45*s, cy + 55*s], int(10*s), fill=A(color, a))

def tag(fr, t, s, col=GREEN, y=250, size=40):
    p, dy = pop(t, 0.0)
    f = F(MONO, size); w = fr.d.textlength(s, font=f)
    fr.rrect([W/2 - w/2 - 30, y - size + dy, W/2 + w/2 + 30, y + size + dy], (6, 30, 20), p, r=10, outline=col, width=3)
    fr.text(s, y, size, col, MONO, p, dy)


class _Sub:
    def __init__(self, w, h):
        self.ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.ov)

def presenter(fr, tg, x=860, y=1560, s=0.62, a=1.0, t=None):
    """Small talking Sara in a card centred at (x, y), for scenes where she is not the main subject.
    She speaks every line in sync with the voice. Card is about 470*s/0.62 px wide and 520*s/0.62 tall.
    Check stills for overlaps before rendering."""
    if a <= 0.01: return
    k = s / 0.62; w, h = int(235 * k), int(260 * k)
    sub = _Sub(2 * w, 2 * h)
    sub.d.rounded_rectangle([0, 0, 2 * w - 1, 2 * h - 1], int(44 * k), fill=(16, 22, 38, 255))
    sub.d.ellipse([w - int(200 * k), int(30 * k), w + int(200 * k), int(430 * k)], fill=tuple(int(c * 0.35 + 16) for c in ACC) + (255,))
    sara(sub, w, h + int(150 * k), 1.0, "smile", False, s * 1.45, tg if t is None else t, talk=mouth(tg))
    m = Image.new("L", (2 * w, 2 * h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, 2 * w - 1, 2 * h - 1], int(44 * k), fill=int(255 * a))
    sub.ov.putalpha(Image.composite(sub.ov.split()[3], Image.new("L", m.size, 0), m).point(lambda v: int(v * a)))
    fr.ov.alpha_composite(sub.ov, (int(x - w), int(y - h)))
    fr.d.rounded_rectangle([x - w, y - h, x + w, y + h], int(44 * k), outline=A(ACC, a), width=4)
    fr.d.ellipse([x + w - 50 * k, y - h + 24 * k, x + w - 26 * k, y - h + 48 * k], fill=A(RED, a * (0.6 + 0.4 * math.sin(tg * 6))))

# current global time, set by render_frame, so scenes can call talk() without knowing tg
_NOW = [0.0]
def set_now(tg): _NOW[0] = tg
def talk(who="sara"): return mouth(_NOW[0], who)

# ---------- CyRukh, the mentor: friendly shield-bot from the logo (voice says "Cy Rookh") ----------
NAVY = (14, 24, 48)
MENTOR_LOOK = os.environ.get("MENTOR_LOOK") or (open(os.path.join(OUT, "mentor.txt")).read().strip() if os.path.exists(os.path.join(OUT, "mentor.txt")) else None)
def mentor(fr, cx, cy, a=1.0, s=1.0, t=0.0, talk=None, mood="happy", wave=0.0, look=None):
    """CyRukh, the mentor. cx,cy = centre of the body. talk = mouth(tg) for lip-sync (glowing mouth).
    look=None: original shield-bot (Ch1-3). look="girl": female shield-bot (lashes, sparkly eyes, blush) - MI's choice from Ch4.
    look="hijab": female shield-bot wearing a soft plum hijab with the green CyRukh pin (matches the JMeter CyRukh)."""
    look = look or MENTOR_LOOK
    if look in ("girl", "hijab"): return mentor_girl(fr, cx, cy, a, s, t, talk, mood, wave, look)
    d = fr.d
    if a <= 0.01: return
    op, wd = talk if talk else (0.0, 0.0)
    cy = cy + 6 * s * math.sin(t * 2.0)          # gentle hover
    # glow under (hovering)
    d.ellipse([cx - 110*s, cy + 250*s, cx + 110*s, cy + 285*s], fill=A((0, 0, 0), a * 0.35))
    # arms
    for side in (-1, 1):
        ang = -0.9 - 0.5 * math.sin(t * 9) if (side == 1 and wave > 0) else 0.5
        ex, ey = cx + side * 150*s, cy + 40*s
        hx, hy = ex + side * 70*s * math.cos(ang), ey + 70*s * math.sin(ang)
        d.line([(ex, ey), (hx, hy)], fill=A(CYAN, a), width=int(18*s))
        d.ellipse([hx - 22*s, hy - 22*s, hx + 22*s, hy + 22*s], fill=A(GREEN, a))
    # shield body (logo shape)
    r = 175*s
    pts = [(cx, cy - r*1.05), (cx + r*0.92, cy - r*0.68), (cx + r*0.84, cy + r*0.28), (cx, cy + r*1.25), (cx - r*0.84, cy + r*0.28), (cx - r*0.92, cy - r*0.68)]
    d.polygon(pts, fill=A((10, 40, 34), a), outline=A(GREEN, a), width=int(12*s))
    inner = [(cx + (x - cx) * 0.82, cy + (y - cy) * 0.82 - 6*s) for x, y in pts]
    d.polygon(inner, fill=A(NAVY, a))
    # antenna: compass needle
    nx, ny = cx, cy - r*1.05
    d.line([(nx, ny), (nx, ny - 55*s)], fill=A(CYAN, a), width=int(8*s))
    sw = 0.35 * math.sin(t * 1.7)
    tipx, tipy = nx + 40*s * math.sin(sw), ny - 55*s - 40*s * math.cos(sw)
    d.polygon([(tipx, tipy), (nx - 14*s, ny - 55*s), (nx + 14*s, ny - 55*s)], fill=A(GREEN, a))
    d.ellipse([nx - 12*s, ny - 67*s, nx + 12*s, ny - 43*s], fill=A(CYAN, a))
    # face screen
    fy = cy - 40*s
    blink = int(t * 10) % 41 == 0
    for side in (-1, 1):
        ex = cx + side * 58*s
        if blink:
            d.line([(ex - 24*s, fy), (ex + 24*s, fy)], fill=A(CYAN, a), width=int(8*s))
        elif mood == "happy" and op < 0.08:
            d.arc([ex - 26*s, fy - 22*s, ex + 26*s, fy + 26*s], 200, 340, fill=A(CYAN, a), width=int(10*s))
        else:
            d.rounded_rectangle([ex - 20*s, fy - 28*s, ex + 20*s, fy + 28*s], int(18*s), fill=A(CYAN, a))
            d.ellipse([ex - 4*s, fy - 20*s, ex + 10*s, fy - 6*s], fill=A(WHITE, a))
    # cheeks
    for side in (-1, 1):
        d.ellipse([cx + side * 100*s - 16*s, fy + 30*s, cx + side * 100*s + 16*s, fy + 44*s], fill=A((236, 72, 153), a * 0.7))
    # mouth: glowing, lip-synced
    my = fy + 78*s
    if op > 0.08:
        mw = (34 + 14 * wd) * s; mh = (8 + 40 * op) * s
        d.rounded_rectangle([cx - mw, my - mh / 2, cx + mw, my + mh / 2], int(min(mw, mh) / 2), fill=A(GREEN, a))
        d.rounded_rectangle([cx - mw * 0.6, my, cx + mw * 0.6, my + mh / 2 - 3*s], int(6*s), fill=A((20, 120, 80), a)) if op > 0.3 else None
    else:
        d.arc([cx - 36*s, my - 26*s, cx + 36*s, my + 14*s], 20, 160, fill=A(GREEN, a), width=int(9*s))
    # chest badge: tiny compass
    by = cy + 120*s
    d.ellipse([cx - 26*s, by - 26*s, cx + 26*s, by + 26*s], outline=A(CYAN, a), width=int(5*s))
    d.polygon([(cx + 14*s, by - 14*s), (cx - 4*s, by - 4*s), (cx + 4*s, by + 4*s)], fill=A(GREEN, a))

def speech(fr, text, x, y, w, col=WHITE, edge=GREEN, a=1.0, tail="left", size=54):
    """Speech bubble (caption) above a character; tail points down-left or down-right."""
    if a <= 0.01: return
    f = F(BOLD, size)
    words = text.split(); lines = []; cur = ""
    for wd_ in words:
        tst = (cur + " " + wd_).strip()
        if f.getlength(tst) > w - 60: lines.append(cur); cur = wd_
        else: cur = tst
    lines.append(cur)
    lh = size * 1.25; hgt = lh * len(lines) + 44
    box = [x - w / 2, y - hgt, x + w / 2, y]
    tx = x - w / 4 if tail == "left" else x + w / 4
    fr.d.polygon([(tx - 26, y - 4), (tx + 26, y - 4), (tx + (-30 if tail == "left" else 30), y + 40)], fill=A((16, 24, 40), a), outline=A(edge, a))
    fr.rrect(box, (16, 24, 40), a, r=30, outline=edge, width=4)
    fr.d.rectangle([tx - 24, y - 6, tx + 24, y - 1], fill=A((16, 24, 40), a))
    for k, ln in enumerate(lines):
        fr.text(ln, y - hgt + 22 + lh * (k + 0.5), size, col, BOLD, a, x=x)


PLUM = (150, 78, 150); PLUM_D = (118, 56, 120); PLUM_L = (190, 120, 190); PINK = (255, 140, 180)
def mentor_girl(fr, cx, cy, a=1.0, s=1.0, t=0.0, talk=None, mood="happy", wave=0.0, look="girl"):
    """Female CyRukh: same shield body + compass, cute girl face. look = "girl" or "hijab"."""
    d = fr.d
    if a <= 0.01: return
    op, wd = talk if talk else (0.0, 0.0)
    cy = cy + 6 * s * math.sin(t * 2.0)
    d.ellipse([cx - 110*s, cy + 250*s, cx + 110*s, cy + 285*s], fill=A((0, 0, 0), a * 0.35))
    # arms (soft pink hands)
    for side in (-1, 1):
        ang = -0.9 - 0.5 * math.sin(t * 9) if (side == 1 and wave > 0) else 0.5
        ex, ey = cx + side * 150*s, cy + 40*s
        hx, hy = ex + side * 70*s * math.cos(ang), ey + 70*s * math.sin(ang)
        d.line([(ex, ey), (hx, hy)], fill=A(CYAN, a), width=int(18*s))
        d.ellipse([hx - 22*s, hy - 22*s, hx + 22*s, hy + 22*s], fill=A(PINK, a))
    r = 175*s
    pts = [(cx, cy - r*1.05), (cx + r*0.92, cy - r*0.68), (cx + r*0.84, cy + r*0.28), (cx, cy + r*1.25), (cx - r*0.84, cy + r*0.28), (cx - r*0.92, cy - r*0.68)]
    # hijab drape behind the shield
    if look == "hijab":
        # soft plum hijab behind the shield: round over the top, flowing down past the shoulders
        d.polygon([(cx - r*1.02, cy - r*0.2), (cx + r*1.02, cy - r*0.2), (cx + r*0.9, cy + r*0.95), (cx, cy + r*1.15), (cx - r*0.9, cy + r*0.95)], fill=A(PLUM_D, a))
        d.ellipse([cx - r*1.12, cy - r*1.42, cx + r*1.12, cy + r*0.55], fill=A(PLUM, a))
        d.arc([cx - r*1.0, cy - r*1.32, cx + r*0.2, cy - r*0.2], 205, 255, fill=A(PLUM_L, a), width=int(10*s))
        d.arc([cx - r*1.12, cy - r*1.42, cx + r*1.12, cy + r*0.55], 0, 180, fill=A(PLUM_D, a), width=int(6*s))
    d.polygon(pts, fill=A((10, 40, 34), a), outline=A(GREEN, a), width=int(12*s))
    inner = [(cx + (x - cx) * 0.82, cy + (y - cy) * 0.82 - 6*s) for x, y in pts]
    d.polygon(inner, fill=A(NAVY, a))
    fy = cy - 40*s
    if look == "hijab":
        # green CyRukh pin on the hijab
        px_, py_ = cx + r*0.98, cy - r*0.5
        d.ellipse([px_ - 20*s, py_ - 20*s, px_ + 20*s, py_ + 20*s], fill=A(GREEN, a), outline=A((10, 40, 34), a), width=int(3*s))
        d.ellipse([px_ - 8*s, py_ - 12*s, px_ + 3*s, py_ - 3*s], fill=A(WHITE, a))
    else:
        # compass antenna
        nx, ny = cx, cy - r*1.05
        d.line([(nx, ny), (nx, ny - 55*s)], fill=A(CYAN, a), width=int(8*s))
        sw = 0.35 * math.sin(t * 1.7)
        tipx, tipy = nx + 40*s * math.sin(sw), ny - 55*s - 40*s * math.cos(sw)
        d.polygon([(tipx, tipy), (nx - 14*s, ny - 55*s), (nx + 14*s, ny - 55*s)], fill=A(GREEN, a))
        d.ellipse([nx - 12*s, ny - 67*s, nx + 12*s, ny - 43*s], fill=A(CYAN, a))
    # eyes: big, sparkly, lashes
    blink = int(t * 10) % 41 == 0
    for side in (-1, 1):
        ex = cx + side * 56*s
        if blink:
            d.arc([ex - 26*s, fy - 14*s, ex + 26*s, fy + 14*s], 20, 160, fill=A(CYAN, a), width=int(8*s))
        elif mood == "happy" and op < 0.08 and int(t * 10) % 97 < 6:
            d.arc([ex - 26*s, fy - 22*s, ex + 26*s, fy + 26*s], 200, 340, fill=A(CYAN, a), width=int(10*s))
        else:
            d.ellipse([ex - 25*s, fy - 31*s, ex + 25*s, fy + 31*s], fill=A(CYAN, a))
            d.ellipse([ex - 15*s, fy - 15*s, ex + 15*s, fy + 21*s], fill=A((20, 70, 110), a))
            d.ellipse([ex - 6*s, fy - 24*s, ex + 12*s, fy - 6*s], fill=A(WHITE, a))
            d.ellipse([ex - 15*s, fy + 8*s, ex - 7*s, fy + 16*s], fill=A(WHITE, a))
        # lashes flicking outward
        d.arc([ex - 30*s, fy - 36*s, ex + 30*s, fy + 26*s], 200, 340, fill=A(WHITE, a), width=int(6*s))
        for k in range(3):
            lx = ex + side * (14 + k * 7)*s; ly = fy - (31 - k * 8)*s
            d.line([(lx, ly), (lx + side * 15*s, ly - (12 - k * 3)*s)], fill=A(WHITE, a), width=int(5*s))
    for side in (-1, 1):
        d.ellipse([cx + side * 98*s - 20*s, fy + 30*s, cx + side * 98*s + 20*s, fy + 48*s], fill=A(PINK, a * 0.85))
    my = fy + 78*s
    if op > 0.08:
        mw = (26 + 12 * wd) * s; mh = (8 + 36 * op) * s
        d.rounded_rectangle([cx - mw, my - mh / 2, cx + mw, my + mh / 2], int(min(mw, mh) / 2), fill=A(PINK, a))
        if op > 0.3: d.rounded_rectangle([cx - mw * 0.55, my, cx + mw * 0.55, my + mh / 2 - 3*s], int(6*s), fill=A((200, 70, 110), a))
    else:
        d.arc([cx - 28*s, my - 22*s, cx + 28*s, my + 12*s], 20, 160, fill=A(PINK, a), width=int(8*s))
    # chest badge: tiny compass
    by = cy + 120*s
    d.ellipse([cx - 26*s, by - 26*s, cx + 26*s, by + 26*s], outline=A(CYAN, a), width=int(5*s))
    d.polygon([(cx + 14*s, by - 14*s), (cx - 4*s, by - 4*s), (cx + 4*s, by + 4*s)], fill=A(GREEN, a))
