"""THE HUMAN FIREWALL - Ep 1 "The 2 AM Call". Composes Flow clips + stills + code-made UI into a 1080x1920 30 fps video.
Usage: python3 render.py [still T] | python3 render.py render a b  (frames a..b-1 -> part_a.mp4)"""
import json, math, os, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
GP = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(n if n.startswith("/") else GP + n, s)
    return _fc[k]
BOLD, SEMI, REG, XB = "Poppins-Bold.ttf", "Poppins-Medium.ttf", "Poppins-Regular.ttf", "Poppins-ExtraBold.ttf"
if not os.path.exists(GP + XB): XB = BOLD
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONT_EB = "MONT_EB"
WHITE = (255, 255, 255); RED = (255, 64, 84); VIOLET = (176, 120, 255); CYAN = (90, 220, 255); GOLD = (255, 205, 90); GREEN = (64, 222, 128)
def clamp(x): return max(0.0, min(1.0, x))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def A(c, a): return tuple(c[:3]) + (int(255 * clamp(a)),)

WORDS = json.load(open(os.path.join(HERE, "voices/words.json")))
TL = json.load(open(os.path.join(HERE, "timeline.json")))   # {"segs": [...], "voice": {"K1": start, ...}, "total": T}
TOTAL = TL["total"]

# ---------------- sources ----------------
class Clip:
    def __init__(self, path):
        self.path = path; self.p = None; self.idx = -1; self.last = None
    def frame(self, i):
        if self.p is None or i < self.idx:
            if self.p: self.p.kill()
            self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", self.path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-"], stdout=subprocess.PIPE)
            self.idx = -1
        while self.idx < i:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            self.last = Image.frombytes("RGB", (W, H), b); self.idx += 1
        return self.last.copy()
_clips = {}
def clip(name, t):
    if name not in _clips: _clips[name] = Clip(os.path.join(HERE, name))
    return _clips[name].frame(int(t * FPS))
_imgs = {}
def img(name):
    if name not in _imgs:
        im = Image.open(os.path.join(HERE, name)).convert("RGB")
        r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r * 1.15), int(im.height * r * 1.15)), Image.LANCZOS)
        _imgs[name] = im
    return _imgs[name]
def kenburns(name, t, dur, z0=1.0, z1=1.12, dx=0, dy=0):
    im = img(name); u = clamp(t / dur); z = z0 + (z1 - z0) * u
    cw = im.width / 1.15 / z; ch = cw * H / W
    cx = im.width / 2 + dx * u; cy = im.height / 2 + dy * u
    box = (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))
    return im.crop(box).resize((W, H), Image.LANCZOS)

# ---------------- drawing helpers ----------------
def text(d, xy, s, size, col, font=BOLD, a=1.0, anchor="mm", stroke=0, sc=(0, 0, 0)):
    if a <= 0.01: return
    d.text(xy, s, font=(MF(size) if font == MONT_EB else F(font, size)), fill=A(col, a), anchor=anchor, stroke_width=stroke, stroke_fill=A(sc, a))
def rr(d, box, fill, a=1.0, r=30, outline=None, w=4):
    if a <= 0.01: return
    d.rounded_rectangle(box, r, fill=A(fill, a) if fill else None, outline=A(outline, a) if outline else None, width=w)

def glowtext(ov, s, xy, size, col, a=1.0, blur=18, font=XB, stroke=10):
    if a <= 0.01: return
    FF = (lambda n_, sz: MF(sz)) if font == MONT_EB else F
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    d.text(xy, s, font=FF(font, size), fill=A(col, 1), anchor="mm")
    g = lay.filter(ImageFilter.GaussianBlur(blur))
    d.text(xy, s, font=FF(font, size), fill=A(WHITE if col != WHITE else WHITE, 1), anchor="mm", stroke_width=stroke, stroke_fill=(10, 6, 20, 255))
    d.text(xy, s, font=FF(font, size), fill=A(col, 1), anchor="mm")
    out = Image.alpha_composite(g, lay)
    if a < 1: out.putalpha(out.split()[3].point(lambda v: int(v * a)))
    ov.alpha_composite(out)

# subtitles: chunks of <= 4 words or up to punctuation
SPK = {"K": ("", WHITE), "M": ("MOM  (on the phone)", GOLD), "X": ("UNKNOWN MAN", RED), "S": ("VOICE MESSAGE", (255, 150, 210))}
def chunks(key):
    ws = WORDS[key]["words"]
    # drop words that belong to [audio tags]
    out = []; inside = False
    for t, s, e in ws:
        if t.startswith("["): inside = True
        if not inside: out.append((t, s, e))
        if t.endswith("]"): inside = False
    cs = []; cur = []
    for t, s, e in out:
        cur.append((t, s, e))
        n = len(cur)
        if n >= 6 or (t[-1] in ".!?" and not t.endswith("...")) or (t.endswith("...") and n >= 3):
            cs.append(cur); cur = []
    if cur: cs.append(cur)
    return [(" ".join(w for w, _, _ in c), c[0][1], c[-1][2]) for c in cs]
CH = {k: chunks(k) for k in WORDS}
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
_mf = {}
def MF(size):
    if size not in _mf:
        f = ImageFont.truetype(MONT, size); f.set_variation_by_name("ExtraBold"); _mf[size] = f
    return _mf[size]
HL = (255, 222, 70)
def subtitle(ov, T):
    """simple viral-style captions: Montserrat ExtraBold, white, thin black outline, current word in yellow"""
    d = ImageDraw.Draw(ov)
    for key, st in TL["voice"].items():
        if key not in CH: continue
        ws_all = [w for w in WORDS[key]["words"]]
        for s, a, b in CH[key]:
            if st + a - 0.05 <= T < st + b + 0.25:
                words = [w for w in ws_all if a - 1e-6 <= w[1] <= b + 1e-6]
                f = MF(68); lines = []; cur = []
                for w in words:
                    trial = " ".join(x[0] for x in cur + [w])
                    if f.getlength(trial) > 940 and cur: lines.append(cur); cur = [w]
                    else: cur.append(w)
                if cur: lines.append(cur)
                y0 = 1430 - (len(lines) - 1) * 42
                for j, ln in enumerate(lines):
                    full = " ".join(x[0] for x in ln); x = W / 2 - f.getlength(full) / 2
                    for wt, ws, we in ln:
                        on = st + ws <= T < st + we + 0.08
                        d.text((x, y0 + j * 84), wt, font=f, fill=A(HL if on else WHITE, 1), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0, 255))
                        x += f.getlength(wt + " ")
                return
def wrap(s, f, mw):
    out = []; cur = ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) > mw and cur: out.append(cur); cur = w
        else: cur = t
    out.append(cur); return out

def callcard(ov, t, a):
    """iOS-like incoming call banner at the top."""
    d = ImageDraw.Draw(ov); y = 260 + (1 - ease(t / 0.35)) * -200
    rr(d, [60, y, 1020, y + 230], (24, 20, 40), 0.92 * a, r=48, outline=(120, 90, 200), w=3)
    d.ellipse([100, y + 55, 220, y + 175], fill=A((90, 70, 150), a)); text(d, (160, y + 115), "M", 64, WHITE, BOLD, a)
    text(d, (250, y + 85), "MOM", 66, WHITE, XB, a, "lm")
    text(d, (250, y + 150), "incoming call  ·  2:03 AM", 34, (200, 190, 230), SEMI, a, "lm")
    pul = 1 + 0.08 * math.sin(t * 10)
    for k, (x, col) in enumerate([(800, (230, 50, 60)), (930, (40, 200, 90))]):
        r = 46 * (pul if k == 1 else 1)
        d.ellipse([x - r, y + 115 - r, x + r, y + 115 + r], fill=A(col, a))
    text(d, (800, y + 115), "×", 56, WHITE, SYM, a); text(d, (930, y + 113), "✆", 50, WHITE, SYM, a)

def threat(ov, t, a):
    """small, see-through banner at the very top so Kai's face stays visible"""
    d = ImageDraw.Draw(ov)
    rr(d, [170, 96, 910, 286], (40, 6, 14), 0.42 * a, r=30, outline=RED, w=4)
    text(d, (540, 146), "TRANSFER THE MONEY", 50, WHITE, XB, a, stroke=4, sc=(20, 0, 6))
    rem = max(0, 300 - t * 7.5)   # timer runs fast for drama
    text(d, (540, 228), f"{int(rem // 60):02d}:{int(rem % 60):02d}", 88, RED, MONO, a, stroke=4, sc=(20, 0, 6))

def waveform(ov, t, a, y=1000, col=CYAN, amp=1.0):
    d = ImageDraw.Draw(ov); n = 46
    for k in range(n):
        x = 110 + k * (860 / (n - 1))
        h = amp * (30 + 140 * abs(math.sin(k * 0.7 + t * 7) * math.sin(k * 0.23 + t * 3.1)))
        d.rounded_rectangle([x - 6, y - h / 2, x + 6, y + h / 2], 6, fill=A(col, a))

def voicemsg(ov, t, a):
    d = ImageDraw.Draw(ov); y = 300 + (1 - ease(t / 0.4)) * 120
    rr(d, [70, y, 1010, y + 300], (20, 16, 34), 0.94 * a, r=44, outline=(255, 150, 210), w=3)
    text(d, (120, y + 60), "Unknown number", 40, (220, 210, 240), SEMI, a, "lm")
    text(d, (960, y + 60), "now", 32, (160, 150, 190), REG, a, "rm")
    d.ellipse([110, y + 130, 230, y + 250], fill=A((255, 120, 190), a)); text(d, (174, y + 188), "▶", 52, WHITE, SYM, a)
    for k in range(30):
        x = 270 + k * 23; h = 16 + 70 * abs(math.sin(k * 1.3) * math.sin(k * 0.37 + 1))
        played = t > 1.0 and k < (t - 1.0) / 2.2 * 30
        d.rounded_rectangle([x, y + 190 - h / 2, x + 12, y + 190 + h / 2], 5, fill=A((255, 150, 210) if played else (110, 100, 140), a))
    text(d, (960, y + 260), "0:03", 30, (180, 170, 210), MONO, a, "rm")

def grade_still(im):
    return im

# ---------------- segments ----------------
def seg_at(T):
    for s in TL["segs"]:
        if s["a"] <= T < s["b"]: return s, T - s["a"]
    s = TL["segs"][-1]; return s, T - s["a"]

def base(s, t):
    k = s["kind"]
    if k == "clip": return clip(s["src"], t)
    if k == "kb": return kenburns(s["src"], t, s["b"] - s["a"], s.get("z0", 1.0), s.get("z1", 1.12), s.get("dx", 0), s.get("dy", 0))
    if k == "black": return Image.new("RGB", (W, H), (4, 2, 10))
    raise ValueError(k)

def overlays(ov, s, t, T):
    d = ImageDraw.Draw(ov); n = s["name"]; dur = s["b"] - s["a"]
    if n == "intro":
        callcard(ov, t + 1.0, 1.0)            # incoming call visible from frame 1 (cover)
        out = 1 - clamp((t - 2.4) / 0.3)
        if out > 0:
            pul = 1 + 0.02 * math.sin(t * 8)
            text(d, (W / 2, 1010), "2:03 AM", int(200 * pul), WHITE, XB, out, stroke=14, sc=(10, 4, 20))
            f = F(XB, 60); pill = "WHY IS MOM CALLING?"; w = f.getlength(pill) + 90
            rr(d, [W / 2 - w / 2, 1140, W / 2 + w / 2, 1240], (210, 20, 50), out, r=50, outline=WHITE, w=5)
            text(d, (W / 2, 1190), pill, 60, WHITE, XB, out)
    if n == "A" and t < 5.4:
        callcard(ov, t + 1.0, 1 - clamp((t - 5.0) / 0.4))
    if n == "B" and t > 2.4:
        threat(ov, t - 2.4, ease((t - 2.4) / 0.3) * (1 - clamp((t - (dur - 0.6)) / 0.5)))
    if n == "C" and 1.0 < t < 2.5:
        text(d, (W / 2, 420), "*cough*", 80, (230, 220, 240), BOLD, ease((t - 1.0) / 0.2) * (1 - clamp((t - 2.1) / 0.4)), stroke=8, sc=(0, 0, 0))
    if n == "explain":
        # her video, posted online -> copied voice. Minimal text.
        p = ease(t / 0.5)
        m = img("still_mother.png").resize((int(1080 * 0.86), int(1920 * 0.86)))
        crop = m.crop((90, 380, 90 + 740, 380 + 560))
        rr(d, [160, 290, 920, 870], (20, 16, 34), 0.9 * p, r=26, outline=(150, 110, 255), w=3)
        ov.paste(crop, (170, 300))
        if t > 2.0:
            waveform(ov, t, ease((t - 2.0) / 0.4), y=1060, col=CYAN)
        if t > 5.2:
            glowtext(ov, "THEY STOLE HER VOICE", (W / 2, 170), 70, RED, ease((t - 5.2) / 0.3), blur=14, stroke=6, font=MONT_EB)
    if n == "cliff":
        if t > 2.5:
            q = ease((t - 2.5) / 0.3) * (1 - clamp((t - 7.2) / 0.4))
            text(d, (W / 2, 300), "1 new voice message", 44, WHITE, MONT_EB, q, stroke=3)
            dd = ImageDraw.Draw(ov)
            for k in range(26):
                x = 300 + k * 18; h = 10 + 46 * abs(math.sin(k * 1.3) * math.sin(k * 0.37 + 1))
                on = 2.8 < t < 5.2 and k < (t - 2.8) / 2.3 * 26
                dd.rounded_rectangle([x, 380 - h / 2, x + 9, 380 + h / 2], 4, fill=A((255, 222, 70) if on else (200, 200, 220), q))
    if n == "title":
        if t > 0.3:
            q = ease((t - 0.3) / 0.6)
            text(d, (W / 2, 290), "Sara has been missing for 2 years...", 52, WHITE, MONT_EB, q, stroke=4)
            text(d, (W / 2, 380), "Is it her REAL voice... or AI?", 62, (255, 222, 70), MONT_EB, q, stroke=4)
        if t > 1.6:
            p = ease((t - 1.6) / 0.7)
            glowtext(ov, "THE HUMAN", (W / 2, 560), 112, WHITE, p, blur=20, stroke=8, font=MONT_EB)
            glowtext(ov, "FIREWALL", (W / 2, 690), 140, (150, 110, 255), p, blur=26, stroke=10, font=MONT_EB)
        if t > 2.6:
            q = ease((t - 2.6) / 0.5)
            text(d, (W / 2, 880), "To find out, watch Episode 2 on CyRukh", 46, WHITE, MONT_EB, q, stroke=3)
            text(d, (W / 2, 960), "Follow so you don't miss it", 46, (210, 200, 235), MONT_EB, q, stroke=3)
        if t > 3.4:
            q = ease((t - 3.4) / 0.5)
            text(d, (W / 2, 1090), "Comment SAFE", 60, (255, 222, 70), MONT_EB, q, stroke=4)
            text(d, (W / 2, 1165), "for my free phone safety PDF", 44, WHITE, MONT_EB, q, stroke=3)
        if t > 3.0:
            # arrow pointing down-left to the profile name / Follow button of Reels & Shorts
            q = ease((t - 3.0) / 0.4); bob = 14 * math.sin(t * 6)
            x0, y0, x1, y1 = 330, 1330 + bob, 150, 1560 + bob
            dd = ImageDraw.Draw(ov)
            dd.line([(x0, y0), (x1, y1)], fill=A(WHITE, q), width=14)
            ang = math.atan2(y1 - y0, x1 - x0)
            for s_ in (-1, 1):
                dd.line([(x1, y1), (x1 - 60 * math.cos(ang + s_ * 0.5), y1 - 60 * math.sin(ang + s_ * 0.5))], fill=A(WHITE, q), width=14)
            text(d, (360, 1300 + bob), "Follow", 44, WHITE, MONT_EB, q, "lm", stroke=3)

def render(T):
    s, t = seg_at(T)
    im = base(s, t).convert("RGBA")
    # transitions: fade from/to black at segment edges
    ov = Image.new("RGBA", (W, H))
    # readability gradients
    grad = GRAD
    im.alpha_composite(grad)
    overlays(ov, s, t, T)
    subtitle(ov, T)
    im.alpha_composite(ov)
    f = 1.0
    if t < s.get("fin", 0.25) and s["a"] > 0: f = ease(t / s.get("fin", 0.25))
    if s["b"] - (s["a"] + t) < s.get("fout", 0.2): f = min(f, ease((s["b"] - s["a"] - t) / s.get("fout", 0.2)))
    if f < 1: im = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), im, f)
    # grain
    rgb = im.convert("RGB")
    return rgb

def _grad():
    g = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(g)
    for y in range(H):
        a = 0
        if y > 1150: a = int(150 * ((y - 1150) / (H - 1150)) ** 1.2)
        if y < 220: a = max(a, int(110 * (1 - y / 220)))
        d.line([(0, y), (W, y)], fill=(4, 2, 12, a))
    return g
GRAD = _grad()

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for x in sys.argv[2:]:
            render(float(x)).save(os.path.join(HERE, f"still_{x}.jpg"), quality=88)
    elif sys.argv[1] == "render":
        a, b = int(sys.argv[2]), int(sys.argv[3])
        out = os.path.join(HERE, f"part_{a:05d}.mp4")
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(render(i / FPS).tobytes())
        p.stdin.close(); p.wait()
