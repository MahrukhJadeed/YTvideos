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



CAP = [["Bank guy: share your screen to fix my app?", "STOP! That's how people lose savings."],
       ["He sees your balance AND your codes.", "So I hang up + call the number on my card."],
       ["Rule 2: official app store only. Never a link.", "Rule 3: app lock ON (face / fingerprint)."],
       ["Rule 4: transaction alerts ON. See every payment.", "And I log out on shared phones!"],
       ["My security: 9.8 out of 10!", "Next: does the padlock mean SAFE?", "Follow + comment SAFE for my free checklist!"]]
EXPR = {(0, 0): "worry"}

def toggle(fr, x, y, on, a, col=GREEN):
    c = tuple(int(70 + (cc - 70) * on) for cc in col)
    fr.d.rounded_rectangle([x - 50, y - 28, x + 50, y + 28], 28, fill=A(c, a))
    kx = x - 22 + 44 * on
    fr.d.ellipse([kx - 22, y - 22, kx + 22, y + 22], fill=A(WHITE, a))

def bubble(fr, x0, y0, x1, y1, a, mine=False, col=None):
    fr.rrect([x0, y0, x1, y1], col or ((30, 90, 60) if mine else (40, 46, 60)), a, r=22)

def callicon(fr, x, y, s, a, col=GREEN):
    fr.d.ellipse([x - 40*s, y - 40*s, x + 40*s, y + 40*s], fill=A(col, a))
    fr.d.rounded_rectangle([x - 18*s, y - 22*s, x + 18*s, y + 22*s], int(8*s), outline=A(WHITE, a), width=int(6*s))

def bell(fr, x, y, s, a, col=GOLD):
    d = fr.d
    d.pieslice([x - 30*s, y - 34*s, x + 30*s, y + 26*s], 180, 360, fill=A(col, a))
    d.rectangle([x - 30*s, y - 4*s, x + 30*s, y + 20*s], fill=A(col, a))
    d.rounded_rectangle([x - 40*s, y + 16*s, x + 40*s, y + 28*s], int(6*s), fill=A(col, a))
    d.ellipse([x - 9*s, y + 28*s, x + 9*s, y + 44*s], fill=A(col, a))

def finger(fr, x, y, s, a, col=GREEN):
    for k in range(4):
        r = (14 + 12 * k) * s
        fr.d.arc([x - r, y - r * 1.2, x + r, y + r * 1.2], 200, 340 if k % 2 else 520, fill=A(col, a), width=int(5*s))

TT = 1.8   # opening cover: 2-3 HUGE words, visible from frame 1 (this frame is the Instagram/Shorts cover)
COVER = ("BANK APP", "TRAP?", "DON'T SHARE YOUR SCREEN!")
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

def s0(fr, t):
    C = CUES[0]
    fr.glitch("CHAPTER 9 // BANKING APP", 250, 44, ACC, 1, t, 0.4)
    cover(fr, t)
    fade = 1 - clamp((t - C[1] - 2.2) / 0.3)
    a = fade * ease((t - TT) / 0.3)
    if a > 0:
        fr.rrect([60, 300, 1020, 550], (18, 22, 32), a, r=26, outline=(60, 75, 110), width=3)
        fr.d.ellipse([80, 314, 140, 374], fill=A((59, 130, 246), a)); fr.text("?", 344, 36, WHITE, BOLD, a, x=110)
        fr.text("Caller: \"Bank Support\"", 344, 36, WHITE, BOLD, a, x=160, anchor="lm")
        callicon(fr, 960, 344, 0.62 + 0.03 * math.sin(t * 12), a)
        bubble(fr, 80, 392, 1000, 530, a)
        fr.text("\"Install this app and share your", 430, 40, WHITE, BOLD, a, x=104, anchor="lm")
        fr.text("screen, so I can fix your account.\"", 490, 40, WHITE, BOLD, a, x=104, anchor="lm")
    if t > C[1]:
        p, dy = pop(t, C[1] + 0.05)
        fr.rrect([60, 300 + dy, 1020, 550 + dy], (200, 20, 40), p * fade, r=26, outline=WHITE, width=6)
        fr.text("NEVER SHARE", 382 + dy, 84, WHITE, BOLD, p * fade)
        fr.text("YOUR SCREEN", 476 + dy, 84, WHITE, BOLD, p * fade)
    if fade < 1:
        p2, d2 = pop(t, C[1] + 2.5)
        fr.glow("YOUR SAVINGS AT RISK", 420 + d2, 72, RED, p2, blur=14)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "WHAT HE SEES", RED, y=270)
    f1 = 1 - clamp((t - C[1] + 0.1) / 0.3)
    if f1 > 0:
        pp, dp = pop(t, C[0] + 0.2)
        a = pp * f1
        phone(fr, 330, 445 + dp, 470, 190, a, GOLD)
        fr.text("My Bank", 380 + dp, 30, MUTED, SEMI, a, x=330)
        pb, db = pop(t, C[0] + 1.4)
        fr.text("Balance: SAR 8,450", 430 + dp, 40, WHITE, BOLD, pb * f1, x=330)
        po, do = pop(t, C[0] + 2.4)
        fr.rrect([200, 470 + dp, 460, 520 + dp], (236, 240, 246), po * f1, r=12)
        fr.text("Code: 739 204", 495 + dp, 30, (20, 24, 40), MONO, po * f1, x=330)
        ph, dh = pop(t, C[0] + 0.8)
        hacker(fr, 800, 390 + dh, ph * f1, t, 0.32)
        fr.text("sees it ALL", 505 + dh, 38, RED, BOLD, ph * f1, x=800)
    if t > C[1]:
        pt, dt = pop(t, C[1] + 0.05)
        fr.rrect([60, 230, 1020, 560], BG, pt, r=20)
        callicon(fr, 190, 400 + dt, 1.3, pt, RED)
        fr.d.line([(140, 450 + dt), (240, 350 + dt)], fill=A(WHITE, pt), width=10)
        fr.text("HANG UP", 345 + dt, 62, RED, BOLD, pt, x=320, anchor="lm")
        pc, dc = pop(t, C[1] + 1.0)
        fr.rrect([300, 400 + dc, 1000, 530 + dc], (30, 40, 70), pc, r=20, outline=GOLD, width=4)
        fr.rrect([330, 425 + dc, 420, 485 + dc], GOLD, pc, r=8)
        fr.text("Call the number", 438 + dc, 40, WHITE, BOLD, pc, x=445, anchor="lm")
        fr.text("on YOUR card", 492 + dc, 40, GOLD, BOLD, pc, x=445, anchor="lm")

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "RULES 2 + 3", GREEN, y=270)
    pa, da = pop(t, C[0] + 1.6)
    check(fr, 130, 365 + da, 26, pa)
    fr.text("App Store / Google Play only", 365 + da, 44, WHITE, BOLD, pa, x=180, anchor="lm")
    pb, db = pop(t, C[0] + 3.6)
    xmark(fr, 130, 430 + db, 20, pb, RED, 10)
    fr.text("Never from a link in a chat", 430 + db, 44, WHITE, BOLD, pb, x=180, anchor="lm")
    pc, dc = pop(t, C[1] + 0.3)
    if pc > 0:
        fr.rrect([60, 320, 1020, 555], BG, pc, r=20)
        fr.rrect([90, 360 + dc, 990, 530 + dc], CARD, pc, r=24, outline=GREEN, width=4)
        finger(fr, 190, 445 + dc, 1.6, pc)
        fr.text("App lock", 405 + dc, 38, MUTED, SEMI, pc, x=290, anchor="lm")
        fr.text("Face / fingerprint", 470 + dc, 46, WHITE, BOLD, pc, x=290, anchor="lm")
        toggle(fr, 900, 445 + dc, ease((t - C[1] - 2.2) / 0.4), pc)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "RULE 4", GOLD, y=270)
    f1 = 1 - clamp((t - C[1] + 0.1) / 0.3)
    pn, dn = pop(t, C[0] + 1.0)
    a = pn * f1
    if a > 0:
        fr.rrect([70, 330 + dn, 1010, 450 + dn], (236, 240, 246), a, r=26)
        bell(fr, 135, 380 + dn, 0.9, a, (217, 119, 6))
        fr.text("Payment: SAR 250, online store", 366 + dn, 36, (20, 24, 40), BOLD, a, x=190, anchor="lm")
        fr.text("Not you? Call your bank now.", 418 + dn, 32, (90, 100, 120), SEMI, a, x=190, anchor="lm")
        pt, dt = pop(t, C[0] + 2.6)
        fr.text("Transaction alerts", 505 + dt, 44, WHITE, BOLD, pt * f1, x=110, anchor="lm")
        toggle(fr, 900, 505 + dt, ease((t - C[0] - 3.0) / 0.4), pt * f1)
    if t > C[1]:
        p, dy = pop(t, C[1] + 0.05)
        fr.rrect([110, 330 + dy, 970, 530 + dy], (40, 30, 8), p, r=30, outline=GOLD, width=5)
        fr.text("SHARED PHONE?", 395 + dy, 58, GOLD, BOLD, p)
        fr.text("Always LOG OUT", 475 + dy, 58, WHITE, BOLD, p)

def s4(fr, t):
    C = CUES[4]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 9.7 + 0.1 * ease((t - C[0] - 1.6) / 1.0)
        col = GOLD if sc < 9.75 else GREEN
        lab = "9.7/10" if sc < 9.75 else "9.8/10"
        fr.glow(lab, 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((45, 45, 70), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + max(24, 66 * on), 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (10, 24, 36), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 10", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("The padlock:", 385 + dy3, 56, WHITE, BOLD, p3)
        fr.text("does it mean SAFE?", 460 + dy3, 56, GOLD, BOLD, p3)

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
