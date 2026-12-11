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
    ["Free airport Wi-Fi! Check my bank app?", "WAIT! 3 rules. The last one most people skip."],
    ["Rule 1: FAKE hotspots. Anyone can use any name.", "A fake one can SEE or REDIRECT your data.", "There are TWO with the same name!"],
    ["Rule 2: no banking or passwords. Use mobile data.", "Wi-Fi OFF, mobile data ON, then the bank app."],
    ["Rule 3: turn OFF auto-join. Forget the network.", "Or your phone reconnects by itself, even to a fake!"],
    ["What if I really need Wi-Fi?", "Ask staff the exact name. Check padlock + real address."],
    ["My security: 9 to 9.5 out of 10!", "Next: which apps can see your camera, mic, location?", "Follow CyRukh!"],
]
EXPR = {(0, 0): "smile", (1, 2): "worry", (4, 0): "worry"}

def wifi(fr, cx, cy, s, a, col=ACC, bars=3):
    d = fr.d
    for k in range(bars):
        r = (22 + 20 * k) * s
        d.arc([cx - r, cy - r, cx + r, cy + r], 225, 315, fill=A(col, a), width=int(9 * s))
    d.ellipse([cx - 7*s, cy - 7*s, cx + 7*s, cy + 7*s], fill=A(col, a))

def padlock(fr, cx, cy, s, a, col=GREEN):
    d = fr.d
    d.arc([cx - 14*s, cy - 30*s, cx + 14*s, cy + 2*s], 180, 360, fill=A(col, a), width=int(6*s))
    d.line([(cx - 14*s, cy - 14*s), (cx - 14*s, cy)], fill=A(col, a), width=int(6*s))
    d.line([(cx + 14*s, cy - 14*s), (cx + 14*s, cy)], fill=A(col, a), width=int(6*s))
    d.rounded_rectangle([cx - 22*s, cy - 4*s, cx + 22*s, cy + 26*s], int(5*s), fill=A(col, a))

def toggle(fr, x, y, on, a, col=GREEN):
    """on: 0..1"""
    c = tuple(int(70 + (cc - 70) * on) for cc in col)
    fr.d.rounded_rectangle([x - 50, y - 28, x + 50, y + 28], 28, fill=A(c, a))
    kx = x - 22 + 44 * on
    fr.d.ellipse([kx - 22, y - 22, kx + 22, y + 22], fill=A(WHITE, a))

def netrow(fr, y, a, name, right, rcol, edge=None):
    fr.rrect([70, y - 40, 1010, y + 40], CARD, a, r=22, outline=edge or (60, 75, 110), width=4)
    wifi(fr, 130, y + 16, 0.9, a, ACC)
    fr.text(name, y, 40, WHITE, BOLD, a, x=185, anchor="lm")
    if right: fr.text(right, y, 32, rcol, BOLD, a, x=980, anchor="rm")

def s0(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 6 // PUBLIC WI-FI", ACC, y=250, size=40)
    fade = 1 - clamp((t - C[1] - 2.0) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 0.3)
        a = p * fade
        fr.rrect([80, 315 + dy, 1000, 540 + dy], (10, 16, 40), a, r=24, outline=ACC, width=4)
        fr.text("Wi-Fi networks", 352 + dy, 32, MUTED, MONO, a, x=115, anchor="lm")
        wifi(fr, 145, 455 + dy, 1.0, a, ACC)
        fr.text("Free Airport WiFi", 405 + dy, 48, WHITE, BOLD, a, x=210, anchor="lm")
        fr.text("open, no password", 458 + dy, 32, GOLD, SEMI, a, x=210, anchor="lm")
        pb, _ = pop(t, C[0] + 2.6)
        icon(fr, "bank", 900, 430 + dy, 58, a * pb)
        if t > C[1]:
            px, _ = pop(t, C[1] + 0.1)
            fr.glitch("WAIT!", 505 + dy, 50, RED, px * fade, t, 0.6, x=880)
    p3, dy3 = pop(t, C[1] + 2.3)
    if p3 > 0:
        fr.glow("3 RULES", 380 + dy3, 110, WHITE, p3, blur=18)
        for j in range(3):
            x = 360 + j * 180; last = j == 2
            col = GOLD if last else ACC
            pul = 1 + (0.12 * math.sin(t * 8) if last and t > C[1] + 3.3 else 0)
            r = 40 * pul
            fr.d.ellipse([x - r, 500 - r, x + r, 500 + r], fill=A((14, 18, 50), p3), outline=A(col, p3), width=5)
            fr.text(str(j + 1), 500, 46, col, BOLD, p3, x=x)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "RULE 1: FAKE HOTSPOTS", ACC, y=285)
    p1, d1 = pop(t, C[0] + 3.0)
    two = t > C[2]
    pul = 0.6 + 0.4 * math.sin(t * 9) if two else 1
    netrow(fr, 365 + d1, p1, "Free Airport WiFi", "REAL?" if two else "", GOLD, edge=GOLD if two else None)
    p2, d2 = pop(t, C[1] + 0.2)
    netrow(fr, 455 + d2, p2, "Free Airport WiFi", "FAKE?" if two else "", RED, edge=RED if two else None)
    if t > C[1] + 1.4 and not two:
        pp, dp = pop(t, C[1] + 1.4)
        fr.rrect([200, 500 + dp, 880, 548 + dp], (40, 12, 30), pp, r=26, outline=RED, width=3)
        fr.text("they can SEE or REDIRECT your data", 524 + dp, 32, RED, BOLD, pp)
    if two:
        ps, dsy = pop(t, C[2] + 0.1)
        fr.rrect([300, 500 + dsy, 780, 548 + dsy], (40, 12, 30), ps * pul, r=26, outline=RED, width=3)
        fr.text("SAME NAME!", 524 + dsy, 36, RED, BOLD, ps)

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "RULE 2: NO BANKING ON IT", ACC, y=285)
    p1, d1 = pop(t, C[0] + 3.4)
    fr.rrect([70, 325 + d1, 1010, 405 + d1], CARD, p1, r=22, outline=(60, 75, 110), width=4)
    wifi(fr, 130, 381 + d1, 0.9, p1, ACC)
    fr.text("Wi-Fi", 365 + d1, 42, WHITE, BOLD, p1, x=185, anchor="lm")
    off = ease((t - C[1] - 0.6) / 0.4)
    toggle(fr, 920, 365 + d1, 1 - off, p1, GREEN)
    p2, d2 = pop(t, C[0] + 4.6)
    fr.rrect([70, 415 + d2, 1010, 495 + d2], CARD, p2, r=22, outline=(60, 75, 110), width=4)
    for k in range(4):
        h = 14 + 10 * k
        fr.d.rounded_rectangle([108 + k * 16, 475 + d2 - h, 118 + k * 16, 475 + d2], 3, fill=A(GREEN, p2))
    fr.text("Mobile data", 455 + d2, 42, WHITE, BOLD, p2, x=185, anchor="lm")
    on = ease((t - C[1] - 1.6) / 0.4)
    toggle(fr, 920, 455 + d2, on, p2, GREEN)
    pb, db = pop(t, C[1] + 2.6)
    if pb > 0:
        fr.rrect([300, 505 + db, 780, 550 + db], (10, 40, 26), pb, r=26, outline=GREEN, width=3)
        fr.text("now open the bank app", 527 + db, 32, GREEN, BOLD, pb)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "RULE 3: AUTO-JOIN OFF", GOLD, y=285)
    p1, d1 = pop(t, C[0] + 2.6)
    fr.rrect([70, 325 + d1, 1010, 405 + d1], CARD, p1, r=22, outline=GOLD, width=4)
    fr.text("Auto-Join", 365 + d1, 42, WHITE, BOLD, p1, x=110, anchor="lm")
    off = ease((t - C[0] - 3.4) / 0.4)
    toggle(fr, 920, 365 + d1, 1 - off, p1, GREEN)
    p2, d2 = pop(t, C[0] + 4.4)
    fr.rrect([70, 415 + d2, 1010, 495 + d2], CARD, p2, r=22, outline=(60, 75, 110), width=4)
    fr.text("Forget This Network", 455 + d2, 42, (96, 165, 250), BOLD, p2, x=110, anchor="lm")
    if t > C[0] + 5.6:
        pc, _ = pop(t, C[0] + 5.6)
        check(fr, 950, 455 + d2, 28, pc)
    if t > C[1]:
        pp, dp = pop(t, C[1] + 0.3)
        fr.rrect([150, 505 + dp, 930, 550 + dp], (40, 12, 30), pp, r=26, outline=RED, width=3)
        fr.text("or it reconnects BY ITSELF", 527 + dp, 34, RED, BOLD, pp)

def s4(fr, t):
    C = CUES[4]
    header(fr, t, "IF YOU MUST USE WI-FI", GREEN, y=272)
    pa, da = pop(t, C[1] + 0.2)
    y = 357 + da
    check(fr, 130, y, 26, pa)
    fr.text("Ask staff the EXACT name", y, 42, WHITE, BOLD, pa, x=180, anchor="lm")
    pb, db = pop(t, C[1] + 2.6)
    y2 = 410 + db
    check(fr, 130, y2, 26, pb)
    fr.text("Padlock + the REAL address", y2, 42, WHITE, BOLD, pb, x=180, anchor="lm")
    pu, du = pop(t, C[1] + 3.4)
    fr.rrect([110, 452 + du, 970, 528 + du], (230, 236, 245), pu, r=40)
    padlock(fr, 170, 488 + du, 1.0, pu, (22, 140, 70))
    fr.text("https://", 490 + du, 36, (22, 140, 70), MONO, pu, x=215, anchor="lm")
    fr.text("yourbank.example", 490 + du, 36, (20, 24, 40), MONO, pu, x=215 + F(MONO, 36).getlength("https://"), anchor="lm")

def s5(fr, t):
    C = CUES[5]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 9 + 0.5 * ease((t - C[0] - 1.0) / 1.0)
        col = GOLD if sc < 9.25 else GREEN
        lab = "9/10" if sc < 9.25 else "9.5/10"
        fr.glow(lab, 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((45, 45, 70), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + max(24, 66 * on), 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (14, 18, 50), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 7", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("Camera, mic, location:", 385 + dy3, 56, WHITE, BOLD, p3)
        fr.text("which apps can see them?", 460 + dy3, 54, GOLD, BOLD, p3)

SCENES = list(zip([s0, s1, s2, s3, s4, s5], DURS))
REDMAP = {1: 0.22}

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
