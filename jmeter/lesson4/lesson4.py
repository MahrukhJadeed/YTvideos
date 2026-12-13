import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lesson2"))
from jm_engine import *
import lesson2
from lesson2 import gui, form, menus, callout, user_icon, GX0, GY0, GX1, GY1, TREE_W, DK, MID, BORD, LT

lesson2.KIND_COL["timer"] = ORANGE
TW = 394; lesson2.TREE_W = TW; FX = GX0 + TW + 30
def C(i): return CUES[i]

TREE = [(0, "plan", "first-test", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
        (2, "lis", "View Results Tree", 1), (2, "lis", "Summary Report", 1)]

def server(p, x, y, a, col=CYAN):
    if a <= 0.01: return
    p.rr([x - 70, y - 110, x + 70, y + 110], CARD, a, r=14, outline=col, width=4)
    for k in range(4):
        yy = y - 80 + k * 50
        p.rr([x - 50, yy, x + 50, yy + 34], (40, 44, 60), a, r=6)
        p.d.ellipse([x + 26, yy + 11, x + 38, yy + 23], fill=A(GREEN, a))
    p.text("SERVER", x, y + 140, 24, MUTED, MONO, a)

def checkbox(p, x, y, on, a, label, size=26):
    p.rr([x - 16, y - 16, x + 16, y + 16], (255, 255, 255), a, r=4, outline=MID, width=2)
    if on > 0: p.check(x, y, 13, a * on, (40, 170, 70))
    p.text(label, x + 30, y, size, DK, SEMI, a, anchor="lm")

def tg_form(p, t, thr="10", ramp="10", loop="1", hi=(), inf=0.0, life=0.0, dur=None):
    form(p, 1, "Thread Group", x=FX, fields=[("Number of Threads (users):", thr, 1, 0 in hi),
                                ("Ramp-up period (seconds):", ramp, 1, 1 in hi),
                                ("Loop Count:", loop, 1, 2 in hi)], valx=GX0 + TW + 430)
    y0 = GY0 + 120 + 80 + 3 * 78
    checkbox(p, GX0 + TW + 50, y0 - 10, inf, 1, "Infinite (loops)")
    checkbox(p, GX0 + TW + 50, y0 + 50, life, 1, "Specify Thread lifetime")
    if dur is not None:
        yy = y0 + 112
        p.text("Duration (seconds):", GX0 + TW + 50, yy, 26, MID, SEMI, 1, anchor="lm")
        p.rr([GX0 + TW + 430, yy - 26, GX1 - 30, yy + 26], (255, 255, 255), 1, r=8, outline=ORANGE if 3 in hi else BORD, width=4 if 3 in hi else 2)
        p.text(dur, GX0 + TW + 448, yy, 30, (200, 90, 20) if 3 in hi else DK, MONO, 1, anchor="lm")

# ---------------- panels ----------------
def p0(p, t):
    c = C(0)
    if t < c[1]:
        p.text("LESSON 2 TEST: ALL AT ONCE, NO PAUSE", 600, 110, 28, RED, MONO)
        server(p, 1000, 380, 1, RED if t > 3.0 else CYAN)
        for j in range(10):
            y = 190 + j * 40
            user_icon(p, 110, y + 10, 16, ORANGE if j % 2 else CYAN, 1)
            for k in range(3):
                u = ((t * 1.6 + k / 3) % 1)
                x = 150 + u * 750
                p.d.rounded_rectangle([x, y, x + 34, y + 12], 5, fill=A(RED if t > 3.0 else GREEN, 0.9))
        pb, db = pop(t, 4.0)
        p.chip("10 users  ·  same second  ·  nonstop", 520, 640 + db, 30, RED, pb, font=BOLD, fill=(60, 14, 20))
    elif t < c[2]:
        p.text("REAL PEOPLE", 600, 110, 28, GREEN, MONO)
        server(p, 1000, 380, 1, GREEN)
        u0 = t - c[1]
        for j in range(10):
            st = j * 0.5
            if u0 < st: continue
            y = 190 + j * 40
            user_icon(p, 110, y + 10, 16, ORANGE if j % 2 else CYAN, clamp((u0 - st) / 0.3))
            ph = ((u0 - st) * 0.5 + j * 0.13) % 1
            if ph < 0.45:
                x = 150 + ph / 0.45 * 750
                p.d.rounded_rectangle([x, y, x + 34, y + 12], 5, fill=A(GREEN, 0.9))
            else:
                p.text("reading...", 230, y + 6, 20, MUTED, MONOR, 1, anchor="lm")
        pb, db = pop(t, c[1] + 3.0)
        p.chip("arrive a few at a time  ·  pause to read", 520, 640 + db, 30, GREEN, pb, font=BOLD, fill=(10, 50, 25))
    else:
        ti = clamp((t - c[2]) / 0.4)
        p.rr([0, 60, PW, PH], PANEL, ti, r=0)
        p.chip("LESSON 4", 600, 150, 34, ORANGE, ti, fill=(60, 30, 10))
        p.glow("Realistic", 600, 290, 110, WHITE, ti, blur=16)
        p.glow("USERS", 600, 420, 130, ORANGE, ti, blur=22)
        for j, (s, col) in enumerate([("RAMP-UP", CYAN), ("LOOPS", GOLD), ("THINK TIME", GREEN)]):
            pj, dj = pop(t, c[2] + 1.5 + j * 0.5)
            p.chip(s, 300 + j * 300, 570 + dj, 34, col, pj * ti, font=BOLD)

TODAY = [("RAMP-UP", CYAN), ("LOOPS / DURATION", GOLD), ("THINK TIME", GREEN)]
def p1(p, t):
    c = C(1)
    if t < c[2]:
        p.text("TODAY", 600, 110, 28, MUTED, MONO)
        for j, (s, col) in enumerate(TODAY):
            pj, dj = pop(t, c[0] + 0.6 + j * 1.2)
            x = 230 + j * 370; y = 250 + dj
            p.rr([x - 160, y - 80, x + 160, y + 80], CARD, pj, r=20, outline=col, width=4)
            p.text(str(j + 1), x, y - 36, 38, col, BOLD, pj)
            p.text(s, x, y + 20, 30, WHITE, MONO, pj)
        pb, db = pop(t, c[1])
        p.rr([140, 430 + db, 1060, 620 + db], (40, 24, 12), pb, r=24, outline=ORANGE, width=4)
        p.text("STAY TILL THE END", 600, 480 + db, 28, ORANGE, MONO, pb)
        p.text("the sneaky TIMER mistake most beginners make", 600, 550 + db, 34, WHITE, BOLD, pb)
    else:
        pa, da = pop(t, c[2] + 0.1)
        p.rr([150, 120 + da, 1050, 330 + da], CARD, pa, r=24, outline=CYAN, width=4)
        p.text("SAME SAFE TARGET", 600, 170 + da, 28, CYAN, MONO, pa)
        p.text("localhost : 8000", 600, 250 + da, 60, WHITE, MONO, pa)
        for j, (lab, ok, col) in enumerate([("you OWN it, or have permission", True, GREEN), ("someone else's site", False, RED)]):
            pj, dj = pop(t, c[3] + 1.5 + j * 0.8)
            y = 430 + j * 110 + dj
            p.rr([150, y - 45, 1050, y + 45], CARD, pj, r=20, outline=col, width=3)
            (p.check(210, y, 26, pj) if ok else p.cross(210, y, 22, pj, wd=9))
            p.text(lab, 260, y, 36, WHITE, SEMI, pj, anchor="lm")

def p2(p, t):
    c = C(2)
    gui(p, 1, TREE, sel=1 if t > c[0] + 1.6 else 0, title="first-test.jmx")
    if t < c[0] + 1.6:
        form(p, 1, "Test Plan", [("Name:", "first-test", 1, False)], x=FX)
        return
    hi = ()
    if t > c[1]:
        u = t - c[1]
        hi = (0,) if u < 3.4 else ((1,) if u < 5.2 else (2,))
    tg_form(p, t, hi=hi)
    if hi:
        lab = {0: "= virtual users", 1: "seconds to start them all", 2: "repeats per user"}[hi[0]]
        callout(p, lab, 900, 640, ORANGE, 1, 28)

def timeline(p, t, st, n=10, ramp=10.0, y=420, a=1.0, x0=140, x1=1060, spike=False):
    p.d.line([(x0, y), (x1, y)], fill=A(LINE, a), width=4)
    for s in range(0, int(ramp) + 1, max(1, int(ramp) // 10)):
        x = x0 + (x1 - x0) * s / ramp
        p.d.line([(x, y - 8), (x, y + 8)], fill=A(MUTED, a), width=3)
        p.text(f"{s}s", x, y + 34, 22, MUTED, MONOR, a)
    for j in range(n):
        at = 0 if spike else j * ramp / n
        show = clamp((t - st - (0 if spike else j * 0.35)) / 0.3)
        x = x0 + (x1 - x0) * at / ramp
        yy = y - 40 - (j * 34 if spike else 0)
        user_icon(p, x, yy, 18, RED if spike else (ORANGE if j % 2 else CYAN), a * show)

def p3(p, t):
    c = C(3)
    p.text("RAMP-UP = seconds to start ALL users", 600, 110, 30, MUTED, MONO)
    spike = t > c[3]
    if not spike:
        timeline(p, t, c[1] + 0.4, y=470)
        pb, db = pop(t, c[1] + 1.0)
        p.chip("10 users  ·  ramp-up 10 s", 600, 200 + db, 34, CYAN, pb, font=BOLD, fill=(10, 40, 50))
        if t > c[1] + 3.0:
            pc, dc = pop(t, c[1] + 3.0)
            p.chip("1 new user every second", 600, 280 + dc, 30, GREEN, pc, font=BOLD, fill=(10, 50, 25))
        if t > c[2]:
            pq, dq = pop(t, c[2])
            p.glow("ramp-up = 0 ?", 600, 620 + dq, 56, GOLD, pq, blur=12)
    else:
        timeline(p, t, c[3], y=560, spike=True)
        pb, db = pop(t, c[3] + 0.6)
        p.glow("STAMPEDE", 650, 250 + db, 90, RED, pb, blur=16)
        pc, dc = pop(t, c[3] + 3.2)
        p.chip("spike test: yes   ·   normal traffic: no", 650, 380 + dc, 30, GOLD, pc, font=BOLD, fill=(60, 45, 10))

def p4(p, t):
    c = C(4)
    pa, da = pop(t, c[0] + 2.0)
    p.rr([120, 110 + da, 1080, 260 + da], (40, 24, 12), pa, r=24, outline=ORANGE, width=4)
    p.text("time between users  =  ramp-up / threads", 600, 185 + da, 42, WHITE, BOLD, pa)
    rows = [("10 s / 10 users", "= 1 s", c[0] + 4.0, CYAN), ("200 s / 100 users", "= 2 s", c[1] + 1.0, GOLD)]
    for j, (l, r, st, col) in enumerate(rows):
        pj, dj = pop(t, st)
        y = 340 + j * 100 + dj
        p.rr([200, y - 40, 1000, y + 40], CARD, pj, r=18, outline=col, width=3)
        p.text(l, 260, y, 38, WHITE, MONO, pj, anchor="lm")
        p.text(r, 940, y, 40, col, BOLD, pj, anchor="rm")
    if t > c[2]:
        pg, dg = pop(t, c[2])
        for k in range(12):
            x = 200 + k * 70; h = 20 + k * 9
            p.d.rounded_rectangle([x, 660 - h + dg, x + 46, 660 + dg], 6, fill=A(GREEN if k < 9 else RED, pg))
        p.text("load grows slowly", 200, 520 + dg, 28, GREEN, SEMI, pg, anchor="lm")

def p5(p, t):
    c = C(5)
    if t < c[1]:
        gui(p, 1, TREE, sel=1, title="first-test.jmx")
        tg_form(p, t, loop="5" if t > c[0] + 2.5 else "1", hi=(2,) if t > c[0] + 1.5 else ())
        callout(p, "repeats per user", 900, 640, ORANGE, clamp((t - c[0] - 1.5) / 0.3), 28)
        return
    p.text("HOW MANY REQUESTS?", 600, 110, 28, MUTED, MONO)
    parts = [("10", "users", CYAN), ("5", "loops", GOLD), ("1", "HTTP Request", GREEN)]
    for j, (n, lab, col) in enumerate(parts):
        pj, dj = pop(t, c[1] + 0.6 + j * 1.0)
        x = 170 + j * 290; y = 300 + dj
        p.rr([x - 110, y - 90, x + 110, y + 90], CARD, pj, r=20, outline=col, width=4)
        p.text(n, x, y - 20, 70, col, BOLD, pj)
        p.text(lab, x, y + 50, 24, WHITE, SEMI, pj)
        if j < 2: p.text("x", x + 145, y, 50, MUTED, BOLD, pj)
    pe, de = pop(t, c[1] + 3.8)
    p.text("=", 1000, 300 + de, 60, MUTED, BOLD, pe)
    p.glow("50", 1090, 290 + de, 90, ORANGE, pe, blur=14)
    p.text("requests", 1090, 360 + de, 24, WHITE, SEMI, pe)
    if t > c[2]:
        pf, df = pop(t, c[2])
        p.chip("Threads  x  Loops  x  Requests", 600, 540 + df, 38, ORANGE, pf, font=BOLD, fill=(60, 30, 10))

def p6(p, t):
    c = C(6)
    gui(p, 1, TREE, sel=1, title="first-test.jmx")
    inf = clamp((t - c[0] - 3.5) / 0.3)
    life = clamp((t - c[1] - 1.0) / 0.3)
    dur = "300" if t > c[1] + 4.0 else ("" if t > c[1] + 1.0 else None)
    hi = (2,) if t < c[1] else ((3,) if t > c[1] + 3.0 else ())
    tg_form(p, t, loop="" if inf > 0.5 else "1", hi=hi, inf=inf, life=life, dur=dur)
    if c[1] + 4.5 < t < c[2] + 0.5:
        pc, dc = pop(t, c[1] + 4.5)
        callout(p, "300 s = 5 minutes", 900, 150 + dc, ORANGE, pc, 30)
    if t > c[2] + 0.5:
        pd, dd = pop(t, c[2] + 0.5)
        callout(p, "stops by itself when time is up", 780, 150 + dd, GREEN, pd, 28)

def lane(p, y, t, st, gap, a, col, label):
    p.text(label, 70, y - 50, 26, col, BOLD, a, anchor="lm")
    p.d.line([(70, y), (1130, y)], fill=A(LINE, a), width=3)
    x = 70; k = 0
    prog = 70 + 1060 * clamp((t - st) / 4.0)
    while x < 1100:
        w = 90
        if x < prog: p.rr([x, y - 22, min(x + w, prog), y + 22], col, a, r=8)
        if gap and x + w < prog and x + w + gap < 1130:
            p.text("think", x + w + gap / 2, y, 20, MUTED, MONOR, a)
        x += w + (gap if gap else 10); k += 1

def p7(p, t):
    c = C(7)
    p.text("ONE USER OVER TIME", 600, 100, 28, MUTED, MONO)
    lane(p, 230, t, c[0] + 1.0, 0, 1, RED, "JMeter default: no pause")
    if t > c[1]:
        lane(p, 420, t, c[1] + 0.6, 150, 1, GREEN, "real person: request, read, request...")
        pt, dt = pop(t, c[1] + 4.0)
        p.chip("pause = THINK TIME  ·  added with TIMERS", 600, 540 + dt, 32, GREEN, pt, font=BOLD, fill=(10, 50, 25))
    if t > c[2]:
        pr, dr = pop(t, c[2] + 0.5)
        p.chip("no pause = much harder load", 600, 640 + dr, 30, RED, pr, font=BOLD, fill=(60, 14, 20))

def p8(p, t):
    c = C(8)
    tadd = clamp((t - c[0] - 3.2) / 0.3)
    tree = TREE + [(2, "timer", "Constant Timer", tadd)]
    if t < c[1]:
        gui(p, 1, tree, sel=1 if tadd < .5 else 5, title="first-test.jmx")
        menus(p, 1 - tadd, 180, GY0 + 190, [(["Add", "Add Think Times", "Cut", "Copy"], 0),
                                       (["Sampler", "Logic Controller", "Config Element", "Listener", "Timer"], 4),
                                       (["Constant Timer", "Uniform Random Timer", "Gaussian Random Timer"], 0)], t, c[0] + 0.5, 0.9)
        return
    gui(p, 1, tree, sel=5, title="first-test.jmx")
    v = "2000" if t > c[1] + 1.5 else "300"
    form(p, 1, "Constant Timer", x=FX, fields=[("Thread Delay (in milliseconds):", v, 1, t > c[1] + 1.0)], valx=GX0 + TW + 470)
    if t > c[1] + 2.5:
        pc, dc = pop(t, c[1] + 2.5)
        callout(p, "2000 ms = 2 s before EVERY request", 760, 420 + dc, ORANGE, pc, 30)
    if t > c[2]:
        pq, dq = pop(t, c[2])
        callout(p, "always EXACTLY 2 s?", 780, 560 + dq, RED, pq, 40)

def p9(p, t):
    c = C(9)
    tree = TREE + [(2, "timer", "Uniform Random Timer", 1)]
    if t < c[1]:
        gui(p, 1, tree, sel=5, title="first-test.jmx")
        f1 = t > c[0] + 4.5; f2 = t > c[0] + 6.8
        form(p, 1, "Uniform Random Timer", x=FX, fields=[("Random Delay Maximum (ms):", "2000" if f2 else "100", 1, f2),
                                            ("Constant Delay Offset (ms):", "1000" if f1 else "0", 1, f1 and not f2)], valx=GX0 + TW + 470)
        return
    p.text("PAUSE = OFFSET + RANDOM PART", 600, 110, 28, MUTED, MONO)
    x0, x1, y = 140, 1060, 300
    p.d.line([(x0, y), (x1, y)], fill=A(LINE, 1), width=4)
    for s in range(4):
        x = x0 + (x1 - x0) * s / 3
        p.d.line([(x, y - 10), (x, y + 10)], fill=A(MUTED, 1), width=3); p.text(f"{s} s", x, y + 36, 26, MUTED, MONOR)
    pa, da = pop(t, c[1] + 1.0)
    xa = x0 + (x1 - x0) / 3
    p.rr([x0, y - 70, xa, y - 20], (60, 30, 10), pa, r=10, outline=ORANGE, width=3)
    p.text("offset 1 s", (x0 + xa) / 2, y - 45, 26, ORANGE, BOLD, pa)
    pb, db = pop(t, c[1] + 2.5)
    p.rr([xa, y - 70, x1, y - 20], (10, 40, 50), pb, r=10, outline=CYAN, width=3)
    p.text("+ random 0 to 2 s", (xa + x1) / 2, y - 45, 26, CYAN, BOLD, pb)
    if t > c[1] + 4.0:
        import random as _r
        rr_ = _r.Random(7)
        n = min(14, int((t - c[1] - 4.0) * 4))
        for k in range(n):
            v = 1 + rr_.random() * 2
            x = x0 + (x1 - x0) * v / 3
            p.d.ellipse([x - 9, y + 70 + (k % 3) * 22 - 9, x + 9, y + 70 + (k % 3) * 22 + 9], fill=A(GREEN, 1))
        p.text("each pause is different: 1 to 3 s", 600, 470, 32, GREEN, BOLD)
    if len(c) > 3 and t > c[3]:
        pn, dn = pop(t, c[3])
        p.chip("pauses are NOT counted in response time", 600, 600 + dn, 32, PURPLE, pn, font=BOLD, fill=(40, 30, 60))

def p10(p, t):
    c = C(10)
    both = TREE + [(2, "timer", "Constant Timer", 1), (2, "timer", "Uniform Random Timer", 1)]
    if t < c[2]:
        gui(p, 1, both, sel=-1, title="first-test.jmx")
        p.d.rounded_rectangle([GX0 + 8, GY0 + 116 + 5 * 50 - 22, GX0 + TW - 8, GY0 + 116 + 6 * 50 + 22], 8, outline=A(RED, 1), width=4)
        pa, da = pop(t, c[0] + 0.8)
        callout(p, "TIMERS ADD UP", 790, 200 + da, RED, pa, 48)
        if t > c[1]:
            for j, (s, col, st) in enumerate([("Constant: 2 s", ORANGE, c[1] + 2.0), ("+ Random: 1 to 3 s", CYAN, c[1] + 4.0), ("= 3 to 5 s EACH request!", RED, c[1] + 6.0)]):
                pj, dj = pop(t, st)
                p.text(s, 440, 320 + j * 80 + dj, 42 if j < 2 else 44, col, BOLD, pj, anchor="lm")
        return
    gui(p, 1, TREE + [(2, "samp", "HTTP Request 2", 1), (2, "timer", "Uniform Random Timer", 1)], sel=6, title="first-test.jmx")
    pa, da = pop(t, c[2] + 0.5)
    p.rr([420, 160 + da, 1150, 400 + da], CARD, pa, r=20, outline=ORANGE, width=4)
    p.text("Timer under the Thread Group", 785, 210 + da, 32, ORANGE, BOLD, pa)
    p.text("runs before EVERY sampler:", 785, 265 + da, 32, WHITE, SEMI, pa)
    p.text("HTTP Request  +  HTTP Request 2", 785, 330 + da, 30, GREEN, MONO, pa)
    if t > c[3]:
        pb, db = pop(t, c[3])
        p.chip("1 timer  ·  check WHERE it sits", 785, 520 + db, 34, GREEN, pb, font=BOLD, fill=(10, 50, 25))

def p11(p, t):
    c = C(11)
    a, dy = pop(t, 0.1)
    p.glow("QUICK QUIZ", 600, 120 + dy, 70, GOLD, a, blur=14)
    qs = [("20 users, ramp-up 60 s. How often does a new user start?", "EVERY 3 SECONDS", CYAN, 0, 1),
          ("10 users, loop count 3, 2 HTTP Requests. How many requests in total?", "10 x 3 x 2 = 60", ORANGE, 2, 3)]
    for j, (q, ans, col, qi, ai) in enumerate(qs):
        pq, dq = pop(t, c[qi])
        y = 210 + j * 250 + dq
        p.rr([70, y, 1130, y + 220], CARD, pq, r=22, outline=col, width=4)
        for m, ln_ in enumerate(p.wrap(q, 36, 1000)): p.text(ln_, 600, y + 45 + m * 46, 36, WHITE, SEMI, pq)
        if t < c[ai] and pq > 0:
            rem = max(0, c[ai] - t); p.text(f"pause & answer  {rem:.0f}", 600, y + 172, 30, MUTED, MONO, pq)
        pa, da = pop(t, c[ai])
        if pa > 0: p.chip(ans, 600, y + 172 + da, 34, col, pa, font=BOLD)

def p12(p, t):
    c = C(12)
    items = ["Ramp-up starts users gradually", "Loops or duration = how long", "Timers add think time", "Timers in one scope add up"]
    for j, s in enumerate(items):
        pj, dj = pop(t, c[0] + 0.4 + j * 1.4)
        y = 120 + j * 72 + dj
        p.check(120, y, 24, pj); p.text(s, 170, y, 36, WHITE, SEMI, pj, anchor="lm")
    pn, dn = pop(t, c[1])
    p.rr([70, 430 + dn, 1130, 560 + dn], (40, 24, 12), pn, r=24, outline=ORANGE, width=4)
    p.text("NEXT: LESSON 5", 600, 465 + dn, 28, ORANGE, MONO, pn)
    p.text("Assertions: a 200 OK can still be WRONG", 600, 522 + dn, 40, WHITE, BOLD, pn)
    ps, ds = pop(t, c[2] + 2.0)
    pul = 1 + 0.04 * math.sin(t * 7)
    w = 260 * pul; h = 50 * pul
    p.rr([600 - w, 640 - h + ds, 600 + w, 640 + h + ds], RED, ps, r=int(h))
    p.text("SUBSCRIBE  ·  CyRukh", 600, 640 + ds, int(40 * pul), WHITE, BOLD, ps)

PANELS = [("realistic users?", p0), ("today's plan", p1), ("Thread Group", p2), ("ramp-up", p3), ("the ramp-up rule", p4),
          ("loop count", p5), ("run for a fixed time", p6), ("think time", p7), ("Constant Timer", p8),
          ("Uniform Random Timer", p9), ("the timer tip", p10), ("quiz", p11), ("recap", p12)]
KEYS = [("Realistic users", [("Not all at once", 0), ("Pauses between clicks", 1), ("Lesson 4", 2)]),
        ("Today", [("Ramp-up", 0), ("Loops or duration", 0), ("Think time with timers", 0), ("Only test what you own", 3)]),
        ("Thread Group fields", [("Number of Threads = users", 1), ("Ramp-up period (seconds)", 1), ("Loop Count", 1)]),
        ("Ramp-up", [("Seconds to start ALL users", 0), ("10 users / 10 s = 1 per s", 1), ("0 = all at once (spike)", 3)]),
        ("The ramp-up rule", [("Gap = ramp-up / threads", 0), ("100 users / 200 s = 2 s", 1), ("Load grows slowly", 2)]),
        ("Loop Count", [("Repeats per user", 0), ("10 x 5 x 1 = 50 requests", 1)]),
        ("Run for a fixed time", [("Loop Count: Infinite", 0), ("Specify Thread lifetime", 1), ("Duration 300 s = 5 min", 1)]),
        ("Think time", [("Default: no pause", 0), ("Timers add pauses", 1), ("No pause = harder load", 2)]),
        ("Constant Timer", [("Add > Timer > Constant Timer", 0), ("Thread Delay 2000 ms", 1)]),
        ("Uniform Random Timer", [("Offset 1000 + random max 2000", 0), ("Pause: 1 to 3 s", 1), ("Not in response time", 3)]),
        ("The timer tip", [("Timers in one scope add up", 0), ("2 s + 1-3 s = 3-5 s", 1), ("Runs before every sampler", 2)]),
        ("Test yourself", [("60 s / 20 users = 3 s", 1), ("10 x 3 x 2 = 60 requests", 3)]),
        ("Lesson 4 done!", [("Next: assertions", 1), ("Subscribe to CyRukh", 2)])]
PARTS = ["Hook", "Plan", "Fields", "Ramp-up", "Rule", "Loops", "Duration", "Think", "Constant", "Random", "Tip", "Quiz", "Recap"]

if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 4 · REALISTIC USERS", PARTS)
