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
    d.text(xy, s, font=F(font, size), fill=A(col, a), anchor=anchor, stroke_width=stroke, stroke_fill=A(sc, a))
def rr(d, box, fill, a=1.0, r=30, outline=None, w=4):
    if a <= 0.01: return
    d.rounded_rectangle(box, r, fill=A(fill, a) if fill else None, outline=A(outline, a) if outline else None, width=w)

def glowtext(ov, s, xy, size, col, a=1.0, blur=18, font=XB, stroke=10):
    if a <= 0.01: return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    d.text(xy, s, font=F(font, size), fill=A(col, 1), anchor="mm")
    g = lay.filter(ImageFilter.GaussianBlur(blur))
    d.text(xy, s, font=F(font, size), fill=A(WHITE if col != WHITE else WHITE, 1), anchor="mm", stroke_width=stroke, stroke_fill=(10, 6, 20, 255))
    d.text(xy, s, font=F(font, size), fill=A(col, 1), anchor="mm")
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
def subtitle(ov, T):
    d = ImageDraw.Draw(ov)
    for key, st in TL["voice"].items():
        if key not in CH: continue
        for s, a, b in CH[key]:
            if st + a - 0.05 <= T < st + b + 0.25:
                lab, col = SPK[key[0]]
                k = ease((T - st - a + 0.05) / 0.12)
                f = F(XB, 70); lines = wrap(s, f, 960)
                y0 = 1420 - (len(lines) - 1) * 44
                if lab:
                    tw = F(MONO, 30).getlength(lab) + 40
                    rr(d, [W / 2 - tw / 2, y0 - 108, W / 2 + tw / 2, y0 - 62], (12, 8, 24), 0.85 * k, r=22, outline=col, w=3)
                    text(d, (W / 2, y0 - 85), lab, 30, col, MONO, k)
                for j, ln in enumerate(lines):
                    text(d, (W / 2, y0 + j * 88), ln, 70, col, XB, k, stroke=9, sc=(8, 4, 16))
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
    d = ImageDraw.Draw(ov)
    shake = (random.Random(int(t * 30)).uniform(-4, 4) if t < 0.6 else 0)
    rr(d, [70 + shake, 250, 1010 + shake, 520], (40, 6, 14), 0.9 * a, r=34, outline=RED, w=5)
    text(d, (540 + shake, 320), "TRANSFER THE MONEY", 66, WHITE, XB, a)
    rem = max(0, 300 - t * 7.5)   # timer runs fast for drama
    text(d, (540, 430), f"{int(rem // 60):02d}:{int(rem % 60):02d}", 110, RED, MONO, a)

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
        # big cover title from frame 1 (Shorts/Reels cover)
        out = 1 - clamp((t - 2.2) / 0.3)
        if out > 0:
            pul = 1 + 0.02 * math.sin(t * 8)
            text(d, (W / 2, 560), "2:03 AM", int(190 * pul), WHITE, XB, out, stroke=14, sc=(10, 4, 20))
            text(d, (W / 2, 760), "MOM IS CALLING", int(118 * pul), GOLD, XB, out, stroke=12, sc=(10, 4, 20))
            f = F(BOLD, 56); pill = "SHE'S ASLEEP NEXT DOOR"; w = f.getlength(pill) + 80
            rr(d, [W / 2 - w / 2, 880, W / 2 + w / 2, 975], (210, 20, 50), out, r=48, outline=WHITE, w=5)
            text(d, (W / 2, 927), pill, 56, WHITE, BOLD, out)
        vib = 1 - clamp((t - 2.2) / 0.3)
    if n == "A" and 0.2 < t < 5.4:
        callcard(ov, t - 0.2, 1 - clamp((t - 5.0) / 0.4))
    if n == "B" and t > 2.4:
        threat(ov, t - 2.4, ease((t - 2.4) / 0.3) * (1 - clamp((t - (dur - 0.6)) / 0.5)))
    if n == "C" and 0.1 < t < 1.6:
        text(d, (W / 2, 420), "*cough*", 80, (230, 220, 240), BOLD, ease((t - 0.1) / 0.2) * (1 - clamp((t - 1.2) / 0.4)), stroke=8, sc=(0, 0, 0))
    if n == "explain":
        # mother's video post -> waveform -> fake voice
        p = ease(t / 0.5)
        rr(d, [140, 240, 940, 980], (20, 16, 34), 0.95 * p, r=40, outline=(120, 90, 200), w=3)
        m = img("still_mother.png").resize((int(1080 * 0.86), int(1920 * 0.86)))
        crop = m.crop((90, 380, 90 + 740, 380 + 560))
        ov.paste(crop, (170, 300))
        rr(d, [170, 300, 910, 860], None, p, r=8, outline=(255, 255, 255), w=2)
        text(d, (190, 280), "Mom's video  ·  posted online", 30, (200, 190, 230), SEMI, p, "lm")
        text(d, (540, 920), "♥ 214     ▶ 0:15", 40, (255, 150, 200), SYM, p)
        if t > 2.0:
            q = ease((t - 2.0) / 0.4)
            waveform(ov, t, q, y=1110, col=CYAN)
            text(d, (W / 2, 1230), "VOICE COPIED BY AI", 54, CYAN, XB, q, stroke=6, sc=(0, 0, 0))
        if t > 5.2:
            glowtext(ov, "THEY STOLE HER VOICE", (W / 2, 160), 72, RED, ease((t - 5.2) / 0.3), blur=14, stroke=8)
    if n == "cliff":
        if 0.2 < t < dur - 0.2:
            voicemsg(ov, t - 0.2, 1 - clamp((t - (dur - 0.6)) / 0.4))
    if n == "title":
        p = ease(t / 0.6)
        glowtext(ov, "THE HUMAN", (W / 2, 430), 120, WHITE, p, blur=20, stroke=10)
        glowtext(ov, "FIREWALL", (W / 2, 560), 150, (150, 110, 255), p, blur=26, stroke=12)
        text(d, (W / 2, 680), "Every attack begins with a human emotion.", 40, (220, 210, 245), SEMI, p, stroke=4, sc=(0, 0, 0))
        text(d, (W / 2, 260), "EPISODE 1  ·  THE 2 AM CALL", 36, (200, 190, 230), MONO, p)
        if t > 1.0:
            q = ease((t - 1.0) / 0.4)
            rr(d, [80, 830, 1000, 1110], (14, 10, 28), 0.88 * q, r=36, outline=GREEN, w=4)
            text(d, (W / 2, 900), "A familiar voice is NOT proof.", 50, WHITE, XB, q)
            text(d, (W / 2, 975), "Hang up. Call them back yourself.", 46, GREEN, BOLD, q)
            text(d, (W / 2, 1045), "Agree a family code word.", 42, (220, 210, 245), SEMI, q)
    if n == "end":
        p = ease(t / 0.4); pul = 1 + 0.03 * math.sin(t * 7)
        logo = Image.open(os.path.join(HERE, "..", "cyrukh-watermark.png")).convert("RGBA").resize((170, 170))
        ov.alpha_composite(logo, (W // 2 - 85, 430))
        text(d, (W / 2, 660), "CyRukh", 90, WHITE, XB, p)
        w_, h_ = 470 * pul, 95 * pul
        rr(d, [W / 2 - w_, 820 - h_, W / 2 + w_, 820 + h_], GREEN, p, r=60, outline=WHITE, w=6)
        text(d, (W / 2, 790), "FOLLOW + COMMENT SAFE", int(58 * pul), (8, 20, 12), XB, p)
        text(d, (W / 2, 862), "FREE PHONE SAFETY CHECKLIST", int(40 * pul), (8, 20, 12), BOLD, p)
        text(d, (W / 2, 1060), "EPISODE 2 · COMING SOON", 44, (200, 190, 230), MONO, p)
        text(d, (W / 2, 1130), "Is it really Sara?", 58, (255, 150, 210), XB, p)

def render(T):
    s, t = seg_at(T)
    im = base(s, t).convert("RGBA")
    # transitions: fade from/to black at segment edges
    ov = Image.new("RGBA", (W, H))
    # readability gradients
    grad = GRAD
    im.alpha_composite(grad)
    overlays(ov, s, t, T)
    if s['name'] != 'title': subtitle(ov, T)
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
