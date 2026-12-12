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


CAP = [
    ["Most spying doesn't need a hacker. You said YES.", "Wait, what? When?", "Every time you tapped ALLOW. 3 checks!"],
    ["Check 1: Settings > Privacy. Camera, mic, location.", "Why does my FLASHLIGHT want my mic?!", "It doesn't need it. Switch it OFF."],
    ["Check 2: location only WHILE USING the app.", "Maps while I drive, not all day!"],
    ["Check 3: DELETE apps you don't use.", "40 apps... I use 10!"],
    ["Only install from the App Store or Google Play.", "Next time: does it REALLY need this?"],
    ["My security: 9.5 to 9.6 out of 10!", "Next: why the update button protects you.", "Follow CyRukh!"],
]
EXPR = {(0, 1): "worry", (1, 1): "worry", (3, 1): "worry"}

def toggle(fr, x, y, on, a, col=GREEN):
    c = tuple(int(70 + (cc - 70) * on) for cc in col)
    fr.d.rounded_rectangle([x - 50, y - 28, x + 50, y + 28], 28, fill=A(c, a))
    kx = x - 22 + 44 * on
    fr.d.ellipse([kx - 22, y - 22, kx + 22, y + 22], fill=A(WHITE, a))

def glyph(fr, kind, x, y, s, a, col=WHITE):
    d = fr.d
    if kind == "cam":
        d.rounded_rectangle([x - 26*s, y - 16*s, x + 14*s, y + 16*s], int(6*s), fill=A(col, a))
        d.polygon([(x + 14*s, y), (x + 30*s, y - 13*s), (x + 30*s, y + 13*s)], fill=A(col, a))
    elif kind == "mic":
        d.rounded_rectangle([x - 10*s, y - 26*s, x + 10*s, y + 6*s], int(10*s), fill=A(col, a))
        d.arc([x - 18*s, y - 14*s, x + 18*s, y + 16*s], 0, 180, fill=A(col, a), width=int(5*s))
        d.line([(x, y + 16*s), (x, y + 26*s)], fill=A(col, a), width=int(5*s))
    elif kind == "pin":
        d.ellipse([x - 18*s, y - 28*s, x + 18*s, y + 8*s], fill=A(col, a))
        d.polygon([(x - 15*s, y - 4*s), (x + 15*s, y - 4*s), (x, y + 26*s)], fill=A(col, a))
        d.ellipse([x - 7*s, y - 17*s, x + 7*s, y - 3*s], fill=A(BG, a))
    elif kind == "torch":
        d.polygon([(x - 20*s, y - 26*s), (x + 20*s, y - 26*s), (x + 10*s, y - 6*s), (x - 10*s, y - 6*s)], fill=A(col, a))
        d.rounded_rectangle([x - 10*s, y - 6*s, x + 10*s, y + 28*s], int(4*s), fill=A(col, a))

def row(fr, y, a, kind, name, edge=None, kcol=ACC):
    fr.rrect([70, y - 40, 1010, y + 40], CARD, a, r=22, outline=edge or (60, 75, 110), width=4)
    glyph(fr, kind, 130, y, 1.0, a, kcol)
    fr.text(name, y, 42, WHITE, BOLD, a, x=185, anchor="lm")

def s0(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 7 // APP PERMISSIONS", ACC, y=250, size=40)
    fade = 1 - clamp((t - C[2] - 1.6) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 0.2)
        a = p * fade
        fr.rrect([120, 305 + dy, 960, 495 + dy], (236, 240, 246), a, r=30)
        glyph(fr, "torch", 200, 360 + dy, 1.1, a, (30, 40, 60))
        fr.text("\"Flashlight\" wants to", 340 + dy, 40, (20, 24, 40), BOLD, a, x=250, anchor="lm")
        fr.text("use your microphone", 385 + dy, 40, (20, 24, 40), BOLD, a, x=250, anchor="lm")
        tap = t > C[2] + 0.9
        fr.rrect([160, 420 + dy, 520, 478 + dy], (210, 216, 228), a, r=20)
        fr.text("Don't Allow", 449 + dy, 38, (60, 70, 90), SEMI, a, x=340)
        fr.rrect([560, 420 + dy, 920, 478 + dy], GREEN if tap else (40, 120, 255), a, r=20)
        fr.text("Allow", 449 + dy, 40, WHITE, BOLD, a, x=740)
        if C[2] + 0.5 < t:
            fx = 740 + 60 * (1 - ease((t - C[2] - 0.5) / 0.4)); fy = 470 + dy + 40 * (1 - ease((t - C[2] - 0.5) / 0.4))
            fr.d.ellipse([fx - 22, fy - 22, fx + 22, fy + 22], fill=A((255, 255, 255), a * 0.75), outline=A(GOLD, a), width=4)
        if t > C[0] + 2.6:
            px, _ = pop(t, C[0] + 2.6)
            fr.glitch("YOU SAID YES", 530 + dy, 48, RED, px * fade, t, 0.5)
    p3, dy3 = pop(t, C[2] + 1.8)
    if p3 > 0:
        fr.glow("3 CHECKS", 380 + dy3, 110, WHITE, p3, blur=18)
        for j in range(3):
            x = 360 + j * 180; last = j == 2
            col = GOLD if last else ACC
            pul = 1 + (0.12 * math.sin(t * 8) if last and t > C[2] + 2.6 else 0)
            r = 40 * pul
            fr.d.ellipse([x - r, 500 - r, x + r, 500 + r], fill=A((10, 30, 20), p3), outline=A(col, p3), width=5)
            fr.text(str(j + 1), 500, 46, col, BOLD, p3, x=x)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "CHECK 1: SETTINGS > PRIVACY", ACC, y=285)
    f1 = 1 - clamp((t - C[1]) / 0.3)
    if f1 > 0:
        for j, (k, nm, at) in enumerate([("cam", "Camera", 2.6), ("mic", "Microphone", 3.4), ("pin", "Location", 4.4)]):
            p, d = pop(t, C[0] + at)
            row(fr, 370 + 88 * j + d, p * f1, k, nm)
            if p * f1 > 0: fr.text(">", 370 + 88 * j + d, 44, MUTED, BOLD, p * f1, x=970, anchor="rm")
    if t > C[1]:
        p, d = pop(t, C[1] + 0.1)
        off = ease((t - C[2] - 1.6) / 0.4)
        edge = RED if off < 0.5 else GREEN
        fr.rrect([70, 340 + d, 1010, 440 + d], CARD, p, r=22, outline=edge, width=5)
        glyph(fr, "torch", 130, 390 + d, 1.0, p, GOLD)
        fr.text("Flashlight", 372 + d, 42, WHITE, BOLD, p, x=185, anchor="lm")
        glyph(fr, "mic", 200, 418 + d, 0.6, p, MUTED)
        fr.text("Microphone", 420 + d, 30, MUTED, SEMI, p, x=230, anchor="lm")
        toggle(fr, 920, 390 + d, 1 - off, p, GREEN)
        if off < 0.5:
            pw, dw = pop(t, C[1] + 1.2)
            fr.rrect([360, 470 + dw, 720, 540 + dw], (40, 12, 30), pw, r=30, outline=RED, width=4)
            fr.text("WHY?!", 505 + dw, 46, RED, BOLD, pw)
        else:
            pg, dg = pop(t, C[2] + 2.0)
            fr.rrect([300, 470 + dg, 780, 540 + dg], (10, 40, 26), pg, r=30, outline=GREEN, width=4)
            fr.text("not needed = OFF", 505 + dg, 42, GREEN, BOLD, pg)

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "CHECK 2: LOCATION", ACC, y=275)
    opts = [("Never", None), ("Ask every time", None), ("While using the app", GREEN), ("Always", RED)]
    for j, (nm, mark) in enumerate(opts):
        p, d = pop(t, C[0] + 2.0 + 0.35 * j)
        y = 345 + 62 * j + d
        sel = mark == GREEN and t > C[0] + 3.4
        bad = mark == RED and t > C[0] + 5.4
        fr.rrect([150, y - 28, 930, y + 28], (16, 32, 24) if sel else CARD, p, r=16, outline=GREEN if sel else (RED if bad else (60, 75, 110)), width=4)
        fr.d.ellipse([175, y - 15, 205, y + 15], outline=A(WHITE, p), width=4)
        if sel: fr.d.ellipse([182, y - 8, 198, y + 8], fill=A(GREEN, p))
        fr.text(nm, y, 36, WHITE if not bad else MUTED, BOLD, p, x=230, anchor="lm")
        if sel: check(fr, 890, y, 20, p)
        if bad:
            pb, _ = pop(t, C[0] + 5.4)
            xmark(fr, 890, y, 14, pb, RED, 8)
    glyph(fr, "pin", 90, 440, 1.2, pop(t, C[0] + 1.0)[0], ACC)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "CHECK 3: DELETE UNUSED APPS", GOLD, y=285)
    cols = [(239, 68, 68), (59, 130, 246), (16, 185, 129), (245, 158, 11), (168, 85, 247), (236, 72, 153), (20, 184, 166), (99, 102, 241), (132, 204, 22), (251, 113, 133)]
    unused = {1, 3, 4, 6, 8, 9}
    for j in range(10):
        p, d = pop(t, C[0] + 1.6 + 0.08 * j)
        x = 140 + (j % 5) * 200; y = 360 + (j // 5) * 88 + d
        gone = j in unused and t > C[0] + 4.2
        u = ease((t - C[0] - 4.2 - 0.12 * (j % 5)) / 0.35) if gone else 0
        a = p * (1 - u)
        if a <= 0.01: continue
        s = 1 - 0.4 * u
        fr.d.rounded_rectangle([x - 36*s, y - 36*s, x + 36*s, y + 36*s], int(16*s), fill=A(cols[j] if not (j in unused and t > C[0] + 3.0) else (80, 86, 100), a))
        if j in unused and t > C[0] + 3.0 and not gone:
            fr.text("zz", y, 30, WHITE, BOLD, a, x=x)
    if t > C[1]:
        pc, dc = pop(t, C[1] + 0.1)
        fr.rrect([250, 500 + dc, 830, 556 + dc], (40, 30, 8), pc, r=28, outline=GOLD, width=4)
        fr.text("40 apps, 10 used", 528 + dc, 40, GOLD, BOLD, pc)
    elif t > C[0] + 5.2:
        pb, db = pop(t, C[0] + 5.2)
        fr.rrect([150, 500 + db, 930, 556 + db], (40, 12, 30), pb, r=28, outline=RED, width=3)
        fr.text("old apps can still hold permissions", 528 + db, 34, RED, BOLD, pb)

def s4(fr, t):
    C = CUES[4]
    header(fr, t, "INSTALL SAFELY", GREEN, y=272)
    pa, da = pop(t, C[0] + 1.8)
    check(fr, 130, 350 + da, 26, pa)
    fr.text("App Store / Google Play", 350 + da, 44, WHITE, BOLD, pa, x=180, anchor="lm")
    pb, db = pop(t, C[0] + 4.4)
    xmark(fr, 130, 415 + db, 20, pb, RED, 10)
    fr.text("links in chats, random files", 415 + db, 44, MUTED, BOLD, pb, x=180, anchor="lm")
    pq, dq = pop(t, C[1] + 1.4)
    if pq > 0:
        pul = 1 + 0.03 * math.sin(t * 6)
        fr.rrect([130, 460 + dq, 950, 540 + dq], (40, 30, 8), pq, r=40, outline=GOLD, width=5)
        fr.text("Does it REALLY need this?", 500 + dq, int(46 * pul), GOLD, BOLD, pq)

def s5(fr, t):
    C = CUES[5]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 9.5 + 0.1 * ease((t - C[0] - 2.0) / 1.0)
        col = GOLD if sc < 9.55 else GREEN
        lab = "9.5/10" if sc < 9.55 else "9.6/10"
        fr.glow(lab, 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((45, 45, 70), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + max(24, 66 * on), 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (10, 30, 20), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 8", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("That annoying update button:", 385 + dy3, 50, WHITE, BOLD, p3)
        fr.text("why it protects you", 460 + dy3, 56, GOLD, BOLD, p3)

SCENES = list(zip([s0, s1, s2, s3, s4, s5], DURS))
REDMAP = {}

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
