import os, sys
os.environ.setdefault("VID_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

SPK = T["speakers"]
SX, SY, SS = 290, 1060, 1.0        # Sara neck point
MX, MY, MS = 800, 990, 0.92         # CyRukh body centre
# short on-screen captions (spoken text is longer); one per line
CAP = [
    ["My parcel is stuck! Pay 2 riyals in 1 hour?!", "STOP. Don't tap! 3 signs it's fake."],
    ["Sign 1: a RUSH. Pay now! Blocked! You won!", "They want you to panic, not think.", "It DID say: one hour only!"],
    ["Sign 2: the SENDER. Unknown number, almost-right link.", "Mine wasn't the real website!"],
    ["Sign 3: it LOOKS real. Logo, your name, same chat.", "Looking real proves NOTHING. Logos are easy to copy."],
    ["So what do I do?", "Don't tap. Open the official app or type the site yourself.", "Then report spam + delete it."],
    ["My security: 8 to 9 out of 10!", "Next: is free public Wi-Fi safe for your bank app?", "Follow CyRukh!"],
]
EXPR = {(0, 0): "worry", (1, 2): "worry", (4, 0): "worry"}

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
def msg_card(fr, x0, y0, x1, y1, a, edge=RED):
    fr.rrect([x0, y0, x1, y1], (26, 14, 40), a, r=24, outline=edge, width=4)

def s0(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 5 // FAKE MESSAGES", ACC, y=250, size=40)
    fade = 1 - clamp((t - C[1] - 2.2) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 0.2)
        a = p * fade
        msg_card(fr, 80, 315 + dy, 1000, 555 + dy, a, GOLD)
        fr.text("SMS  From: +1 555 0142", 350 + dy, 30, MUTED, MONO, a, x=115, anchor="lm")
        fr.text("PARCEL HELD! Pay 2 SAR", 405 + dy, 44, WHITE, BOLD, a, x=115, anchor="lm")
        fr.text("within 1 HOUR or it's returned:", 458 + dy, 36, WHITE, SEMI, a, x=115, anchor="lm")
        fr.text("parcel-pay-now.example", 512 + dy, 36, CYAN, MONO, a, x=115, anchor="lm")
        fr.d.line([(115, 534 + dy), (115 + F(MONO, 36).getlength("parcel-pay-now.example"), 534 + dy)], fill=A(CYAN, a), width=3)
        if t > C[1]:
            px, _ = pop(t, C[1] + 0.2)
            xmark(fr, 870, 470 + dy, 60, px * fade, RED, 16)
            fr.glitch("DON'T TAP", 395 + dy, 46, RED, px * fade, t, 0.6, x=830)
    p3, dy3 = pop(t, C[1] + 2.6)
    if p3 > 0:
        fr.glow("3 SIGNS", 380 + dy3, 110, WHITE, p3, blur=18)
        for j in range(3):
            x = 360 + j * 180; last = j == 2
            col = GOLD if last else ACC
            pul = 1 + (0.12 * math.sin(t * 8) if last and t > C[1] + 3.6 else 0)
            r = 40 * pul
            fr.d.ellipse([x - r, 500 - r, x + r, 500 + r], fill=A((30, 10, 40), p3), outline=A(col, p3), width=5)
            fr.text(str(j + 1), 500, 46, col, BOLD, p3, x=x)

def chip(fr, s_, x, y, col, a, size=38):
    w = F(BOLD, size).getlength(s_) + 50
    fr.rrect([x - w/2, y - 30, x + w/2, y + 30], (40, 12, 30), a, r=30, outline=col, width=4)
    fr.text(s_, y, size, col, BOLD, a, x=x)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "SIGN 1: A RUSH", ACC, y=285)
    for j, (s_, col, at) in enumerate([("PAY NOW!", RED, 1.6), ("ACCOUNT BLOCKED!", GOLD, 2.6), ("YOU WON!", ACC, 4.0)]):
        pj, dj = pop(t, C[0] + at)
        chip(fr, s_, 290, 385 + j * 72 + dj, col, pj)
    pt, dt = pop(t, C[0] + 1.0)
    rem = max(0, 3599 - int(max(0, t - C[0] - 1.0) * 37))
    flash = 1.0 if t < C[2] else (0.55 + 0.45 * math.sin(t * 14))
    fr.rrect([590, 370 + dt, 1000, 530 + dt], (40, 12, 30), pt, r=24, outline=RED, width=5)
    fr.text("TIME LEFT", 405 + dt, 30, MUTED, MONO, pt, x=795)
    fr.text(f"00:{rem // 60:02d}:{rem % 60:02d}", 470 + dt, 64, RED, MONO, pt * flash, x=795)
    if t > C[1]:
        pp, dp = pop(t, C[1] + 0.2)
        fr.rrect([590, 540 + dp, 1000, 590 + dp], (20, 30, 40), pp, r=24, outline=ACC, width=3)
        fr.text("panic = no thinking", 565 + dp, 30, WHITE, SEMI, pp, x=795)

def row(fr, y, a, left, right, rcol, mono=True):
    fr.rrect([70, y - 45, 1010, y + 45], CARD, a, r=22, outline=rcol, width=4)
    fr.text(left, y, 38 if mono else 40, WHITE, MONO if mono else BOLD, a, x=105, anchor="lm")
    fr.text(right, y, 32, rcol, BOLD, a, x=980, anchor="rm")

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "SIGN 2: THE SENDER", ACC, y=285)
    p1, d1 = pop(t, C[0] + 1.8)
    row(fr, 390 + d1, p1, "+1 555 0142", "UNKNOWN", RED)
    p2, d2 = pop(t, C[0] + 3.4)
    row(fr, 495 + d2, p2, "parcel-pay-now.example", "", GOLD)
    if t > C[1]:
        px, _ = pop(t, C[1] + 0.6)
        fr.rrect([70, 555, 1010, 605], (50, 12, 22), px, r=24, outline=RED, width=3)
        fr.text("NOT the company's real website", 580, 34, RED, BOLD, px)

def logo(fr, cx, cy, r, a):
    fr.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(GOLD, a))
    k = r * 0.5
    fr.d.rectangle([cx - k, cy - k * 0.7, cx + k, cy + k * 0.8], fill=A((120, 72, 20), a))
    fr.d.line([(cx - k, cy - k * 0.1), (cx + k, cy - k * 0.1)], fill=A(GOLD, a), width=4)
    fr.d.line([(cx, cy - k * 0.7), (cx, cy + k * 0.8)], fill=A(GOLD, a), width=4)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "SIGN 3: IT LOOKS REAL", GOLD, y=285)
    fade = 1 - clamp((t - C[1]) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 2.6)
        a = p * fade
        msg_card(fr, 80, 345 + dy, 1000, 545 + dy, a, GREEN)
        logo(fr, 170, 420 + dy, 50, a)
        pn, _ = pop(t, C[0] + 3.4)
        fr.text("Dear Sara,", 400 + dy, 44, WHITE, BOLD, a * pn, x=250, anchor="lm")
        fr.text("your parcel is waiting...", 455 + dy, 36, MUTED, SEMI, a, x=250, anchor="lm")
        pc, _ = pop(t, C[0] + 5.2)
        fr.rrect([250, 488 + dy, 760, 532 + dy], (14, 40, 28), a * pc, r=22, outline=GREEN, width=3)
        fr.text("same chat as real texts", 510 + dy, 30, GREEN, SEMI, a * pc, x=505)
    p2, d2 = pop(t, C[1])
    if p2 > 0:
        fr.glow("LOOKS REAL", 385 + d2, 96, WHITE, p2, blur=14)
        pp, dp = pop(t, C[1] + 1.0)
        fr.glow("proves NOTHING", 495 + dp, 82, RED, pp, blur=16)

def s4(fr, t):
    C = CUES[4]
    header(fr, t, "DO THIS INSTEAD", GREEN, y=285)
    items = [("Don't tap the link", False, C[1] + 0.2), ("Open the official app", True, C[1] + 1.6),
             ("Or type the website yourself", True, C[1] + 3.0), ("Report as spam + delete", True, C[2] + 0.2)]
    for j, (s_, ok, at) in enumerate(items):
        pj, dj = pop(t, at)
        y = 352 + j * 56 + dj
        if ok: check(fr, 130, y, 26, pj)
        else:
            fr.d.ellipse([104, y - 26, 156, y + 26], fill=A(RED, pj)); xmark(fr, 130, y, 12, pj, BG, 7)
        fr.text(s_, y, 42, WHITE, BOLD, pj, x=180, anchor="lm")

def s5(fr, t):
    C = CUES[5]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 8 + 1 * ease((t - C[0] - 0.9) / 1.0)
        col = GOLD if sc < 8.5 else GREEN
        fr.glow(f"{int(round(sc))}/10", 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((50, 40, 55), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + 66 * on, 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (30, 10, 40), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 6", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("Free public Wi-Fi:", 385 + dy3, 58, WHITE, BOLD, p3)
        fr.text("safe for your bank app?", 460 + dy3, 56, GOLD, BOLD, p3)

SCENES = list(zip([s0, s1, s2, s3, s4, s5], DURS))
REDMAP = {0: 0.3}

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
    if i == 0: red *= 1 - clamp((t - CUES[0][1]) / 0.4)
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
