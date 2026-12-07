import os, sys
os.environ.setdefault("VID_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

SPK = T["speakers"]
SX, SY, SS = 290, 1060, 1.0        # Sara neck point
MX, MY, MS = 800, 990, 0.92         # CyRukh body centre
# short on-screen captions (spoken text is longer); one per line
CAP = [
    ["My password is SUPER strong. I use it everywhere!", "Strong, but used everywhere? Still WEAK.", "3 fixes. Most people skip the last one."],
    ["A site gets hacked. Its passwords leak online.", "Attackers try them on email, banking and social apps.", "So one leak opens ALL my accounts?", "Exactly. One key, every door."],
    ["Fix 1: make it LONG. 3 or 4 random words.", "Long + random beats short + complicated."],
    ["Fix 2: a different password for every account.", "I can't remember 50 passwords!", "A password manager remembers them for you."],
    ["Fix 3: check if your email was in a leak.", "Leaked? Change it. Email + banking first."],
    ["My security: 6 to 7 out of 10!", "Next: the 2nd lock that stops thieves.", "Follow CyRukh!"],
]
EXPR = {(0, 1): "worry", (1, 2): "worry", (1, 3): "worry", (3, 1): "worry"}

def phone(fr, cx, cy, w, h, a=1.0, outline=CYAN):
    fr.d.rounded_rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], int(w * 0.12), fill=A((12, 18, 28), a), outline=A(outline, a), width=6)

def xmark(fr, cx, cy, r, a, col=RED, wdt=12):
    fr.d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=A(col, a), width=wdt)
    fr.d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=A(col, a), width=wdt)

def check(fr, cx, cy, r, a, col=GREEN):
    fr.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(col, a))
    fr.d.line([(cx - r*0.45, cy), (cx - r*0.1, cy + r*0.35), (cx + r*0.5, cy - r*0.35)], fill=A(BG, a), width=int(r * 0.22), joint="curve")

def icon2(fr, kind, x, y, r, a, edge=CYAN):
    d = fr.d
    if a <= 0.01: return
    if kind != "mail":
        icon(fr, kind, x, y, r, a)
        if edge != CYAN: d.ellipse([x - r, y - r, x + r, y + r], outline=A(edge, a), width=6)
        return
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((18, 34, 48), a), outline=A(edge, a), width=4 if edge == CYAN else 6)
    k = r * 0.5
    d.rectangle([x - k, y - k*0.65, x + k, y + k*0.65], fill=A(WHITE, a))
    d.line([(x - k, y - k*0.65), (x, y + k*0.1), (x + k, y - k*0.65)], fill=A((18, 34, 48), a), width=5)

def key(fr, cx, cy, s, a, col=GOLD):
    d = fr.d
    d.ellipse([cx - 34*s, cy - 34*s, cx + 34*s, cy + 34*s], outline=A(col, a), width=int(14*s))
    d.line([(cx + 30*s, cy), (cx + 110*s, cy)], fill=A(col, a), width=int(14*s))
    for dx in (70, 95): d.line([(cx + dx*s, cy), (cx + dx*s, cy + 26*s)], fill=A(col, a), width=int(12*s))

def header(fr, t, s, col=ACC, y=300):
    p, dy = pop(t, 0.05)
    f = F(MONO, 44); w = fr.d.textlength(s, font=f)
    fr.rrect([W/2 - w/2 - 30, y - 44 + dy, W/2 + w/2 + 30, y + 44 + dy], (6, 26, 40), p, r=14, outline=col, width=4)
    fr.text(s, y, 44, col, MONO, p, dy)

def active(i, t):
    """index of the line being spoken (or last spoken) in scene i at time t"""
    k = -1
    for j, c in enumerate(CUES[i]):
        if t >= c - 0.05: k = j
    return k

# ---------------- scenes (content area y 240..560) ----------------
def s0(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 3 // PASSWORDS", ACC, y=250, size=40)
    k = active(0, t)
    fade = 1 - clamp((t - C[2]) / 0.3)
    weak = clamp((t - C[1] - 1.2) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 0.3)
        fr.rrect([300, 320 + dy, 780, 410 + dy], (20, 26, 36), p * fade * (1 - weak), r=20, outline=GOLD, width=4)
        key(fr, 360, 365 + dy, 0.45, p * fade * (1 - weak))
        fr.text("Sunshine#99", 365 + dy, 46, WHITE, MONO, p * fade * (1 - weak), x=590)
        for j, kind in enumerate(["mail", "bank", "chat", "photo"]):
            pj, dyj = pop(t, C[0] + 0.9 + j * 0.3)
            x = 240 + j * 200
            fr.d.line([(540, 412 + dy), (x, 455 + dyj)], fill=A(GOLD if weak < 0.5 else RED, pj * fade * 0.8), width=5)
            icon2(fr, kind, x, 500 + dyj, 55, pj * fade, RED if weak > 0.5 else CYAN)
        if weak > 0:
            fr.glitch("STILL WEAK", 365, 88, RED, weak * fade, t, 1.3)
    p3, dy3 = pop(t, C[2])
    if p3 > 0:
        fr.glow("3 FIXES", 380 + dy3, 110, WHITE, p3, blur=18)
        for j in range(3):
            x = 360 + j * 180; last = j == 2
            col = GOLD if last else ACC
            pul = 1 + (0.12 * math.sin(t * 8) if last and t > C[2] + 1.2 else 0)
            r = 40 * pul
            fr.d.ellipse([x - r, 500 - r, x + r, 500 + r], fill=A((10, 30, 46), p3), outline=A(col, p3), width=5)
            fr.text(str(j + 1), 500, 46, col, BOLD, p3, x=x)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "WHY REUSE IS RISKY", RED, y=275)
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, C[0] + 0.2)
    if f1 > 0 and p > 0:
        fr.rrect([150, 340 + dy, 930, 540 + dy], (30, 12, 20), p * f1, r=20, outline=RED, width=4)
        fr.text("LEAKED LOGINS", 372 + dy, 34, RED, MONO, p * f1)
        for j, (u, pw) in enumerate([("s***@mail.com", "Sunshine#99"), ("a***@mail.com", "********"), ("m***@mail.com", "********")]):
            pj = clamp((t - C[0] - 1.0 - j * 0.35) / 0.25)
            fr.text(f"{u} : {pw}", 418 + j * 40 + dy, 32, WHITE if j == 0 else MUTED, MONO, p * f1 * pj)
    if t > C[1] - 0.1 and t < C[3]:
        for j, (kind, lab) in enumerate([("mail", "EMAIL"), ("bank", "BANK"), ("chat", "SOCIAL")]):
            pj, dyj = pop(t, C[1] + 0.3 + j * 0.6)
            x = 270 + j * 270
            opened = clamp((t - C[1] - 0.9 - j * 0.6) / 0.2)
            icon2(fr, kind, x, 415 + dyj, 62, pj, RED if opened > 0.5 else CYAN)
            fr.text("OPENED" if opened > 0.5 else "trying...", 515 + dyj, 32, RED if opened > 0.5 else MUTED, MONO, pj, x=x)
    p4, dy4 = pop(t, C[3])
    if p4 > 0:
        key(fr, 300, 440 + dy4, 0.8, p4)
        fr.glow("ONE KEY,", 400 + dy4, 72, GOLD, p4, blur=12, x=640)
        fr.glow("EVERY DOOR", 490 + dy4, 72, WHITE, p4, blur=12, x=640)

def s2(fr, t):
    C = CUES[2]; st, ln = LINES[2][0]
    header(fr, t, "FIX 1: MAKE IT LONG", ACC)
    f1 = 1 - clamp((t - C[1]) / 0.3)
    words = [("purple", (192, 132, 252)), ("camel", GOLD), ("rocket", RED), ("tea", GREEN)]
    xs = [215, 445, 680, 885]
    for j, (wd_, col) in enumerate(words):
        pj, dyj = pop(t, st + ln * 0.58 + j * 0.42)
        if pj * f1 <= 0: continue
        w = F(BOLD, 48).getlength(wd_) + 40
        fr.rrect([xs[j] - w/2, 410 + dyj, xs[j] + w/2, 500 + dyj], (14, 28, 44), pj * f1, r=45, outline=col, width=4)
        fr.text(wd_, 455 + dyj, 48, col, BOLD, pj * f1, x=xs[j])
    rows = [("P@ss1!", "short", RED, 0.18, False), ("purple camel rocket tea", "long", GREEN, 1.0, True)]
    for j, (s, lab, col, frac, ok) in enumerate(rows):
        pj, dyj = pop(t, C[1] + 0.2 + j * 0.5)
        if pj <= 0: continue
        y = 355 + j * 98
        fr.rrect([70, y + dyj, 1010, y + 85 + dyj], CARD, pj, r=22, outline=col, width=4)
        fr.text(s, y + 32 + dyj, 38, WHITE, MONO, pj, x=105, anchor="lm")
        v = ease((t - C[1] - 0.5 - j * 0.5) / 0.8)
        fr.d.rounded_rectangle([105, y + 60 + dyj, 105 + 760, y + 72 + dyj], 7, fill=A((30, 40, 55), pj))
        fr.d.rounded_rectangle([105, y + 60 + dyj, 105 + max(14, 760 * frac * v), y + 72 + dyj], 7, fill=A(col, pj))
        if ok: check(fr, 950, y + 42 + dyj, 32, pj * v)
        else: xmark(fr, 950, y + 42 + dyj, 24, pj * v)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "FIX 2: ONE PER ACCOUNT", ACC)
    f1 = 1 - clamp((t - C[2]) / 0.3)
    keys = [("mail", (192, 132, 252)), ("bank", GOLD), ("chat", GREEN)]
    for j, (kind, col) in enumerate(keys):
        pj, dyj = pop(t, C[0] + 0.4 + j * 0.4)
        x = 230 + j * 310
        icon2(fr, kind, x - 50, 450 + dyj, 58, pj * f1)
        key(fr, x + 30, 450 + dyj, 0.55, pj * f1, col)
    p, dy = pop(t, C[2] + 0.4)
    if p > 0:
        fr.rrect([120, 355 + dy, 960, 545 + dy], (8, 30, 46), p, r=30, outline=ACC, width=5)
        cx, cy = 230, 450 + dy
        fr.d.ellipse([cx - 66, cy - 66, cx + 66, cy + 66], fill=A((14, 50, 70), p), outline=A(ACC, p), width=5)
        lock(fr, cx, cy - 4, 1.0, p, ease((t - C[2] - 1.0) / 0.4), ACC)
        fr.text("PASSWORD", 405 + dy, 54, WHITE, BOLD, p, x=330, anchor="lm")
        fr.text("MANAGER", 465 + dy, 54, ACC, BOLD, p, x=330, anchor="lm")
        q = clamp((t - C[2] - 2.0) / 0.3)
        fr.text("remembers + creates", 515 + dy, 32, MUTED, SEMI, p * q, x=330, anchor="lm")

def s4(fr, t):
    C = CUES[4]
    header(fr, t, "FIX 3: CHECK FOR LEAKS", GOLD)
    p, dy = pop(t, C[0] + 1.5)
    if p > 0:
        fr.rrect([90, 355 + dy, 990, 440 + dy], (235, 240, 248), p, r=42)
        lock(fr, 150, 400 + dy, 0.42, p, 1.0, (40, 140, 90))
        fr.text("haveibeenpwned.com", 397 + dy, 50, (20, 30, 50), BOLD, p, x=560)
    p2, dy2 = pop(t, C[1])
    if p2 > 0:
        for j, (s, col) in enumerate([("1  EMAIL", ACC), ("2  BANKING", GOLD)]):
            pj, dyj = pop(t, C[1] + 2.4 + j * 0.6)
            x = 330 + j * 420
            fr.rrect([x - 170, 470 + dyj, x + 170, 540 + dyj], (14, 28, 44), pj, r=35, outline=col, width=4)
            fr.text(s, 505 + dyj, 40, col, BOLD, pj, x=x)

def s5(fr, t):
    C = CUES[5]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 6 + 1 * ease((t - C[0] - 0.9) / 1.0)
        col = GOLD if sc < 6.5 else GREEN
        fr.glow(f"{int(round(sc))}/10", 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((40, 50, 65), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + 66 * on, 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (6, 26, 40), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 4", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("The 2nd lock that", 385 + dy3, 58, WHITE, BOLD, p3)
        fr.text("stops thieves", 460 + dy3, 58, WHITE, BOLD, p3)
        lock(fr, 860, 480 + dy3, 0.7, p3, 1.0, GOLD)
        lock(fr, 220, 480 + dy3, 0.7, p3, 1.0, ACC)

SCENES = list(zip([s0, s1, s2, s3, s4, s5], DURS))
REDMAP = {1: 0.35}

def characters(cf, i, t, tg):
    """Sara + CyRukh, their name labels and the speech bubble of whoever is talking (not slid between scenes)."""
    k = active(i, t)
    who = SPK[i][k] if k >= 0 else None
    expr = EXPR.get((i, k), "smile")
    sara(cf, SX, SY, 1, expr, i == 0, SS, tg, talk=talk("sara"))
    mentor(cf, MX, MY, 1, MS, tg, talk=talk("cyrukh"), wave=1.0 if (i == 5 and k == 2) or (i == 0 and t < 0.1) else 0.0)
    last = i == len(SCENES) - 1 and t > CUES[5][2] - 0.1
    if not last:
        cf.text("Sara", 1440, 46, (192, 160, 255), BOLD, x=SX)
        cf.text("CyRukh", 1440, 46, GREEN, BOLD, x=MX)
    else:
        p, dy = pop(t, CUES[5][2])
        pulse = 1 + 0.04 * math.sin((t - CUES[5][2]) * 7)
        w, h = 340 * pulse, 62 * pulse
        cf.rrect([540 - w, 1432 - h + dy, 540 + w, 1432 + h + dy], GREEN, p, r=int(h))
        fb = F(BOLD, int(56 * pulse)); tw = cf.d.textlength("FOLLOW CyRukh", font=fb)
        x0 = 540 - tw / 2
        cf.text("FOLLOW Cy", 1432 + dy, int(56 * pulse), BG, BOLD, p, x=x0, anchor="lm")
        cf.text("Rukh", 1432 + dy, int(56 * pulse), WHITE, BOLD, p, x=x0 + cf.d.textlength("FOLLOW Cy", font=fb), anchor="lm")
    if k >= 0:
        st = CUES[i][k]
        a = ease((t - st + 0.05) / 0.2)
        if i < len(SCENES) - 1 and t > DURS[i] - 0.25: a *= 1 - ease((t - (DURS[i] - 0.25)) / 0.25)
        if who == "sara": speech(cf, CAP[i][k], 510, 790, 900, WHITE, (192, 132, 252), a, "left")
        else: speech(cf, CAP[i][k], 560, 740, 900, WHITE, GREEN, a, "right")

def render_frame(i, t):
    fn, dur = SCENES[i]
    tg = sum(DURS[:i]) + t
    set_now(tg)
    fr = Frame(); fn(fr, t); ov = fr.ov
    dx = 0; out = 1.0
    if i > 0 and t < 0.3: dx = int((1 - ease(t / 0.3)) * 150); out = ease(t / 0.22)
    if i < len(SCENES) - 1 and t > dur - 0.25:
        u = ease((t - (dur - 0.25)) / 0.25); dx = int(-130 * u); out = 1 - u
    if out < 1: ov.putalpha(ov.split()[3].point(lambda v: int(v * out)))
    red = REDMAP.get(i, 0) * (0.65 + 0.35 * math.sin(t * 5))
    if i == 1: red *= clamp((t - CUES[1][1]) / 0.4) * (1 - clamp((t - CUES[1][3]) / 0.4))
    im = background(tg, red)
    if dx:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste(ov, (dx, 0)); ov = sh
    im.alpha_composite(ov)
    cf = Frame(); characters(cf, i, t, tg); im.alpha_composite(cf.ov)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 120, W - 60, 130], 5, fill=(255, 255, 255, 25))
    d.rounded_rectangle([60, 120, 60 + (W - 120) * (tg / TOTAL), 130], 5, fill=ACC + (255,))
    im.alpha_composite(BADGE, (56, 148))
    fb = F(BOLD, 32)
    d.text((124, 177), "Cy", font=fb, fill=WHITE + (230,), anchor="lm")
    d.text((124 + fb.getlength("Cy"), 177), "Rukh", font=fb, fill=GREEN + (230,), anchor="lm")
    return im.convert("RGB")

def render_scene(i):
    n = int(round(SCENES[i][1] * FPS))
    tmp = f"{OUT}/scene{i}.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n): pr.stdin.write(render_frame(i, k / FPS).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, f"{OUT}/scene{i}.mp4")

if __name__ == "__main__":
    if sys.argv[1] == "still":
        i, t = int(sys.argv[2]), float(sys.argv[3])
        render_frame(i, t).save(f"{OUT}/still_{i}_{t}.jpg", quality=85)
    elif sys.argv[1] == "sheet":
        pts = [(int(a), float(b)) for a, b in (x.split(":") for x in sys.argv[2:])]
        ims = [render_frame(i, t).resize((360, 640)) for i, t in pts]
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for j, im_ in enumerate(ims): sheet.paste(im_, (360 * j, 0))
        sheet.save(f"{OUT}/sheet.jpg", quality=85)
    else:
        render_scene(int(sys.argv[2]))
