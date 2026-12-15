import os, sys
os.environ.setdefault("VID_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

SPK = T["speakers"]
SX, SY, SS = 290, 1060, 1.0        # Sara neck point
MX, MY, MS = 800, 990, 0.92         # CyRukh body centre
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



CAP = [["Stop trusting the padlock. Check the address!", "My bank page has a padlock. Safe, right?"],
       ["Padlock = the connection is encrypted.", "But scam sites get a padlock too, often free."],
       ["Read the address: real name, spelled right?", "\"yourbank-verify.help\"? NOT my bank!"],
       ["Type the address or open the official app.", "Padlock = private, NOT honest!"],
       ["My security: 9.9 out of 10!", "Next: SIM swap. Someone steals your number.", "Follow + comment SAFE for my free checklist!"]]
EXPR = {(2, 1): "worry"}

TT = 1.8   # opening cover: 2-3 HUGE words, visible from frame 1 (this frame is the Instagram/Shorts cover)
COVER = ("PADLOCK", "= SAFE?", "SCAM SITES HAVE IT TOO")
def cover(fr, t):
    out = 1 - clamp((t - TT + 0.25) / 0.25)
    if out <= 0: return
    l1, l2, pill = COVER
    pul = 1 + 0.025 * math.sin(t * 9)
    for txt, y, col in ((l1, 380, WHITE), (l2, 550, GOLD)):
        fr.d.text((W / 2, y), txt, font=F(BOLD, int(150 * pul)), fill=A(col, out), anchor="mm", stroke_width=12, stroke_fill=A((10, 8, 16), out))
    f = F(BOLD, 60); w = f.getlength(pill) + 70
    fr.rrect([W / 2 - w / 2, 653, W / 2 + w / 2, 743], (210, 20, 40), out, r=45, outline=WHITE, width=6)
    fr.text(pill, 697, 60, WHITE, BOLD, out)

def addrbar(fr, x0, y0, x1, y1, a, url, hl=None, hla=0.0, size=40):
    """browser address bar with a padlock; hl = substring of url to highlight red"""
    fr.rrect([x0, y0, x1, y1], (236, 240, 246), a, r=(y1 - y0) // 2)
    cy = (y0 + y1) / 2
    lock(fr, x0 + 50, cy - 6, 0.42, a, 1.0, (22, 163, 74))
    f = F(SEMI, size); x = x0 + 90
    if hl and hl in url:
        pre, post = url.split(hl, 1)
        fr.text(pre, cy, size, (20, 24, 40), SEMI, a, x=x, anchor="lm"); x += f.getlength(pre)
        w = f.getlength(hl)
        if hla > 0: fr.rrect([x - 6, cy - size * 0.75, x + w + 6, cy + size * 0.75], (220, 38, 38), a * hla, r=10)
        c = tuple(int(20 + (255 - 20) * hla) for _ in range(3))
        fr.text(hl, cy, size, c, SEMI, a, x=x, anchor="lm"); x += w
        fr.text(post, cy, size, (20, 24, 40), SEMI, a, x=x, anchor="lm")
    else:
        fr.text(url, cy, size, (20, 24, 40), SEMI, a, x=x, anchor="lm")

def s0(fr, t):
    C = CUES[0]
    fr.glitch("CHAPTER 10 // THE PADLOCK", 250, 44, ACC, 1, t, 0.4)
    cover(fr, t)
    a = ease((t - TT) / 0.3)
    if a > 0:
        fr.rrect([60, 300, 1020, 560], (18, 22, 32), a, r=26, outline=(60, 75, 110), width=3)
        addrbar(fr, 90, 320, 990, 396, a, "https://••••••••••", size=38)
        fr.text("Log in to your bank", 440, 40, WHITE, BOLD, a)
        fr.rrect([180, 475, 900, 535], (40, 46, 60), a, r=14)
        fr.text("Password: ••••••••", 505, 34, MUTED, SEMI, a, x=210, anchor="lm")
    if len(C) > 1 and t > C[1] + 1.2:
        p, dy = pop(t, C[1] + 1.2)
        fr.rrect([740, 520 + dy, 1010, 600 + dy], (200, 20, 40), p, r=40, outline=WHITE, width=4)
        fr.text("SAFE??", 560 + dy, 46, WHITE, BOLD, p, x=875)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "WHAT THE PADLOCK MEANS", GREEN, y=270)
    f1 = 1 - clamp((t - C[1] + 0.1) / 0.3)
    if f1 > 0:
        pp, dp = pop(t, C[0] + 0.3)
        a = pp * f1
        phone(fr, 160, 440 + dp, 120, 200, a, CYAN)
        fr.text("YOU", 440 + dp, 34, WHITE, BOLD, a, x=160)
        fr.rrect([830, 350 + dp, 1000, 530 + dp], (30, 40, 70), a, r=16, outline=CYAN, width=4)
        fr.text("SITE", 440 + dp, 34, WHITE, BOLD, a, x=915)
        pt = ease((t - C[0] - 1.6) / 0.6) * f1
        fr.rrect([235, 410 + dp, 235 + 590 * pt, 470 + dp], (22, 120, 80), a, r=30)
        if pt > 0.9:
            lock(fr, 530, 432 + dp, 0.62, a, 1.0, WHITE)
        ph, dh = pop(t, C[0] + 3.2)
        pe, de = pop(t, C[0] + 2.2)
        fr.text("ENCRYPTED", 372 + de, 44, GREEN, BOLD, pe * f1, x=530)
    if t > C[1]:
        p, dy = pop(t, C[1] + 0.05)
        fr.rrect([60, 230, 1020, 560], BG, p, r=20)
        fr.rrect([90, 300 + dy, 990, 540 + dy], (60, 10, 20), p, r=26, outline=RED, width=5)
        lock(fr, 200, 410 + dy, 1.1, p, 1.0, (22, 163, 74))
        fr.text("SCAM SITES", 385 + dy, 64, WHITE, BOLD, p, x=310, anchor="lm")
        fr.text("have it TOO", 465 + dy, 64, GOLD, BOLD, p, x=310, anchor="lm")

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "READ THE ADDRESS", GOLD, y=270)
    p, dy = pop(t, C[0] + 0.6)
    hla = ease((t - C[1] - 1.2) / 0.3)
    addrbar(fr, 50, 350 + dy, 1030, 440 + dy, p, "https://yourbank-verify.help", "-verify.help", hla, size=46)
    pa, da = pop(t, C[0] + 2.0)
    check(fr, 130, 500 + da, 24, pa * (1 - hla))
    fr.text("Real name? Spelled right?", 500 + da, 42, WHITE, BOLD, pa * (1 - hla), x=175, anchor="lm")
    if hla > 0:
        pn, dn = pop(t, C[1] + 1.2)
        xmark(fr, 130, 505 + dn, 20, pn, RED, 10)
        fr.text("NOT your bank's name!", 505 + dn, 46, RED, BOLD, pn, x=175, anchor="lm")

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "BEST RULE", GREEN, y=270)
    f1 = 1 - clamp((t - C[1] + 0.1) / 0.3)
    rows = [(0.9, "check", "Type the address yourself"), (2.6, "check", "Or open the official app"), (4.4, "x", "Never log in from a link")]
    for k, (dt_, kind, s) in enumerate(rows):
        pr, dr = pop(t, C[0] + dt_)
        y = 360 + k * 70 + dr
        if kind == "check": check(fr, 130, y, 24, pr * f1)
        else: xmark(fr, 130, y, 20, pr * f1, RED, 10)
        fr.text(s, y, 44, WHITE if kind == "check" else RED, BOLD, pr * f1, x=180, anchor="lm")
    if t > C[1]:
        p, dy = pop(t, C[1] + 0.05)
        fr.rrect([110, 320 + dy, 970, 540 + dy], (40, 30, 8), p, r=30, outline=GOLD, width=5)
        lock(fr, 210, 425 + dy, 0.9, p, 1.0, GREEN)
        fr.text("= PRIVATE", 390 + dy, 62, GREEN, BOLD, p, x=300, anchor="lm")
        fr.text("NOT = HONEST", 475 + dy, 62, GOLD, BOLD, p, x=300, anchor="lm")

def s4(fr, t):
    C = CUES[4]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 9.8 + 0.1 * ease((t - C[0] - 1.6) / 1.0)
        col = GOLD if sc < 9.85 else GREEN
        lab = "9.8/10" if sc < 9.85 else "9.9/10"
        fr.glow(lab, 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((45, 45, 70), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + max(24, 66 * on), 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (10, 24, 36), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 11", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("SIM SWAP:", 385 + dy3, 56, WHITE, BOLD, p3)
        fr.text("someone steals your number", 460 + dy3, 50, GOLD, BOLD, p3)

def header(fr, t, s, col=ACC, y=300):
    p, dy = pop(t, 0.05)
    f = F(MONO, 44); w = fr.d.textlength(s, font=f)
    fr.rrect([W/2 - w/2 - 30, y - 44 + dy, W/2 + w/2 + 30, y + 44 + dy], (6, 26, 40), p, r=14, outline=col, width=4)
    fr.text(s, y, 44, col, MONO, p, dy)

SCENES = list(zip([s0, s1, s2, s3, s4], DURS))
REDMAP = {}

def characters(cf, i, t, tg):
    """Sara + CyRukh, their name labels and the speech bubble of whoever is talking (not slid between scenes)."""
    k = active(i, t)
    who = SPK[i][k] if k >= 0 else None
    expr = EXPR.get((i, k), "smile")
    sara(cf, SX, SY, 1, expr, i == 0, SS, tg, talk=talk("sara"))
    mentor(cf, MX, MY, 1, MS, tg, talk=talk("cyrukh"), wave=1.0 if (i == 4 and k == 2) or (i == 0 and t < 0.1) else 0.0)
    last = i == len(SCENES) - 1 and t > CUES[4][2] - 0.1
    if not last:
        cf.text("Sara", 1440, 46, (192, 160, 255), BOLD, x=SX)
        cf.text("CyRukh", 1440, 46, GREEN, BOLD, x=MX)
    else:
        p, dy = pop(t, CUES[4][2])
        pulse = 1 + 0.03 * math.sin((t - CUES[4][2]) * 7)
        w, h = 420 * pulse, 82 * pulse
        cf.rrect([540 - w, 1430 - h + dy, 540 + w, 1430 + h + dy], GREEN, p, r=40, outline=WHITE, width=5)
        s1_ = int(54 * pulse); fb = F(BOLD, s1_)
        a1, b1 = "FOLLOW + COMMENT ", "SAFE"
        x0 = 540 - (fb.getlength(a1) + fb.getlength(b1)) / 2
        cf.text(a1, 1392 + dy, s1_, BG, BOLD, p, x=x0, anchor="lm")
        cf.text(b1, 1392 + dy, s1_, WHITE, BOLD, p, x=x0 + fb.getlength(a1), anchor="lm")
        s2_ = int(50 * pulse); fa = F("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s2_); fb2 = F(BOLD, s2_)
        t2 = " FREE CHECKLIST"; tw = fa.getlength("\u2192") + fb2.getlength(t2); x1 = 540 - tw / 2
        cf.d.text((x1, 1468 + dy), "\u2192", font=fa, fill=A(BG, p), anchor="lm")
        cf.text(t2, 1470 + dy, s2_, BG, BOLD, p, x=x1 + fa.getlength("\u2192"), anchor="lm")
    if k >= 0:
        st = CUES[i][k]
        a = ease((t - st + 0.05) / 0.2)
        if i < len(SCENES) - 1 and t > DURS[i] - 0.25: a *= 1 - ease((t - (DURS[i] - 0.25)) / 0.25)
        if i == 0: a *= ease((t - TT) / 0.25)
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
    pass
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
