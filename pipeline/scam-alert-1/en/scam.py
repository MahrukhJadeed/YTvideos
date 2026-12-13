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


LANG = open(os.path.join(OUT, "lang.txt")).read().strip() if os.path.exists(os.path.join(OUT, "lang.txt")) else "en"
TX = {
 "en": dict(
   cap=[["Friend sent a 6-digit code by mistake. Send back?", "STOP! That code = the key to your WhatsApp."],
        ["Scammers type YOUR number. Code comes to YOU.", "Share it = account GONE + family asked for money."],
        ["Even from my friend's number?", "Yes! Her account may be hacked. CALL her."],
        ["2 rules: never share the code. Turn ON two-step verification."],
        ["Done! A code alone can't steal my WhatsApp.", "Send this to your family! Follow CyRukh."]],
   tag="SCAM ALERT // WHATSAPP CODE", friend="Ayesha", fmsg1="Sorry! I sent you a 6-digit", fmsg2="code by mistake. Send it back?",
   sms1="WhatsApp code: 482-913", sms2="Don't share this code with others", stop="DON'T SEND IT!", cover=("WHATSAPP", "CODE SCAM", "DON'T SEND IT BACK!"), key="= KEY TO YOUR WHATSAPP",
   h1="HOW THE SCAM WORKS", s_scam="scammer types", s_num="YOUR number", s_code="code goes to YOU", taken="ACCOUNT TAKEN",
   fam=["Mom, urgent! Send money", "Transfer now, I'll explain"], h2="FRIEND'S NUMBER?", hacked="maybe HACKED",
   call="CALL HER FIRST", h3="2 RULES", r1="Never share a WhatsApp code", r2a="Settings > Account >", r2b="Two-step verification: ON",
   prot="WHATSAPP PROTECTED", share="SEND TO FAMILY"),
 "ur": dict(
   cap=[["Dost ne galti se 6-digit code bheja. Wapas bhej doon?", "RUKO! Yeh code tumhare WhatsApp ki chaabi hai."],
        ["Scammer TUMHARA number daalta. Code TUMHE aata.", "Code diya = account GAYA. Phir family se paise!"],
        ["Agar dost ke number se aaye, tab bhi?", "Haan! Shayad account hack hai. Usay CALL karo."],
        ["Code kisi ko mat do. Two-step verification ON!"],
        ["Ho gaya! Ab sirf code se WhatsApp nahi jaayega.", "Family ko bhejo! Follow CyRukh."]],
   tag="SCAM ALERT // WHATSAPP CODE", friend="Ayesha", fmsg1="Sorry! Galti se 6-digit code", fmsg2="bhej diya. Wapas bhej do?",
   sms1="WhatsApp code: 482-913", sms2="Don't share this code with others", stop="MAT BHEJO!", cover=("WHATSAPP", "CODE SCAM", "CODE MAT BHEJO!"), key="= WHATSAPP KI CHAABI",
   h1="SCAM KAISE HOTA HAI", s_scam="scammer likhta hai", s_num="TUMHARA number", s_code="code TUMHE aata hai", taken="ACCOUNT GAYA",
   fam=["Ammi, urgent! Paise bhejo", "Abhi transfer karo, please"], h2="DOST KA NUMBER?", hacked="shayad HACK",
   call="PEHLE CALL KARO", h3="2 RULES", r1="WhatsApp code kisi ko mat do", r2a="Settings > Account >", r2b="Two-step verification: ON",
   prot="WHATSAPP SAFE", share="FAMILY KO BHEJO"),
}[LANG]
CAP = TX["cap"]
EXPR = {(0, 0): "worry", (2, 0): "worry"}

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

TT = 1.8   # opening cover: 2-3 HUGE words, visible from frame 1 (this frame is the Instagram/Shorts cover)
def cover(fr, t):
    out = 1 - clamp((t - TT + 0.25) / 0.25)
    if out <= 0: return
    l1, l2, pill = TX["cover"]
    pul = 1 + 0.025 * math.sin(t * 9)
    for txt, y, col in ((l1, 380, WHITE), (l2, 550, GOLD)):
        fr.d.text((W / 2, y), txt, font=F(BOLD, int(150 * pul)), fill=A(col, out), anchor="mm", stroke_width=12, stroke_fill=A((10, 8, 16), out))
    f = F(BOLD, 66); w = f.getlength(pill) + 80
    fr.rrect([W / 2 - w / 2, 650, W / 2 + w / 2, 745], (210, 20, 40), out, r=48, outline=WHITE, width=6)
    fr.text(pill, 697, 66, WHITE, BOLD, out)

def s0(fr, t):
    C = CUES[0]
    fr.glitch(TX["tag"], 250, 44, RED, 1, t, 0.4)
    cover(fr, t)
    fade = 1 - clamp((t - C[1] - 2.0) / 0.3)
    a = fade * ease((t - TT) / 0.3)
    if a > 0:
        # chat card visible from the very first frame
        fr.rrect([60, 295, 1020, 550], (18, 22, 32), a, r=26, outline=(60, 75, 110), width=3)
        fr.d.ellipse([80, 308, 136, 364], fill=A((236, 72, 153), a)); fr.text("A", 336, 32, WHITE, BOLD, a, x=108)
        fr.text(TX["friend"], 336, 36, WHITE, BOLD, a, x=150, anchor="lm")
        bubble(fr, 80, 375, 900, 475, a)
        fr.text(TX["fmsg1"], 402, 40, WHITE, BOLD, a, x=100, anchor="lm")
        fr.text(TX["fmsg2"], 448, 40, WHITE, BOLD, a, x=100, anchor="lm")
        ps = ease((t - TT - 0.6) / 0.3) * a
        fr.rrect([440, 485, 1005, 540], (236, 240, 246), ps, r=16)
        fr.text(TX["sms1"], 512, 34, (20, 24, 40), BOLD, ps, x=722)
    if t > C[1]:
        p, dy = pop(t, C[1] + 0.05)
        fr.rrect([200, 330 + dy, 880, 450 + dy], (200, 20, 40), p * fade, r=24, outline=WHITE, width=6)
        fr.text(TX["stop"], 390 + dy, 70, WHITE, BOLD, p * fade)
    p2, d2 = pop(t, C[1] + 2.1)
    if p2 > 0:
        key(fr, 330, 410 + d2, 1.5, p2, GOLD)
        fr.glow(TX["key"], 520 + d2, 50, GOLD, p2, blur=12)
        fr.text("482-913", 405 + d2, 76, WHITE, MONO, p2, x=650)

def s1(fr, t):
    C = CUES[1]
    header(fr, t, TX["h1"], ACC, y=270)
    f1 = 1 - clamp((t - C[1] + 0.1) / 0.3)
    if f1 > 0:
        ph, dh = pop(t, C[0] + 0.4)
        hacker(fr, 200, 375 + dh, ph * f1, t, 0.30)
        fr.text(TX["s_scam"], 480 + dh, 28, RED, SEMI, ph * f1, x=200)
        pn, dn = pop(t, C[0] + 1.6)
        fr.rrect([340, 350 + dn, 640, 420 + dn], CARD, pn * f1, r=18, outline=GOLD, width=4)
        fr.text("+966 5X XXX XXXX", 385 + dn, 30, GOLD, MONO, pn * f1, x=490)
        fr.text(TX["s_num"], 450 + dn, 28, GOLD, BOLD, pn * f1, x=490)
        pc, dc = pop(t, C[0] + 3.4)
        phone(fr, 860, 385 + dc, 140, 150, pc * f1, CYAN)
        fr.rrect([800, 360 + dc, 920, 410 + dc], (236, 240, 246), pc * f1, r=10)
        fr.text("482-913", 385 + dc, 26, (20, 24, 40), MONO, pc * f1, x=860)
        fr.text(TX["s_code"], 490 + dc, 28, CYAN, BOLD, pc * f1, x=860)
        u = ease((t - C[0] - 3.0) / 0.5)
        if u > 0: fr.d.line([(650, 395), (650 + 110 * u, 395)], fill=A(MUTED, f1), width=6)
    if t > C[1]:
        pt, dt = pop(t, C[1] + 0.05)
        fr.rrect([60, 230, 1020, 555], BG, pt, r=20)
        fr.glitch(TX["taken"], 300 + dt, 64, RED, pt, t, 0.5)
        for j, m in enumerate(TX["fam"]):
            pj, dj = pop(t, C[1] + 1.6 + 0.8 * j)
            y = 400 + j * 80 + dj
            w = F(SEMI, 38).getlength(m) + 60
            bubble(fr, 540 - w / 2, y - 32, 540 + w / 2, y + 32, pj, col=(70, 20, 30))
            fr.text(m, y, 38, WHITE, SEMI, pj)

def s2(fr, t):
    C = CUES[2]
    header(fr, t, TX["h2"], GOLD, y=270)
    pp, dp = pop(t, C[0] + 0.3)
    phone(fr, 300, 415 + dp, 150, 200, pp, (236, 72, 153))
    fr.text(TX["friend"], 360 + dp, 30, WHITE, BOLD, pp, x=300)
    if t > C[1] + 0.8:
        ph, dh = pop(t, C[1] + 0.8)
        hacker(fr, 300, 420 + dh, ph, t, 0.2)
        fr.text(TX["hacked"], 540, 32, RED, BOLD, ph, x=300)
    pc, dc = pop(t, C[1] + 2.6)
    if pc > 0:
        callicon(fr, 720, 400 + dc, 1.2 + 0.06 * math.sin(t * 9), pc)
        fr.text(TX["call"], 500 + dc, 44, GREEN, BOLD, pc, x=720)

def s3(fr, t):
    C = CUES[3]
    header(fr, t, TX["h3"], GREEN, y=270)
    pa, da = pop(t, C[0] + 0.9)
    xmark(fr, 130, 360 + da, 20, pa, RED, 10)
    fr.text(TX["r1"], 360 + da, 40, WHITE, BOLD, pa, x=180, anchor="lm")
    pb, db = pop(t, C[0] + 3.6)
    fr.rrect([90, 410 + db, 990, 545 + db], CARD, pb, r=22, outline=GREEN, width=4)
    fr.text(TX["r2a"], 448 + db, 34, MUTED, SEMI, pb, x=120, anchor="lm")
    fr.text(TX["r2b"], 505 + db, 38, WHITE, BOLD, pb, x=120, anchor="lm")
    toggle(fr, 920, 477 + db, ease((t - C[0] - 5.0) / 0.4), pb)

def s4(fr, t):
    C = CUES[4]
    p, dy = pop(t, 0.1)
    shield(fr, 540, 360 + dy, 80, p, ease((t - 0.1) / 0.8), GREEN)
    if t > 0.9: check(fr, 540, 360 + dy, 34, ease((t - 0.9) / 0.3))
    fr.glow(TX["prot"], 500 + dy, 58, GREEN, p, blur=12)
    if t > C[1]:
        ps, ds = pop(t, C[1] + 0.1)
        fr.rrect([250, 230 + ds, 830, 290 + ds], (40, 30, 8), ps, r=30, outline=GOLD, width=4)
        fr.text(TX["share"], 260 + ds, 38, GOLD, BOLD, ps)

def key(fr, cx, cy, s, a, col=GOLD):
    d = fr.d
    d.ellipse([cx - 34*s, cy - 34*s, cx + 34*s, cy + 34*s], outline=A(col, a), width=int(14*s))
    d.line([(cx + 30*s, cy), (cx + 110*s, cy)], fill=A(col, a), width=int(14*s))
    for dx in (70, 95): d.line([(cx + dx*s, cy), (cx + dx*s, cy + 26*s)], fill=A(col, a), width=int(12*s))

SCENES = list(zip([s0, s1, s2, s3, s4], DURS))
REDMAP = {}

def characters(cf, i, t, tg):
    """Sara + CyRukh, their name labels and the speech bubble of whoever is talking (not slid between scenes)."""
    k = active(i, t)
    who = SPK[i][k] if k >= 0 else None
    expr = EXPR.get((i, k), "smile")
    sara(cf, SX, SY, 1, expr, i == 0, SS, tg, talk=talk("sara"))
    mentor(cf, MX, MY, 1, MS, tg, talk=talk("cyrukh"), wave=1.0 if (i == 4 and k == 1) or (i == 0 and t < 0.1) else 0.0)
    last = i == len(SCENES) - 1 and t > CUES[4][1] - 0.1
    if not last:
        cf.text("Sara", 1440, 46, (192, 160, 255), BOLD, x=SX)
        cf.text("CyRukh", 1440, 46, GREEN, BOLD, x=MX)
    else:
        p, dy = pop(t, CUES[4][1])
        pulse = 1 + 0.04 * math.sin((t - CUES[4][1]) * 7)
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
