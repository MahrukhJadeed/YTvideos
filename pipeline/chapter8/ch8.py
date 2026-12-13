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
    ["3 reasons to stop pressing 'Remind me later'!", "Updates are just new emojis?", "Nope. Many fix SECURITY HOLES."],
    ["Reason 1: fix out = attackers learn the hole too.", "So my phone stays OPEN?", "Old versions = easiest target. Don't wait!"],
    ["Reason 2: turn ON auto-updates. Phone + apps.", "Settings > Software Update > Automatic. Apps too!", "Charging + Wi-Fi at night = updates while you sleep."],
    ["Reason 3: real updates = Settings or official store.", "Website pop-up 'UPDATE NOW!' = TRAP.", "Never tap update on a random website."],
    ["My security: 9.6 to 9.7/10!", "Next: lock down your banking app.", "Follow CyRukh!"],
]
EXPR = {(1, 1): "worry"}

def toggle(fr, x, y, on, a, col=GREEN):
    c = tuple(int(70 + (cc - 70) * on) for cc in col)
    fr.d.rounded_rectangle([x - 50, y - 28, x + 50, y + 28], 28, fill=A(c, a))
    kx = x - 22 + 44 * on
    fr.d.ellipse([kx - 22, y - 22, kx + 22, y + 22], fill=A(WHITE, a))

def glyph(fr, kind, x, y, s, a, col=WHITE):
    d = fr.d
    if a <= 0.01: return
    if kind == "sync":
        d.arc([x - 24*s, y - 24*s, x + 24*s, y + 24*s], 200, 520, fill=A(col, a), width=int(7*s))
        d.polygon([(x + 10*s, y - 34*s), (x + 30*s, y - 22*s), (x + 8*s, y - 12*s)], fill=A(col, a))
    elif kind == "bag":
        d.rounded_rectangle([x - 24*s, y - 12*s, x + 24*s, y + 26*s], int(6*s), fill=A(col, a))
        d.arc([x - 13*s, y - 30*s, x + 13*s, y - 2*s], 180, 360, fill=A(col, a), width=int(5*s))
    elif kind == "gear":
        for k in range(8):
            ang = k * math.pi / 4
            d.line([(x, y), (x + 30*s*math.cos(ang), y + 30*s*math.sin(ang))], fill=A(col, a), width=int(12*s))
        d.ellipse([x - 22*s, y - 22*s, x + 22*s, y + 22*s], fill=A(col, a))
        d.ellipse([x - 9*s, y - 9*s, x + 9*s, y + 9*s], fill=A(CARD, a))

def row(fr, y, a, kind, name, edge=None, kcol=ACC, size=38):
    fr.rrect([70, y - 40, 1010, y + 40], CARD, a, r=22, outline=edge or (60, 75, 110), width=4)
    glyph(fr, kind, 130, y, 1.0, a, kcol)
    fr.text(name, y, size, WHITE, BOLD, a, x=185, anchor="lm")

def s0(fr, t):
    C = CUES[0]
    tag(fr, t, "CHAPTER 8 // WHY UPDATES MATTER", ACC, y=250, size=40)
    fade = 1 - clamp((t - C[2] + 0.1) / 0.3)
    if fade > 0:
        p, dy = pop(t, C[0] + 0.15)
        a = p * fade
        fr.rrect([120, 305 + dy, 960, 495 + dy], (236, 240, 246), a, r=30)
        glyph(fr, "sync", 200, 365 + dy, 1.1, a, (40, 120, 255))
        fr.text("Software Update", 345 + dy, 42, (20, 24, 40), BOLD, a, x=250, anchor="lm")
        fr.text("Security fixes inside", 388 + dy, 34, (90, 100, 120), SEMI, a, x=250, anchor="lm")
        tap = t > C[0] + 1.6
        fr.rrect([160, 420 + dy, 520, 478 + dy], RED if tap else (210, 216, 228), a, r=20)
        fr.text("Remind Me Later", 449 + dy, 34, WHITE if tap else (60, 70, 90), SEMI, a, x=340)
        fr.rrect([560, 420 + dy, 920, 478 + dy], (40, 120, 255), a, r=20)
        fr.text("Install Now", 449 + dy, 38, WHITE, BOLD, a, x=740)
        if C[0] + 1.0 < t < C[0] + 2.4:
            u = ease((t - C[0] - 1.0) / 0.5)
            fx = 340 - 60 * (1 - u); fy = 470 + dy + 50 * (1 - u)
            fr.d.ellipse([fx - 22, fy - 22, fx + 22, fy + 22], fill=A((255, 255, 255), a * 0.75), outline=A(GOLD, a), width=4)
        if t > C[0] + 2.4:
            px, _ = pop(t, C[0] + 2.4)
            n = min(7, 1 + int((t - C[0] - 2.4) * 3))
            fr.glitch(f"LATER... x{n}", 535 + dy, 48, RED, px * fade, t, 0.5)
    p2, d2 = pop(t, C[2] + 0.1)
    if p2 > 0:
        fr.glow("SECURITY FIXES", 365 + d2, 92, WHITE, p2, blur=18)
        p3, d3 = pop(t, C[2] + 1.0)
        fr.text("3 REASONS TO UPDATE", 455 + d3, 40, ACC, MONO, p3)
        for j in range(3):
            x = 360 + j * 180; last = j == 2
            col = GOLD if last else ACC
            pul = 1 + (0.12 * math.sin(t * 8) if last and t > C[2] + 1.6 else 0)
            r = 34 * pul
            fr.d.ellipse([x - r, 528 - r, x + r, 528 + r], fill=A((10, 24, 36), p3), outline=A(col, p3), width=5)
            fr.text(str(j + 1), 528, 40, col, BOLD, p3, x=x)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, "REASON 1: THE HOLE GOES PUBLIC", ACC, y=275)
    pp, dp = pop(t, C[0] + 0.6)
    open_ = t > C[1] + 0.3
    phone(fr, 230, 430 + dp, 150, 190, pp, RED if open_ else CYAN)
    fr.text("OPEN" if open_ else "OLD", 395 + dp, 34, RED if open_ else MUTED, MONO, pp, x=230)
    fr.text("v1.0", 440 + dp, 40, WHITE, BOLD, pp, x=230)
    if open_:
        ph, _ = pop(t, C[1] + 0.3)
        r = 26 + 3 * math.sin(t * 9)
        fr.d.ellipse([230 - r, 490 + dp - r, 230 + r, 490 + dp + r], fill=A((40, 6, 14), ph), outline=A(RED, ph), width=5)
    gone = 1 - clamp((t - C[2] - 0.1) / 0.3)
    pc, dc = pop(t, C[0] + 1.6)
    a = pc * gone
    fr.rrect([380, 345 + dc, 660, 415 + dc], (10, 40, 26), a, r=20, outline=GREEN, width=4)
    fr.text("FIX OUT: v1.1", 380 + dc, 36, GREEN, BOLD, a, x=520)
    if a > 0:
        u = ease((t - C[0] - 2.6) / 0.6)
        fr.d.line([(665, 380 + dc), (665 + 60 * u, 380 + dc)], fill=A(MUTED, a), width=5)
    ph2, dh2 = pop(t, C[0] + 2.8)
    hacker(fr, 850, 400 + dh2, ph2 * gone, t, 0.34)
    fr.text("reads it too", 510 + dh2, 32, RED, SEMI, ph2 * gone, x=850)
    pt, dt = pop(t, C[2] + 0.2)
    if pt > 0:
        fr.glitch("EASIEST", 400 + dt, 70, RED, pt, t, 0.6, x=690)
        fr.glitch("TARGET", 480 + dt, 70, RED, pt, t, 0.6, x=690)

def s2(fr, t):
    C = CUES[2]
    header(fr, t, "REASON 2: AUTO-UPDATE ON", ACC, y=275)
    f1 = 1 - clamp((t - C[2] + 0.1) / 0.3)
    if f1 > 0:
        p1, d1 = pop(t, C[0] + 2.4)
        row(fr, 365 + d1, p1 * f1, "gear", "Software Update: Automatic", GREEN if t > C[1] + 1.2 else None)
        toggle(fr, 930, 365 + d1, ease((t - C[1] - 0.8) / 0.4), p1 * f1)
        p2, d2 = pop(t, C[0] + 3.6)
        row(fr, 465 + d2, p2 * f1, "bag", "App Store / Play: auto-update", GREEN if t > C[1] + 3.2 else None, size=36)
        toggle(fr, 930, 465 + d2, ease((t - C[1] - 2.8) / 0.4), p2 * f1)
    pn, dn = pop(t, C[2] + 0.1)
    if pn > 0:
        fr.rrect([110, 330 + dn, 970, 545 + dn], (12, 16, 40), pn, r=30, outline=(167, 139, 250), width=4)
        mx, my = 210, 400 + dn
        fr.d.ellipse([mx - 46, my - 46, mx + 46, my + 46], fill=A(GOLD, pn))
        fr.d.ellipse([mx - 22, my - 60, mx + 64, my + 26], fill=A((12, 16, 40), pn))
        # phone + charging bolt
        phone(fr, 210, 490 + dn, 70, 90, pn, GREEN)
        fr.d.polygon([(214, 462 + dn), (196, 494 + dn), (210, 494 + dn), (204, 520 + dn), (226, 484 + dn), (212, 484 + dn)], fill=A(GOLD, pn))
        fr.text("Charging + Wi-Fi + night", 405 + dn, 44, WHITE, BOLD, pn, x=300, anchor="lm")
        fr.text("= updates while you sleep", 475 + dn, 44, (167, 139, 250), BOLD, pn, x=300, anchor="lm")
        for k in range(3):
            zp, _ = pop(t, C[2] + 1.0 + 0.4 * k)
            fr.text("z", 410 - 24 * k + dn, 30 + 8 * k, MUTED, BOLD, zp * pn, x=885 + 24 * k)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, "REASON 3: ONLY REAL UPDATES", GOLD, y=275)
    f1 = 1 - clamp((t - C[1] + 0.1) / 0.3)
    if f1 > 0:
        pa, da = pop(t, C[0] + 3.2)
        check(fr, 130, 370 + da, 26, pa * f1)
        fr.text("Settings > Software Update", 370 + da, 42, WHITE, BOLD, pa * f1, x=180, anchor="lm")
        pb, db = pop(t, C[0] + 4.6)
        check(fr, 130, 450 + db, 26, pb * f1)
        fr.text("App Store / Google Play", 450 + db, 42, WHITE, BOLD, pb * f1, x=180, anchor="lm")
    pw, dw = pop(t, C[1] + 0.1)
    if pw > 0:
        shake = 6 * math.sin(t * 40) if C[1] + 0.3 < t < C[1] + 1.2 else 0
        x0 = 150 + shake
        fr.rrect([x0, 320 + dw, x0 + 780, 545 + dw], (245, 245, 248), pw, r=24, outline=RED, width=6)
        fr.rrect([x0, 320 + dw, x0 + 780, 370 + dw], (220, 38, 38), pw, r=24)
        fr.text("www.free-phone-boost.xyz", 345 + dw, 30, WHITE, SEMI, pw, x=x0 + 390)
        fr.text("Your phone is OUT OF DATE!", 410 + dw, 42, (20, 24, 40), BOLD, pw, x=x0 + 390)
        fr.rrect([x0 + 220, 450 + dw, x0 + 560, 520 + dw], (220, 38, 38), pw, r=35)
        fr.text("UPDATE NOW", 485 + dw, 42, WHITE, BOLD, pw, x=x0 + 390)
        ps, _ = pop(t, C[1] + 1.6)
        if ps > 0:
            sc = 1 + 0.6 * (1 - ease((t - C[1] - 1.6) / 0.3))
            fr.rrect([x0, 320 + dw, x0 + 780, 545 + dw], (10, 10, 16), ps * 0.45, r=24)
            fr.rrect([540 - 170*sc, 432 - 62*sc, 540 + 170*sc, 432 + 62*sc], (200, 20, 40), ps, r=20, outline=WHITE, width=8)
            fr.text("TRAP", 434, int(92 * sc), WHITE, BOLD, ps)
    if t > C[2] + 0.6:
        pc, dc = pop(t, C[2] + 0.6)
        xmark(fr, 920, 350 + dc, 26, pc, WHITE, 8)

def s4(fr, t):
    C = CUES[4]
    f1 = 1 - clamp((t - C[1]) / 0.3)
    p, dy = pop(t, 0.1)
    if f1 > 0:
        fr.text("SARA'S SECURITY", 280 + dy, 42, MUTED, MONO, p * f1)
        sc = 9.6 + 0.1 * ease((t - C[0] - 2.0) / 1.0)
        col = GOLD if sc < 9.65 else GREEN
        lab = "9.6/10" if sc < 9.65 else "9.7/10"
        fr.glow(lab, 385 + dy, 110, col, p * f1, blur=16)
        for j in range(10):
            x = 140 + j * 82
            on = clamp(sc - j)
            fr.d.rounded_rectangle([x, 470 + dy, x + 66, 515 + dy], 12, fill=A((45, 45, 70), p * f1))
            if on > 0: fr.d.rounded_rectangle([x, 470 + dy, x + max(24, 66 * on), 515 + dy], 12, fill=A(col, p * f1))
    p3, dy3 = pop(t, C[1])
    if p3 > 0:
        fr.rrect([110, 240 + dy3, 970, 545 + dy3], (10, 24, 36), p3, r=30, outline=ACC, width=4)
        fr.text("NEXT: CHAPTER 9", 295 + dy3, 40, ACC, MONO, p3)
        fr.text("Your banking app:", 385 + dy3, 54, WHITE, BOLD, p3)
        fr.text("how to lock it down", 460 + dy3, 56, GOLD, BOLD, p3)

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
        pulse = 1 + 0.04 * math.sin((t - CUES[4][2]) * 7)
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
