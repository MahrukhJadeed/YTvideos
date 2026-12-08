"""JMeter from Zero: shared engine (characters, layouts, helpers).
Layouts: LAYOUT=long (1920x1080 tutorial) or LAYOUT=short (1080x1920 Short).
Each lesson defines PANELS[i](P, t) drawing into a 1200x720 "screen" panel, plus KEYS (key-point card)."""
import os, sys, math, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.environ.get("VID_DIR", os.getcwd())
LAYOUT = os.environ.get("LAYOUT", "long")
W, H = (1920, 1080) if LAYOUT == "long" else (1080, 1920)
FPS = 30
GP = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(name, size):
    k = (name, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(name if name.startswith("/") else GP + name, int(size))
    return _fc[k]
BOLD, SEMI, REG = "Poppins-Bold.ttf", "Poppins-Medium.ttf", "Poppins-Regular.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
MONOR = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

BG = (11, 12, 18); PANEL = (22, 24, 34); CARD = (28, 31, 44); LINE = (52, 58, 78)
ORANGE = (255, 138, 52); CYAN = (56, 210, 240); GREEN = (64, 222, 128); RED = (255, 84, 96)
GOLD = (255, 200, 60); WHITE = (255, 255, 255); MUTED = (150, 158, 180); PURPLE = (176, 130, 255)
OUTL = (18, 16, 24)
SPK_COL = {"cyrukh": PURPLE, "rayan": ORANGE}
SPK_NAME = {"cyrukh": "CYRUKH", "rayan": "RAYAN"}

T = json.load(open(os.path.join(OUT, "timing.json")))
CUES, DURS, LINES, SPK = T["cues"], T["durs"], T["lines"], T["speakers"]
CAPS = json.load(open(os.path.join(OUT, "captions.json")))
TOTAL = sum(DURS)
HERE = os.path.dirname(os.path.abspath(__file__))
def _asset(n):
    for d in (HERE, OUT, "/home/claude/ytvideos/pipeline"):
        if os.path.exists(os.path.join(d, n)): return os.path.join(d, n)
LOGO = Image.open(_asset("cyrukh-watermark.png")).convert("RGBA")

def clamp(x): return max(0.0, min(1.0, x))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c1 = 1.7; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2
def pop(t, st, dur=0.5): return ease((t - st) / (dur * 0.6)), (1 - back((t - st) / dur)) * 50
def A(c, a): return tuple(c[:3]) + (int(255 * clamp(a)),)

class BDraw:
    """ImageDraw wrapper that alpha-BLENDS semi-transparent ink (plain ImageDraw overwrites pixels on RGBA
    images, which punches see-through holes during fades). Fully transparent ink is skipped."""
    def __init__(self, im): self.im = im; self._d = ImageDraw.Draw(im)
    def __getattr__(self, name):
        fn = getattr(self._d, name)
        if not callable(fn): return fn
        def wrap(*a, **k):
            al = [v[3] for key in ("fill", "outline") for v in [k.get(key)] if isinstance(v, tuple) and len(v) == 4]
            if al and max(al) <= 2: return
            if al and min(al) < 255:
                m = max(al); lay = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
                k2 = {kk: (vv[:3] + (255,) if isinstance(vv, tuple) and len(vv) == 4 else vv) for kk, vv in k.items()}
                getattr(ld, name)(*a, **k2)
                if m < 255: lay.putalpha(lay.split()[3].point(lambda v: v * m // 255))
                self.im.alpha_composite(lay); return
            return fn(*a, **k)
        return wrap

class Canvas:
    def __init__(self, w, h, fill=(0, 0, 0, 0)):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w, h), fill); self.d = BDraw(self.im)
    def text(self, s, x, y, size, color=WHITE, font=BOLD, a=1.0, anchor="mm"):
        if a > 0.01: self.d.text((x, y), s, font=F(font, size), fill=A(color, a), anchor=anchor)
    def tw(self, s, size, font=BOLD): return F(font, size).getlength(s)
    def rr(self, box, fill, a=1.0, r=24, outline=None, width=4):
        if a > 0.01: self.d.rounded_rectangle(box, r, fill=A(fill, a * 0.95) if fill else None, outline=A(outline, a) if outline else None, width=width)
    def glow(self, s, x, y, size, color, a=1.0, blur=16, font=BOLD):
        if a <= 0.01: return
        f = F(font, size); l, t_, r, b = f.getbbox(s)
        w, h = int(r - l + blur * 4), int(b - t_ + blur * 4)
        lay = Image.new("RGBA", (w, h)); ImageDraw.Draw(lay).text((w / 2, h / 2), s, font=f, fill=A(color, 1), anchor="mm")
        g = lay.filter(ImageFilter.GaussianBlur(blur)); c = Image.new("RGBA", (w, h)); c.alpha_composite(g); c.alpha_composite(lay)
        if a < 1: c.putalpha(c.split()[3].point(lambda v: int(v * a)))
        self.im.alpha_composite(c, (int(x - w / 2), int(y - h / 2)))
    def chip(self, s, x, y, size, col, a=1.0, fill=None, font=MONO, pad=22, textcol=None):
        w = self.tw(s, size, font) + pad * 2; h = size * 1.7
        self.rr([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill or (col[0] // 6, col[1] // 6, col[2] // 6), a, r=int(h / 3), outline=col, width=3)
        self.text(s, x, y, size, textcol or col, font, a)
        return w
    def check(self, cx, cy, r, a, col=GREEN):
        if a <= 0.01: return
        self.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(col, a))
        self.d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .35), (cx + r * .5, cy - r * .35)], fill=A(BG, a), width=max(3, int(r * .24)), joint="curve")
    def cross(self, cx, cy, r, a, col=RED, wd=10):
        if a <= 0.01: return
        self.d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=A(col, a), width=wd); self.d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=A(col, a), width=wd)
    def wrap(self, s, size, maxw, font=BOLD):
        words = s.split(); lines = []; cur = ""
        for w_ in words:
            tst = (cur + " " + w_).strip()
            if self.tw(tst, size, font) > maxw and cur: lines.append(cur); cur = w_
            else: cur = tst
        lines.append(cur); return lines

# ---------- lip-sync ----------
def _track(who):
    import numpy as np, soundfile as sf
    p = os.path.join(OUT, f"voice_{who}.wav")
    if not os.path.exists(p): return None
    a, sr = sf.read(p, dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
    hop = sr // FPS; n = len(a) // hop; fr_ = a[: n * hop].reshape(n, hop)
    rms = np.sqrt((fr_ ** 2).mean(1)); zcr = (np.abs(np.diff(np.sign(fr_), axis=1)) > 0).mean(1)
    ref = np.percentile(rms[rms > 1e-4], 92) if (rms > 1e-4).any() else 1.0
    o = np.clip((rms / ref - 0.07) / 0.85, 0, 1) ** 0.8; sm = o.copy()
    for i in range(1, n): sm[i] = 0.7 * o[i] + 0.3 * sm[i - 1]
    return sm, np.clip((zcr - 0.04) / 0.22, 0, 1)
_M = {}
def mouth(tg, who):
    if who not in _M: _M[who] = _track(who)
    M = _M[who]; k = int(round(tg * FPS))
    if M is None or k < 0 or k >= len(M[0]): return 0.0, 0.0
    return float(M[0][k]), float(M[1][k])

# ---------- characters (bust portraits, thick outline) ----------
def _eye(d, x, y, s, t, blink, look=0.0, lid=0.0):
    if blink:
        d.arc([x - 22*s, y - 10*s, x + 22*s, y + 14*s], 200, 340, fill=A(OUTL, 1), width=int(6*s)); return
    d.ellipse([x - 22*s, y - 25*s, x + 22*s, y + 25*s], fill=A(WHITE, 1), outline=A(OUTL, 1), width=int(5*s))
    px = x + look * 6*s
    d.ellipse([px - 13*s, y - 13*s, px + 13*s, y + 15*s], fill=A((46, 30, 22), 1))
    d.ellipse([px - 6*s, y - 6*s, px + 6*s, y + 7*s], fill=A((10, 8, 8), 1))
    d.ellipse([px + 2*s, y - 11*s, px + 9*s, y - 4*s], fill=A(WHITE, 1))
def _mouth(d, x, y, s, op, wd, smile=True):
    if op > 0.08:
        mw = (20 + 12 * wd) * s; mh = (8 + 30 * op) * s
        d.ellipse([x - mw, y - mh * 0.35, x + mw, y + mh * 0.65], fill=A((92, 24, 36), 1), outline=A(OUTL, 1), width=int(4*s))
        if op > 0.3:
            d.chord([x - mw * .75, y - mh * .3, x + mw * .75, y + mh * .2], 180, 360, fill=A(WHITE, 1))
            d.chord([x - mw * .55, y + mh * .15, x + mw * .55, y + mh * .62], 0, 180, fill=A((232, 104, 120), 1))
    else:
        d.arc([x - 26*s, y - 16*s, x + 26*s, y + 12*s], 20, 160, fill=A(OUTL, 1), width=int(6*s))

def rayan(c, cx, cy, s, tg, talk=(0, 0), look=0.0):
    """Rayan, the beginner: curly hair, cyan headphones, orange hoodie. cx,cy = bottom-centre of bust."""
    d = c.d; op, wd = talk; bob = 3 * s * math.sin(tg * 2.1) - 5 * s * op
    SK = (196, 132, 92); HR = (34, 26, 26); HO = (255, 138, 52); HOD = (214, 100, 30)
    # hoodie
    d.rounded_rectangle([cx - 175*s, cy - 175*s, cx + 175*s, cy + 60*s], int(90*s), fill=A(HO, 1), outline=A(OUTL, 1), width=int(7*s))
    d.ellipse([cx - 95*s, cy - 205*s, cx + 95*s, cy - 120*s], fill=A(HOD, 1), outline=A(OUTL, 1), width=int(6*s))
    for side in (-1, 1):
        x0 = cx + side * 40*s
        d.line([(x0, cy - 140*s), (x0 + side * 4*s, cy - 60*s)], fill=A(WHITE, 1), width=int(7*s))
        d.rounded_rectangle([x0 - 7*s + side*4*s, cy - 62*s, x0 + 7*s + side*4*s, cy - 42*s], int(4*s), fill=A((240, 240, 240), 1), outline=A(OUTL, 1), width=int(3*s))
    d.rectangle([cx - 34*s, cy - 215*s + bob, cx + 34*s, cy - 160*s], fill=A(SK, 1))
    hx, hy = cx, cy - 310*s + bob
    # ears + head
    for side in (-1, 1): d.ellipse([hx + side * 98*s - 18*s, hy - 10*s, hx + side * 98*s + 18*s, hy + 34*s], fill=A(SK, 1), outline=A(OUTL, 1), width=int(5*s))
    d.ellipse([hx - 100*s, hy - 108*s, hx + 100*s, hy + 112*s], fill=A(SK, 1), outline=A(OUTL, 1), width=int(7*s))
    # curly hair
    for k in range(9):
        ang = math.radians(200 + k * 17.5); r = 26*s
        x = hx + math.cos(ang) * 92*s; y = hy - 20*s + math.sin(ang) * 92*s
        d.ellipse([x - r, y - r, x + r, y + r], fill=A(HR, 1))
    d.chord([hx - 96*s, hy - 112*s, hx + 96*s, hy + 10*s], 180, 360, fill=A(HR, 1))
    for k in range(5):
        x = hx - 64*s + k * 32*s; d.ellipse([x - 22*s, hy - 62*s, x + 22*s, hy - 22*s], fill=A(HR, 1))
    # headphones
    d.arc([hx - 118*s, hy - 140*s, hx + 118*s, hy + 70*s], 190, 350, fill=A(CYAN, 1), width=int(16*s))
    for side in (-1, 1):
        x = hx + side * 108*s
        d.rounded_rectangle([x - 22*s, hy - 30*s, x + 22*s, hy + 50*s], int(16*s), fill=A((24, 120, 150), 1), outline=A(OUTL, 1), width=int(5*s))
    # brows, eyes, nose, mouth
    blink = int(tg * 10) % 43 == 0
    for side in (-1, 1):
        ex = hx + side * 40*s
        d.line([(ex - 22*s, hy - 18*s - 6*s*op), (ex + 22*s, hy - 22*s - 6*s*op)], fill=A(HR, 1), width=int(9*s))
        _eye(d, ex, hy + 18*s, s, tg, blink, look)
    d.arc([hx - 10*s, hy + 36*s, hx + 10*s, hy + 56*s], 300, 60, fill=A((150, 90, 60), 1), width=int(4*s))
    _mouth(d, hx, hy + 76*s, s, op, wd)

def cyrukh(c, cx, cy, s, tg, talk=(0, 0), look=0.0):
    """CyRukh, the mentor (named after the channel; spoken "Cy Rookh"): cute girl, soft plum hijab with a green
    CyRukh pin, big sparkly eyes with lashes, rosy cheeks, navy blazer. cx,cy = bottom-centre of bust."""
    d = c.d; op, wd = talk; bob = 3 * s * math.sin(tg * 1.8 + 1) - 5 * s * op
    SK = (244, 206, 180); HJ = (150, 78, 150); HJD = (118, 56, 120); HJL = (182, 112, 182); NV = (38, 52, 100)
    # hijab drape behind shoulders
    d.rounded_rectangle([cx - 150*s, cy - 320*s + bob, cx + 150*s, cy - 100*s], int(120*s), fill=A(HJD, 1), outline=A(OUTL, 1), width=int(6*s))
    # blazer + top
    d.rounded_rectangle([cx - 176*s, cy - 160*s, cx + 176*s, cy + 60*s], int(95*s), fill=A(NV, 1), outline=A(OUTL, 1), width=int(7*s))
    d.polygon([(cx - 56*s, cy - 160*s), (cx, cy - 50*s), (cx + 56*s, cy - 160*s)], fill=A((250, 236, 242), 1), outline=A(OUTL, 1))
    for side in (-1, 1):
        d.polygon([(cx + side * 56*s, cy - 158*s), (cx + side * 8*s, cy - 50*s), (cx + side * 108*s, cy - 104*s)], fill=A((52, 70, 128), 1), outline=A(OUTL, 1))
    # hijab: round, soft, framing the face, flowing to the chest
    hx, hy = cx, cy - 300*s + bob
    d.polygon([(hx - 112*s, hy + 40*s), (hx + 112*s, hy + 40*s), (hx + 92*s, cy - 120*s), (hx, cy - 92*s), (hx - 92*s, cy - 120*s)], fill=A(HJ, 1), outline=A(OUTL, 1))
    d.ellipse([hx - 122*s, hy - 128*s, hx + 122*s, hy + 128*s], fill=A(HJ, 1), outline=A(OUTL, 1), width=int(7*s))
    d.arc([hx - 104*s, hy - 110*s, hx + 20*s, hy + 10*s], 215, 250, fill=A(HJL, 1), width=int(7*s))   # soft shine
    d.arc([hx - 108*s, hy + 10*s, hx + 108*s, hy + 150*s], 30, 150, fill=A(HJD, 1), width=int(6*s))    # fold under chin
    # face (round, cute)
    d.ellipse([hx - 84*s, hy - 82*s, hx + 84*s, hy + 96*s], fill=A(SK, 1), outline=A(OUTL, 1), width=int(5*s))
    d.chord([hx - 96*s, hy - 110*s, hx + 96*s, hy - 10*s], 180, 360, fill=A(HJ, 1))
    d.arc([hx - 96*s, hy - 110*s, hx + 96*s, hy - 10*s], 195, 345, fill=A(HJD, 1), width=int(4*s))
    # green CyRukh pin on the hijab
    px_, py_ = hx + 92*s, hy + 34*s
    d.ellipse([px_ - 15*s, py_ - 15*s, px_ + 15*s, py_ + 15*s], fill=A(GREEN, 1), outline=A(OUTL, 1), width=int(3*s))
    d.ellipse([px_ - 5*s, py_ - 9*s, px_ + 3*s, py_ - 3*s], fill=A(WHITE, 1))
    # eyes: big, sparkly, with lashes
    blink = int(tg * 10) % 47 == 0
    ey = hy + 12*s
    for side in (-1, 1):
        ex = hx + side * 38*s
        d.arc([ex - 18*s, ey - 50*s - 5*s*op, ex + 18*s, ey - 36*s - 5*s*op], 200, 340, fill=A((80, 46, 40), 1), width=int(5*s))
        if blink:
            d.arc([ex - 22*s, ey - 12*s, ex + 22*s, ey + 12*s], 20, 160, fill=A(OUTL, 1), width=int(6*s))
            for k in range(3): d.line([(ex + side * (8 + k * 7)*s, ey + 9*s), (ex + side * (12 + k * 9)*s, ey + 17*s)], fill=A(OUTL, 1), width=int(4*s))
            continue
        d.ellipse([ex - 21*s, ey - 27*s, ex + 21*s, ey + 27*s], fill=A((58, 34, 26), 1), outline=A(OUTL, 1), width=int(4*s))
        px = ex + look * 3*s
        d.ellipse([px - 14*s, ey - 18*s, px + 14*s, ey + 22*s], fill=A((120, 70, 46), 1))
        d.ellipse([px - 8*s, ey - 8*s, px + 8*s, ey + 12*s], fill=A((26, 14, 10), 1))
        d.ellipse([px - 2*s, ey - 22*s, px + 12*s, ey - 8*s], fill=A(WHITE, 1))
        d.ellipse([px - 12*s, ey + 8*s, px - 5*s, ey + 15*s], fill=A(WHITE, 1))
        # top lash line + 3 lashes flicking outward
        d.arc([ex - 24*s, ey - 30*s, ex + 24*s, ey + 22*s], 200, 340, fill=A(OUTL, 1), width=int(7*s))
        for k in range(3):
            bx = ex + side * (12 + k * 6)*s; by = ey - (24 - k * 7)*s
            d.line([(bx, by), (bx + side * 14*s, by - (10 - k * 2)*s)], fill=A(OUTL, 1), width=int(5*s))
    # cheeks, tiny nose, mouth
    for side in (-1, 1):
        d.ellipse([hx + side * 56*s - 20*s, hy + 42*s, hx + side * 56*s + 20*s, hy + 60*s], fill=A((255, 150, 170), .85))
    d.ellipse([hx - 5*s, hy + 38*s, hx + 5*s, hy + 46*s], fill=A((222, 160, 140), 1))
    _mouth(d, hx, hy + 68*s, s * 0.8, op, wd)

CHARS = {"cyrukh": cyrukh, "rayan": rayan}

# ---------- background ----------
def _bg():
    im = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    g = Image.new("RGBA", (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([-W // 40, -H // 40, W // 20, H // 16], fill=(255, 120, 40, 50)); gd.ellipse([W // 12, H // 12, W // 6, H // 7], fill=(80, 60, 200, 55))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)).resize((W, H), Image.BILINEAR))
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(255, 255, 255, 7))
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(255, 255, 255, 7))
    for x in range(0, W, 60):
        for y in range(0, H, 60): d.point((x, y), fill=(255, 255, 255, 40))
    return im
BGIM = _bg()

# ---------- panel ("screen") ----------
PW, PH = 1200, 720
def panel_frame(title, tg):
    p = Canvas(PW, PH)
    p.d.rounded_rectangle([0, 0, PW - 1, PH - 1], 26, fill=PANEL + (255,), outline=LINE + (255,), width=3)
    p.d.rounded_rectangle([0, 0, PW - 1, 58], 26, fill=(32, 35, 48, 255)); p.d.rectangle([0, 34, PW - 1, 58], fill=(32, 35, 48, 255))
    for k, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): p.d.ellipse([22 + k * 30, 20, 40 + k * 30, 38], fill=col + (255,))
    p.text(title, PW / 2, 30, 24, MUTED, MONOR)
    return p

def active(i, t):
    k = -1
    for j, c in enumerate(CUES[i]):
        if t >= c - 0.05: k = j
    return k

def caption_chunk(i, t):
    """current caption text (long captions split in timed chunks)"""
    k = active(i, t)
    if k < 0: return None, None
    st, ln = LINES[i][k]; cap = CAPS[i][k]
    parts = [cap]
    if len(cap) > 70:
        import re
        bits = re.split(r'(?<=[.!?])\s+', cap); parts = []; cur = ""
        for b in bits:
            if len(cur) + len(b) > 70 and cur: parts.append(cur); cur = b
            else: cur = (cur + " " + b).strip()
        parts.append(cur)
    tot = sum(len(x) for x in parts); acc = 0
    for x in parts:
        acc += len(x)
        if t < st + ln * acc / tot or x is parts[-1]: return SPK[i][k], x
    return SPK[i][k], parts[-1]

# ---------- frame composition ----------
def render(PANELS, KEYS, i, t, lesson_tag, part_names):
    tg = sum(DURS[:i]) + t
    im = BGIM.copy(); c = Canvas(W, H); d = c.d
    k = active(i, t); who = SPK[i][k] if k >= 0 else None
    # panel
    title, fn = PANELS[i]
    p = panel_frame(title, tg); fn(p, t)
    a_in = ease(t / 0.35) if i > 0 else 1.0
    a_out = 1 - ease((t - (DURS[i] - 0.3)) / 0.3) if i < len(DURS) - 1 else 1.0
    pa = min(a_in, a_out); dy = int((1 - pa) * 30)
    if pa < 1: p.im.putalpha(p.im.split()[3].point(lambda v: int(v * pa)))
    if LAYOUT == "long":
        box = (40, 118, 1240, 838)
    else:
        box = (30, 300, 1050, 912)
    pim = p.im.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS) if (box[2] - box[0]) != PW else p.im
    im.alpha_composite(pim, (box[0], box[1] + dy))
    # top bar
    if LAYOUT == "long":
        im.alpha_composite(LOGO.resize((54, 54), Image.LANCZOS), (40, 32))
        c.text("Cy", 104, 59, 32, WHITE, BOLD, anchor="lm"); c.text("Rukh", 104 + c.tw("Cy", 32), 59, 32, GREEN, BOLD, anchor="lm")
        c.text("JMeter from Zero", 290, 60, 28, MUTED, SEMI, anchor="lm")
        c.chip(lesson_tag, 960, 60, 26, ORANGE, fill=(60, 30, 10))
        n = len(part_names); x0 = 1420; sp_ = min(46, 460 / max(1, n - 1))
        for j in range(n):
            x = x0 + j * sp_; done = j < i; cur = j == i
            col = ORANGE if (done or cur) else (70, 76, 96)
            if j < n - 1: d.line([(x + 12, 60), (x + sp_ - 12, 60)], fill=A(ORANGE if done else (70, 76, 96), 1), width=4)
            r = 13 if cur else 9
            d.ellipse([x - r, 60 - r, x + r, 60 + r], fill=A(col if done else BG, 1), outline=A(col, 1), width=4)
        c.text(f"PART {i + 1} OF {n}", x0 + (n - 1) * sp_ / 2, 96, 20, MUTED, MONO)
    else:
        im.alpha_composite(LOGO.resize((58, 58), Image.LANCZOS), (40, 178))
        c.text("Cy", 108, 207, 34, WHITE, BOLD, anchor="lm"); c.text("Rukh", 108 + c.tw("Cy", 34), 207, 34, GREEN, BOLD, anchor="lm")
        c.chip("JMETER FROM ZERO", 800, 207, 26, ORANGE, fill=(60, 30, 10))
    # key-point card (long only)
    if LAYOUT == "long":
        kt, bullets = KEYS[i]
        c.rr([1270, 118, 1880, 470], CARD, pa, r=24, outline=LINE, width=3)
        c.text("KEY POINT", 1300, 154, 22, ORANGE, MONO, pa, anchor="lm")
        yy = 200
        for ln_ in c.wrap(kt, 38, 540):
            c.text(ln_, 1300, yy, 38, WHITE, BOLD, pa, anchor="lm"); yy += 48
        yy += 8
        for (txt, li) in bullets:
            st = CUES[i][li] if li < len(CUES[i]) else 0
            pb = ease((t - st) / 0.35) * pa
            if pb <= 0.01: continue
            c.check(1312, yy + 2, 14, pb, GREEN)
            for m, ln_ in enumerate(c.wrap(txt, 28, 500, SEMI)):
                c.text(ln_, 1338, yy + m * 36, 28, (220, 224, 236), SEMI, pb, anchor="lm")
            yy += 36 * len(c.wrap(txt, 28, 500, SEMI)) + 12
    # characters
    if LAYOUT == "long":
        cards = {"rayan": (1270, 492, 1568, 838), "cyrukh": (1582, 492, 1880, 838)}; s = 0.78
    else:
        cards = {"rayan": (40, 1150, 530, 1500), "cyrukh": (550, 1150, 1040, 1500)}; s = 0.86
    for name, (x0, y0, x1, y1) in cards.items():
        act = who == name
        col = SPK_COL[name]
        c.rr([x0, y0, x1, y1], (24, 26, 38) if not act else (38, 30, 52) if name == "cyrukh" else (50, 34, 24), 1, r=26, outline=col if act else LINE, width=5 if act else 3)
        sub = Canvas(x1 - x0, y1 - y0)
        CHARS[name](sub, (x1 - x0) / 2, (y1 - y0) + 30 * s, s, tg, mouth(tg, name), look=(0.8 if name == "rayan" else -0.8))
        m = Image.new("L", sub.im.size, 0); ImageDraw.Draw(m).rounded_rectangle([3, 3, sub.w - 4, sub.h - 4], 24, fill=255)
        sub.im.putalpha(Image.composite(sub.im.split()[3], Image.new("L", m.size, 0), m))
        if not act: sub.im.putalpha(sub.im.split()[3].point(lambda v: int(v * 0.82)))
        c.im.alpha_composite(sub.im, (int(x0), int(y0)))
        nm = SPK_NAME[name]; tag = nm + (" · LEARNER" if name == "rayan" else " · MENTOR")
        c.chip(tag, x0 + 24 + c.tw(tag, 20, MONO) / 2 + 14, y0 + 30, 20, col, fill=(14, 14, 22))
        if act:
            for b in range(3):
                h_ = 8 + 14 * abs(math.sin(tg * 9 + b))
                bx = x1 - 34 + b * 10; d.rounded_rectangle([bx - 3, y0 + 30 - h_ / 2, bx + 3, y0 + 30 + h_ / 2], 3, fill=A(col, 1))
    # subtitle
    sp, cap = caption_chunk(i, t)
    if cap:
        col = SPK_COL[sp]
        if LAYOUT == "long":
            size = 38; lines = c.wrap(cap, size, 1700)
            hgt = 50 * len(lines) + 34; y1 = 1040; y0 = y1 - hgt
            c.rr([40, y0, 1880, y1], (14, 15, 22), 1, r=22, outline=col, width=3)
            for m, ln_ in enumerate(lines): c.text(ln_, 960, y0 + 17 + 25 + m * 50, size, WHITE, BOLD)
        else:
            size = 46; lines = c.wrap(cap, size, 940)
            hgt = 60 * len(lines) + 40; y0 = 935;
            c.rr([40, y0, 1040, y0 + hgt], (14, 15, 22), 1, r=26, outline=col, width=4)
            for m, ln_ in enumerate(lines): c.text(ln_, 540, y0 + 20 + 30 + m * 60, size, WHITE, BOLD)
    # progress line
    if LAYOUT == "long":
        d.rectangle([0, H - 6, W, H], fill=(255, 255, 255, 20)); d.rectangle([0, H - 6, W * tg / TOTAL, H], fill=A(ORANGE, 1))
    else:
        d.rounded_rectangle([40, 140, W - 40, 148], 4, fill=(255, 255, 255, 25)); d.rounded_rectangle([40, 140, 40 + (W - 80) * tg / TOTAL, 148], 4, fill=A(ORANGE, 1))
    im.alpha_composite(c.im)
    return im.convert("RGB")

def main(PANELS, KEYS, lesson_tag, part_names):
    def rf(i, t): return render(PANELS, KEYS, i, t, lesson_tag, part_names)
    if sys.argv[1] == "still":
        i, t = int(sys.argv[2]), float(sys.argv[3]); rf(i, t).save(f"{OUT}/still_{LAYOUT}_{i}_{t}.jpg", quality=88)
    elif sys.argv[1] == "sheet":
        pts = [(int(a), float(b)) for a, b in (x.split(":") for x in sys.argv[2:])]
        sw, sh = (640, 360) if LAYOUT == "long" else (360, 640)
        cols = 3 if LAYOUT == "long" else len(pts)
        rows = math.ceil(len(pts) / cols)
        sheet = Image.new("RGB", (sw * cols, sh * rows))
        for j, (i, t) in enumerate(pts): sheet.paste(rf(i, t).resize((sw, sh), Image.LANCZOS), ((j % cols) * sw, (j // cols) * sh))
        sheet.save(f"{OUT}/sheet.jpg", quality=88)
    else:
        i = int(sys.argv[2]); n = int(round(DURS[i] * FPS)); tmp = f"{OUT}/{LAYOUT}_scene{i}.tmp.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("CRF", "24"), "-pix_fmt", "yuv420p", tmp]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(n): pr.stdin.write(rf(i, f / FPS).tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.replace(tmp, f"{OUT}/{LAYOUT}_scene{i}.mp4")
