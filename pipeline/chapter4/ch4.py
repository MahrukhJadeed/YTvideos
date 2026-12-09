import os, sys
os.environ.setdefault("VID_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

SPK = T["speakers"]
SX, SY, SS = 290, 1060, 1.0        # Sara neck point
MX, MY, MS = 800, 990, 0.92         # CyRukh body centre
# short on-screen captions (spoken text is longer); one per line
CAP = [
    ["3 rules that stop a thief, even WITH your password.", "Wait. That's possible?", "Yes: a 2nd lock. Rule 3 saves the most people."],
    ["2FA: your password + a code from your phone.", "Only your password? The thief is STUCK.", "Like a door with two keys!"],
    ["Rule 1: turn it ON. Email, bank, social first.", "Settings > Security > 2-Step Verification"],
    ["Rule 2: an authenticator APP beats SMS codes.", "SMS codes can be stolen. App codes stay on your phone.", "But SMS is better than nothing?", "Much better! Upgrade when you can."],
    ["'My bank' called and asked for my code...", "Rule 3: NEVER share the code. Not even with bank staff.", "Real banks don't ask. Hang up, call your card's number."],
    ["My security: 7 to 8 out of 10!", "Next: spot a fake message BEFORE you tap.", "Follow CyRukh!"],
]
EXPR = {(0, 1): "worry", (3, 2): "worry", (4, 0): "worry"}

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
def otp_phone(fr, cx, cy, a, code="482 913", label="CODE", col=None):
    col = col or ACC
    phone(fr, cx, cy, 200, 220, a, col)
    fr.text(label, cy - 55, 26, MUTED, MONO, a, x=cx)
    fr.text(code, cy, 42, WHITE, MONO, a, x=cx)
    fr.d.rounded_rectangle([cx - 50, cy + 55, cx + 50, cy + 66], 6, fill=A(col, a))

def toggle(fr, x, y, on, a):
    col = GREEN if on > 0.5 else (70, 80, 95)
    fr.d.rounded_rectangle([x - 50, y - 26, x + 50, y + 26], 26, fill=A(col, a))
    kx = x - 24 + 48 * on
    fr.d.ellipse([kx - 21, y - 21, kx + 21, y + 21], fill=A(WHITE, a))

def s0(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 4 // 2FA", ACC, y=250, size=40)
    fade = 1 - clamp((t - C[2]) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 0.2)
        fr.rrect([90, 330 + dy, 520, 410 + dy], (20, 26, 36), p * fade, r=20, outline=GOLD, width=4)
        key(fr, 150, 370 + dy, 0.42, p * fade)
        fr.text("Sunshine#99", 370 + dy, 40, WHITE, MONO, p * fade, x=345)
        p2, dy2 = pop(t, C[0] + 1.4)
        fr.d.line([(530, 370 + dy), (640, 440 + dy2)], fill=A(GOLD, p2 * fade), width=6)
        fr.d.ellipse([650, 360 + dy2, 830, 540 + dy2], fill=A((40, 14, 24), p2 * fade), outline=A(RED, p2 * fade), width=6)
        lock(fr, 740, 455 + dy2, 1.0, p2 * fade, 1.0, ACC)
        pb, dyb = pop(t, C[0] + 2.4)
        fr.glitch("BLOCKED", 500 + dyb, 56, RED, pb * fade, t, 0.8, x=300)
    p3, dy3 = pop(t, C[2])
    if p3 > 0:
        fr.glow("3 RULES", 380 + dy3, 110, WHITE, p3, blur=18)
        for j in range(3):
            x = 360 + j * 180; last = j == 2
            col = GOLD if last else ACC
            pul = 1 + (0.12 * math.sin(t * 8) if last and t > C[2] + 1.6 else 0)
            r = 40 * pul
            fr.d.ellipse([x - r, 500 - r, x + r, 500 + r], fill=A((40, 16, 22), p3), outline=A(col, p3), width=5)
            fr.text(str(j + 1), 500, 46, col, BOLD, p3, x=x)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "2FA = TWO LOCKS", ACC, y=275)
    for j, (lab, col) in enumerate([("1  PASSWORD", GOLD), ("2  YOUR PHONE", ACC)]):
        pj, dj = pop(t, C[0] + 1.6 + j * 1.6)
        x = 290 + j * 500; y = 450 + dj
        fr.rrect([x - 220, y - 95, x + 220, y + 95], CARD, pj, r=24, outline=col, width=4)
        if j == 0: key(fr, x - 150, y - 10, 0.6, pj)
        else:
            phone(fr, x - 150, y - 5, 80, 140, pj, col)
            fr.text("913", y - 5, 26, WHITE, MONO, pj, x=x - 150)
        fr.text(lab, y - 10, 38, col, BOLD, pj, x=x + 40)
        if j == 0: check(fr, x + 170, y + 55, 22, clamp((t - C[1] - 0.6) / 0.3))
        else:
            st = clamp((t - C[1] - 1.2) / 0.3)
            xmark(fr, x + 170, y + 55, 18, st * (1 - clamp((t - C[2]) / 0.3)), RED, 9)
    pt, dt = pop(t, C[1] + 1.6)
    if t < C[2]:
        if pt > 0:
            fr.rrect([600, 410 + dt, 980, 490 + dt], (60, 10, 22), pt, r=18, outline=RED, width=5)
            fr.text("THIEF: STUCK", 450 + dt, 44, RED, BOLD, pt, x=790)
    else:
        p, d_ = pop(t, C[2])
        lock(fr, 470, 355 + d_, 0.6, p, 1.0, GOLD); lock(fr, 610, 355 + d_, 0.6, p, 1.0, ACC)

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "RULE 1: TURN IT ON", ACC)
    if t < C[1] + 0.2:
        for j, (kind, lab) in enumerate([("mail", "EMAIL"), ("bank", "BANK"), ("chat", "SOCIAL")]):
            pj, dj = pop(t, C[0] + 1.6 + j * 0.45)
            y = 375 + j * 70 + dj
            icon2(fr, kind, 300, y, 30, pj)
            fr.text(lab, y, 40, WHITE, BOLD, pj, x=360, anchor="lm")
            on = ease((t - C[0] - 2.2 - j * 0.45) / 0.3)
            toggle(fr, 740, y, on, pj)
            fr.text("ON" if on > 0.5 else "OFF", y, 32, GREEN if on > 0.5 else MUTED, MONO, pj, x=850, anchor="lm")
    else:
        p, dy = pop(t, C[1] + 0.2)
        steps = ["Settings", "Security", "2-Step Verification"]
        for j, s_ in enumerate(steps):
            pj, dj = pop(t, C[1] + 0.4 + j * 0.7)
            y = 365 + j * 75 + dj
            w = F(BOLD, 42).getlength(s_) + 60
            fr.rrect([540 - w/2, y - 32, 540 + w/2, y + 32], (40, 16, 22), pj, r=32, outline=ACC if j < 2 else GREEN, width=4)
            fr.text(s_, y, 42, WHITE if j < 2 else GREEN, BOLD, pj)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "RULE 2: USE AN APP", ACC)
    if t < C[2]:
        rows = [("SMS code", "good", GOLD, 0.55), ("Authenticator app", "BEST", GREEN, 1.0)]
        for j, (s_, lab, col, frac) in enumerate(rows):
            pj, dj = pop(t, C[0] + 0.8 + j * 0.8)
            y = 340 + j * 105 + dj
            fr.rrect([70, y, 1010, y + 90], CARD, pj, r=22, outline=col, width=4)
            fr.text(s_, y + 32, 40, WHITE, BOLD, pj, x=105, anchor="lm")
            risk = j == 0 and t > C[1] + 1.8
            fr.text("SIM swap risk" if risk else lab, y + 32, 34 if risk else 36, RED if risk else col, MONO, pj, x=975, anchor="rm")
            v = ease((t - C[0] - 1.2 - j * 0.8) / 0.8)
            fr.d.rounded_rectangle([105, y + 66, 905, y + 78], 6, fill=A((40, 30, 40), pj))
            fr.d.rounded_rectangle([105, y + 66, 105 + max(12, 800 * frac * v), y + 78], 6, fill=A(col, pj))
    else:
        p, dy = pop(t, C[2])
        fr.glow("SMS  >  NOTHING", 400 + dy, 80, GOLD, p, blur=14)
        p2, dy2 = pop(t, C[3] + 0.3)
        fr.rrect([200, 470 + dy2, 880, 550 + dy2], (12, 40, 24), p2, r=40, outline=GREEN, width=4)
        fr.text("APP  =  UPGRADE", 510 + dy2, 44, GREEN, BOLD, p2)

def s4(fr, t):
    C = CUES[4]
    header(fr, t, "RULE 3: NEVER SHARE IT", RED)
    if t < C[2]:
        p, dy = pop(t, C[0] + 0.3)
        otp_phone(fr, 250, 440 + dy, p, "482 913", "YOUR CODE", ACC)
        pc, dc = pop(t, C[0] + 1.2)
        fr.rrect([480, 350 + dc, 1000, 440 + dc], (40, 16, 22), pc, r=22, outline=GOLD, width=4)
        fr.text("Incoming call: 'Bank'", 395 + dc, 34, WHITE, SEMI, pc, x=740)
        fr.text("\"Tell me the code...\"", 480 + dc, 34, GOLD, SEMI, pc * clamp((t - C[0] - 2.0) / 0.3), x=740)
        if t > C[1]:
            px, dx_ = pop(t, C[1] + 0.3)
            xmark(fr, 740, 430, 90, px, RED, 18)
            pn, dn = pop(t, C[1] + 2.5)
            fr.rrect([480, 505 + dn, 1000, 552 + dn], (50, 12, 22), pn, r=20, outline=RED, width=3)
            fr.text("not even bank staff", 528 + dn, 32, RED, BOLD, pn, x=740)
    else:
        for j, (s_, ok) in enumerate([("Real banks don't ask", True), ("Hang up", True), ("Call the number on your card", True)]):
            pj, dj = pop(t, C[2] + 0.3 + j * 1.1)
            y = 385 + j * 62 + dj
            check(fr, 130, y, 28, pj)
            fr.text(s_, y, 42, WHITE, BOLD, pj, x=180, anchor="lm")

def s5(fr, t):
    C = CUES[5]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 7 + 1 * ease((t - C[0] - 0.9) / 1.0)
        col = GOLD if sc < 7.5 else GREEN
        fr.glow(f"{int(round(sc))}/10", 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((50, 40, 55), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + 66 * on, 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (40, 14, 24), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 5", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("Spot a FAKE message", 385 + dy3, 58, WHITE, BOLD, p3)
        fr.text("before you tap", 460 + dy3, 58, GOLD, BOLD, p3)

SCENES = list(zip([s0, s1, s2, s3, s4, s5], DURS))
REDMAP = {4: 0.3}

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
    if i == 4: red *= clamp((t - CUES[4][0]) / 0.4) * (1 - clamp((t - CUES[4][2]) / 0.4))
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
