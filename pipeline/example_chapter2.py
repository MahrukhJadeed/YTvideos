import os, sys
os.environ.setdefault("VID_DIR", os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

def phone(fr, cx, cy, w, h, a=1.0, outline=CYAN):
    fr.d.rounded_rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], int(w * 0.12), fill=A((12, 18, 28), a), outline=A(outline, a), width=6)
    fr.d.rounded_rectangle([cx - w*0.15, cy - h/2 + 18, cx + w*0.15, cy - h/2 + 32], 7, fill=A((40, 55, 80), a))

def header(fr, t, step, title, col=GREEN, y=330):
    p, dy = pop(t, 0.05)
    if step:
        f = F(MONO, 38); w = fr.d.textlength(step, font=f)
        fr.rrect([W/2 - w/2 - 26, y - 34 + dy, W/2 + w/2 + 26, y + 34 + dy], (6, 30, 20), p, r=10, outline=col, width=3)
        fr.text(step, y, 38, col, MONO, p, dy)
    p2, dy2 = pop(t, 0.2)
    fr.glow(title, y + 110, 78, WHITE, p2, dy2, blur=12)

def xmark(fr, cx, cy, r, a, col=RED, wdt=14):
    fr.d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=A(col, a), width=wdt)
    fr.d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=A(col, a), width=wdt)

def check(fr, cx, cy, r, a, col=GREEN):
    fr.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(col, a))
    fr.d.line([(cx - r*0.45, cy), (cx - r*0.1, cy + r*0.35), (cx + r*0.5, cy - r*0.35)], fill=A(BG, a), width=int(r * 0.22), joint="curve")

# ---------------- scenes ----------------
def s1(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 2 // LOCK YOUR PHONE")
    p, dy = pop(t, C[0])
    fr.text("If someone grabbed your phone", 400, 54, WHITE, SEMI, p, dy)
    fr.text("right now...", 470, 54, WHITE, SEMI, p, dy)
    fade = 1 - clamp((t - C[2]) / 0.4)
    if fade > 0:
        phone(fr, 540, 1050, 380, 680, p * fade)
        fr.glow("?", 1050, 260, RED, p * fade * (0.7 + 0.3 * math.sin(t * 6)), blur=30)
        # stranger's hand reaching in
        u = ease((t - C[0] - 0.3) / 1.6)
        hx, hy = 1150 - 330 * u, 1600 - 250 * u
        fr.d.line([(1250, 1950), (hx, hy)], fill=A((45, 48, 64), fade), width=120)
        fr.d.ellipse([hx - 75, hy - 70, hx + 75, hy + 70], fill=A((200, 150, 120), fade))
        for k in range(4):
            fx = hx - 60 + k * 32
            fr.d.rounded_rectangle([fx - 13, hy - 120 + abs(k - 1.5) * 12, fx + 13, hy - 40], 13, fill=A((200, 150, 120), fade))
    p2 = clamp((t - C[1]) / 0.2)
    if fade > 0: fr.glitch("Could they OPEN it?", 1560, 76, RED, p2 * fade, t, 1.4)
    # Sara arrives, ready to lock down
    ps, dys = pop(t, C[2] + 0.2, 0.7)
    sara(fr, 470, 1080 + dys, ps, "smile", True, 1.2, t)
    if ps > 0:
        r = 70; cx, cy = 820, 760 + dys
        fr.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((6, 40, 28), ps), outline=A(GREEN, ps), width=5)
        lock(fr, cx, cy - 2, 1.0, ps, ease((t - C[2] - 1.0) / 0.4))
    p3, dy3 = pop(t, C[2] + 1.2)
    fr.glow("LOCKDOWN MODE: ON", 1700, 70, GREEN, p3, dy3, blur=18)

def s2(fr, t):
    C = CUES[1]
    header(fr, t, "STEP 1", "A real screen lock")
    # left: swipe = open door
    pl, dyl = pop(t, 0.5)
    lx, cy = 290, 1100
    phone(fr, lx, cy + dyl, 330, 600, pl)
    fr.text("Swipe to unlock", cy - 120 + dyl, 32, MUTED, SEMI, pl, x=lx)
    u = (t * 0.8) % 1
    ax = lx - 90 + 180 * ease(u)
    fr.d.rounded_rectangle([lx - 120, cy + 160 + dyl, lx + 120, cy + 210 + dyl], 25, outline=A(MUTED, pl), width=3)
    fr.d.ellipse([ax - 22, cy + 163 + dyl, ax + 22, cy + 207 + dyl], fill=A(WHITE, pl))
    pd, dyd = pop(t, C[0] + 2.2)
    if pd > 0:
        # open door icon
        dx0, dy0 = lx, cy + dyl - 10
        fr.d.rectangle([dx0 - 60, dy0 - 90, dx0 + 60, dy0 + 90], outline=A(RED, pd), width=6)
        fr.d.polygon([(dx0 - 60, dy0 - 90), (dx0 + 20, dy0 - 70), (dx0 + 20, dy0 + 110), (dx0 - 60, dy0 + 90)], fill=A((90, 20, 30), pd), outline=A(RED, pd))
        fr.d.ellipse([dx0 + 2, dy0 + 5, dx0 + 14, dy0 + 17], fill=A(RED, pd))
        fr.rrect([lx - 140, 1460 + dyd, lx + 140, 1540 + dyd], (50, 10, 18), pd, r=16, outline=RED, width=3)
        fr.text("OPEN DOOR", 1500 + dyd, 40, RED, MONO, pd, x=lx)
    # right: pattern + smudge
    pr, dyr = pop(t, C[1] - 0.2)
    rx = 790
    if pr > 0:
        phone(fr, rx, cy + dyr, 330, 600, pr)
        dots = [(rx + (i - 1) * 85, cy - 40 + (j - 1) * 85 + dyr) for j in range(3) for i in range(3)]
        path = [0, 1, 2, 4, 6, 7, 8]
        prog = clamp((t - C[1] - 0.2) / 1.2) * (len(path) - 1)
        smudge = clamp((t - C[1] - 1.8) / 0.6)
        col = (150, 120, 90) if smudge > 0.5 else GREEN
        for k in range(len(path) - 1):
            v = clamp(prog - k)
            if v <= 0: break
            x0_, y0_ = dots[path[k]]; x1_, y1_ = dots[path[k + 1]]
            fr.d.line([(x0_, y0_), (x0_ + (x1_ - x0_) * v, y0_ + (y1_ - y0_) * v)], fill=A(col, pr * (0.9 if smudge < 0.5 else 0.75)), width=16 if smudge > 0.5 else 10)
        for (x_, y_) in dots:
            fr.d.ellipse([x_ - 14, y_ - 14, x_ + 14, y_ + 14], fill=A(WHITE, pr))
        if smudge > 0:
            # magnifier sweeping the smudge
            mu = clamp((t - C[1] - 2.0) / 1.5)
            mx, my = dots[0][0] + (dots[8][0] - dots[0][0]) * mu, dots[0][1] + (dots[8][1] - dots[0][1]) * mu
            fr.d.ellipse([mx - 55, my - 55, mx + 55, my + 55], outline=A(GOLD, smudge), width=9)
            fr.d.line([(mx + 40, my + 40), (mx + 95, my + 95)], fill=A(GOLD, smudge), width=14)
            fr.rrect([rx - 150, 1460, rx + 150, 1540], (50, 10, 18), smudge, r=16, outline=RED, width=3)
            fr.text("SMUDGE LEAK", 1500, 40, RED, MONO, smudge, x=rx)

def s3(fr, t):
    C = CUES[2]
    header(fr, t, "", "PIN length matters")
    rows = [("4-digit PIN", 10000, C[0], RED, 0.012), ("6-digit PIN", 1000000, C[1], GREEN, 1.0)]
    for i, (lab, n, st, col, frac) in enumerate(rows):
        p, dy = pop(t, st)
        y = 680 + i * 300
        fr.rrect([90, y + dy, 990, y + 240 + dy], CARD, p, r=30, outline=col, width=4)
        fr.text(lab, y + 60 + dy, 44, WHITE, BOLD, p, x=140, anchor="lm")
        fr.text("0 0 0 0" if i == 0 else "0 0 0 0 0 0", y + 60 + dy, 40, MUTED, MONO, p, x=940, anchor="rm")
        v = ease((t - st - 0.3) / 1.4)
        fr.text(f"{int(n * v):,}", y + 140 + dy, 66, col, MONO, p, x=140, anchor="lm")
        fr.text("combos", y + 148 + dy, 34, MUTED, SEMI, p, x=140 + F(MONO, 66).getlength(f"{n:,}") + 24, anchor="lm")
        bw = 800 * frac * v
        fr.d.rounded_rectangle([140, y + 195 + dy, 940, y + 215 + dy], 10, fill=A((30, 40, 55), p))
        if bw > 2: fr.d.rounded_rectangle([140, y + 195 + dy, 140 + max(bw, 14), y + 215 + dy], 10, fill=A(col, p))
    pc, dyc = pop(t, C[2])
    if pc > 0:
        # fingerprint
        cx, cy = 330, 1420 + dyc
        for k in range(5):
            rr = 22 + k * 18
            fr.d.arc([cx - rr, cy - rr * 1.15, cx + rr, cy + rr * 1.15], 200 - k * 5, 340 + k * 5 if k % 2 else 520, fill=A(CYAN, pc), width=7)
        # face unlock
        fx, fy = 750, 1420 + dyc
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            x0_, y0_ = fx + sx * 95, fy + sy * 95
            fr.d.line([(x0_, y0_), (x0_ - sx * 40, y0_)], fill=A(CYAN, pc), width=8)
            fr.d.line([(x0_, y0_), (x0_, y0_ - sy * 40)], fill=A(CYAN, pc), width=8)
        fr.d.ellipse([fx - 30, fy - 30, fx - 16, fy - 16], fill=A(CYAN, pc)); fr.d.ellipse([fx + 16, fy - 30, fx + 30, fy - 16], fill=A(CYAN, pc))
        fr.d.arc([fx - 40, fy - 10, fx + 40, fy + 40], 20, 160, fill=A(CYAN, pc), width=7)
        fr.text("+", 1420 + dyc, 80, WHITE, BOLD, pc, x=540)
        fr.text("Quick for you. Hard for them.", 1640 + dyc, 46, GREEN, SEMI, pc)

def s4(fr, t):
    C = CUES[3]; L = LINES[3]
    p, dy = pop(t, 0.05)
    fr.glitch("NEVER USE", 400, 110, RED, p, t, 1.0)
    st, ln = L[0]
    chips = [("1234", ""), ("0000", ""), ("1995", "your birthday")]
    for i, (s, sub) in enumerate(chips):
        pi, dyi = pop(t, st + 0.3 + i * ln / 3.2)
        y = 640 + i * 280
        fr.rrect([200, y + dyi, 880, y + 200 + dyi], (20, 26, 36), pi, r=28, outline=(80, 90, 110), width=4)
        fr.text(s, y + 100 + dyi, 100, WHITE, MONO, pi, x=540 if not sub else 400)
        if sub: fr.text("= birthday", y + 100 + dyi, 36, MUTED, SEMI, pi, x=640)
        xs = clamp((t - (st + 0.6 + i * ln / 3.2)) / 0.25)
        if xs > 0: xmark(fr, 800, y + 100 + dyi, 40 * (2 - xs), xs)
    p2, dy2 = pop(t, C[1])
    fr.glow("Attackers try these FIRST", 1560, 64, GOLD, p2, dy2, blur=16)

def s5(fr, t):
    C = CUES[4]
    # step 2: auto-lock timer
    p, dy = pop(t, C[0])
    f = F(MONO, 34); w = fr.d.textlength("STEP 2", font=f)
    fr.rrect([W/2 - w/2 - 24, 300 + dy, W/2 + w/2 + 24, 364 + dy], (6, 30, 20), p, r=10, outline=GREEN, width=3)
    fr.text("STEP 2", 332, 34, GREEN, MONO, p, dy)
    fr.text("Auto-lock: 30 seconds", 430, 60, WHITE, BOLD, p, dy)
    cx, cy, r = 540, 640 + dy, 120
    if p > 0:
        fr.d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=A((40, 60, 70), p), width=14)
        rem = 30 * (1 - clamp((t - C[0] - 0.3) / 3.0))
        fr.d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * rem / 30, fill=A(GREEN, p), width=14)
        if rem > 0.05: fr.text(f"{int(math.ceil(rem))}s", cy, 70, WHITE, MONO, p, x=cx)
        else: lock(fr, cx, cy - 4, 1.2, p, 1.0)
    # step 3: hidden notifications
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        f = F(MONO, 34); w = fr.d.textlength("STEP 3", font=f)
        fr.rrect([W/2 - w/2 - 24, 830 + dy3, W/2 + w/2 + 24, 894 + dy3], (6, 30, 20), p3, r=10, outline=GREEN, width=3)
        fr.text("STEP 3", 862, 34, GREEN, MONO, p3, dy3)
        fr.text("Hide notification content", 960, 56, WHITE, BOLD, p3, dy3)
        phone(fr, 540, 1380 + dy3, 560, 660, p3)
        fr.text("9:41", 1150 + dy3, 92, WHITE, BOLD, p3)
        hidden = clamp((t - C[2] - 1.6) / 0.4)
        cy2 = 1360 + dy3
        fr.rrect([300, cy2, 780, cy2 + 170], (235, 238, 245), p3, r=26)
        fr.text("BANK", cy2 + 40, 28, (40, 60, 120), BOLD, p3, x=330, anchor="lm")
        if hidden < 0.5:
            fr.text("Your OTP is 482913", cy2 + 100, 40, (20, 20, 30), BOLD, p3 * (1 - hidden * 2), x=330, anchor="lm")
            warn = clamp((t - C[2]) / 0.3)
            if warn > 0:
                fr.d.rounded_rectangle([290, cy2 - 10, 790, cy2 + 180], 30, outline=A(RED, warn * (0.6 + 0.4 * math.sin(t * 10))), width=8)
        else:
            fr.text("Notification", cy2 + 100, 40, (110, 115, 130), BOLD, p3 * (hidden - 0.5) * 2, x=330, anchor="lm")
            check(fr, 820, cy2 + 85, 40, (hidden - 0.5) * 2)
        lab = "Anyone can read this!" if hidden < 0.5 else "Content hidden"
        fr.text(lab, 1640, 44, RED if hidden < 0.5 else GREEN, SEMI, p3 * clamp((t - C[2]) / 0.3))

def s6(fr, t):
    C = CUES[5]
    header(fr, t, "STEP 4", "Turn on Find My")
    p, dy = pop(t, 0.6)
    if p > 0:
        x0, y0, x1, y1 = 110, 640 + dy, 970, 1250 + dy
        fr.rrect([x0, y0, x1, y1], (10, 24, 30), p, r=30, outline=CYAN, width=4)
        for k in range(1, 6):
            fr.d.line([(x0 + k * 145, y0 + 10), (x0 + k * 145 - 60, y1 - 10)], fill=A((30, 60, 70), p), width=10)
        for k in range(1, 4):
            fr.d.line([(x0 + 10, y0 + k * 150), (x1 - 10, y0 + k * 150 + 30)], fill=A((30, 60, 70), p), width=10)
        px, py = 600, y0 + 300
        for k in range(3):
            rr = ((t * 90 + k * 60) % 180)
            fr.d.ellipse([px - rr, py - rr * 0.6, px + rr, py + rr * 0.6], outline=A(GREEN, p * (1 - rr / 180)), width=5)
        fr.d.ellipse([px - 34, py - 90, px + 34, py - 22], fill=A(RED, p))
        fr.d.polygon([(px - 30, py - 50), (px + 30, py - 50), (px, py)], fill=A(RED, p))
        fr.d.ellipse([px - 13, py - 69, px + 13, py - 43], fill=A(WHITE, p))
        fr.text("Sara's phone", py + 50, 34, WHITE, SEMI, p, x=px)
    st, ln = LINES[5][1]
    btns = [("LOCATE", CYAN), ("LOCK", GREEN), ("ERASE", RED)]
    for i, (s, col) in enumerate(btns):
        pi, dyi = pop(t, st + 0.6 + i * ln / 3.6)
        x = 220 + i * 320
        fr.rrect([x - 140, 1340 + dyi, x + 140, 1450 + dyi], col, pi, r=55)
        fr.text(s, 1395 + dyi, 46, BG, BOLD, pi, x=x)
    p2, dy2 = pop(t, C[1])
    fr.text("Lost or stolen? You're in control.", 1580, 46, GREEN, SEMI, p2, dy2)

def s7(fr, t):
    C = CUES[6]
    sara(fr, 300, 1000, 1, "smile" if t < C[1] else "worry", True, 0.85, t)
    p, dy = pop(t, 0.1)
    fr.text("SARA'S SECURITY", 330, 44, MUTED, MONO, p, dy)
    # gauge
    gx, gy, gr = 760, 860, 190
    if p > 0:
        fr.d.arc([gx - gr, gy - gr, gx + gr, gy + gr], 180, 360, fill=A((40, 50, 65), p), width=36)
        sc = 2 + 4 * ease((t - C[0] - 0.4) / 1.6)
        col = RED if sc < 4 else (GOLD if sc < 5.5 else GREEN)
        fr.d.arc([gx - gr, gy - gr, gx + gr, gy + gr], 180, 180 + 180 * sc / 10, fill=A(col, p), width=36)
        ang = math.radians(180 + 180 * sc / 10)
        fr.d.line([(gx, gy), (gx + math.cos(ang) * (gr - 50), gy + math.sin(ang) * (gr - 50))], fill=A(WHITE, p), width=10)
        fr.d.ellipse([gx - 18, gy - 18, gx + 18, gy + 18], fill=A(WHITE, p))
        fr.glow(f"{int(round(sc))}/10", 960, 92, col, p, blur=16, x=gx)
    # weak password warning
    pw, dyw = pop(t, C[1])
    if pw > 0:
        fr.rrect([560, 1120 + dyw, 990, 1220 + dyw], (20, 26, 36), pw, r=18, outline=RED, width=4)
        fr.text("sara1995", 1170 + dyw, 50, WHITE, MONO, pw, x=730)
        fr.glitch("WEAK", 1280 + dyw, 54, RED, pw, t, 1.2, x=775)
    # chapter 3 teaser + follow
    p3, dy3 = pop(t, C[2])
    if p3 > 0:
        fr.rrect([110, 1360 + dy3, 970, 1590 + dy3], (6, 26, 18), p3, r=30, outline=GREEN, width=4)
        fr.text("NEXT: CHAPTER 3", 1405 + dy3, 34, GREEN, MONO, p3)
        fr.text("The password mistake", 1475 + dy3, 46, WHITE, BOLD, p3)
        fr.text("almost everyone makes", 1540 + dy3, 46, WHITE, BOLD, p3)
    p4, dy4 = pop(t, C[2] + 2.6)
    pulse = 1 + 0.05 * math.sin((t - C[2]) * 7) if t > C[2] + 3 else 1
    w, h = 360 * pulse, 80 * pulse
    fr.rrect([540 - w, 1700 - h + dy4, 540 + w, 1700 + h + dy4], GREEN, p4, r=int(h))
    fb = F(BOLD, int(58 * pulse)); tw = fr.d.textlength("FOLLOW CyRukh", font=fb)
    x0 = 540 - tw / 2
    fr.text("FOLLOW Cy", 1700 + dy4, int(58 * pulse), BG, BOLD, p4, x=x0, anchor="lm")
    fr.text("Rukh", 1700 + dy4, int(58 * pulse), WHITE, BOLD, p4, x=x0 + fr.d.textlength("FOLLOW Cy", font=fb), anchor="lm")

SCENES = list(zip([s1, s2, s3, s4, s5, s6, s7], DURS))
REDMAP = {0: 0.6, 3: 0.7}

def render_frame(i, t):
    fn, dur = SCENES[i]
    tg = sum(DURS[:i]) + t
    fr = Frame(); fn(fr, t); ov = fr.ov
    dx = 0; out = 1.0
    if i > 0 and t < 0.3: dx = int((1 - ease(t / 0.3)) * 150); out = ease(t / 0.22)
    if i < len(SCENES) - 1 and t > dur - 0.25:
        u = ease((t - (dur - 0.25)) / 0.25); dx = int(-130 * u); out = 1 - u
    if out < 1: ov.putalpha(ov.split()[3].point(lambda v: int(v * out)))
    red = REDMAP.get(i, 0) * (0.65 + 0.35 * math.sin(t * 5))
    if i == 0: red *= 1 - clamp((t - CUES[0][2]) / 0.5)
    im = background(tg, red)
    if dx:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste(ov, (dx, 0)); ov = sh
    im.alpha_composite(ov)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 120, W - 60, 130], 5, fill=(255, 255, 255, 25))
    d.rounded_rectangle([60, 120, 60 + (W - 120) * (tg / TOTAL), 130], 5, fill=GREEN + (255,))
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
    else:
        render_scene(int(sys.argv[2]))
