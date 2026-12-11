import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lesson2"))
from jm_engine import *
from lesson2 import gui, form, menus, callout, user_icon, GX0, GY0, GX1, GY1, TREE_W, DK, MID, BORD, LT

def C(i): return CUES[i]
VALS = [200, 210, 220, 230, 240, 250, 260, 270, 280, 3000]   # example response times (ms), sorted
BX0, BASE, BW, BSP, BH = 150, 640, 70, 96, 440

def bars(p, t, st=0.0, a=1.0, hi=None, dim=None, slow_red=True, labels=True):
    """bar chart of VALS; bars grow in from st. hi: set of indexes to highlight (gold), dim: set to fade."""
    if a <= 0.01: return
    p.d.line([(BX0 - 40, BASE), (BX0 + 10 * BSP, BASE)], fill=A(LINE, a), width=3)
    for j, v in enumerate(VALS):
        g = ease((t - st - j * 0.08) / 0.4)
        h = max(6, BH * v / 3000) * g
        x = BX0 + j * BSP
        col = RED if (j == 9 and slow_red) else GREEN
        if hi and j in hi: col = GOLD
        aa = a * (0.3 if dim and j in dim else 1)
        p.d.rounded_rectangle([x, BASE - h, x + BW, BASE], 6, fill=A(col, aa))
        if labels and g > 0.5: p.text(str(v), x + BW / 2, BASE - h - 20, 22, WHITE, MONO, aa)
        p.text(f"#{j + 1}", x + BW / 2, BASE + 24, 20, MUTED, MONOR, aa)
    p.text("ms", BX0 - 70, BASE - 10, 20, MUTED, MONOR, a)

def hline(p, val, col, a, label, x_lab=None):
    if a <= 0.01: return
    y = BASE - BH * val / 3000
    x = BX0 - 30
    while x < BX0 + 10 * BSP - 20:
        p.d.line([(x, y), (x + 22, y)], fill=A(col, a), width=4); x += 36
    p.chip(label, x_lab or 800, min(y - 36, BASE - 125), 28, col, a, font=BOLD, fill=(col[0] // 5, col[1] // 5, col[2] // 5))

def table(p, a, x0, y0, cols, vals, wd, hi=(), size=19, vsize=22):
    x = x0
    for j, (cn, vv, w) in enumerate(zip(cols, vals, wd)):
        on = j in hi
        p.rr([x, y0, x + w - 4, y0 + 50], (255, 214, 170) if on else (226, 229, 236), a, r=4)
        p.text(cn, x + w / 2 - 2, y0 + 25, size, DK, SEMI, a)
        p.rr([x, y0 + 56, x + w - 4, y0 + 106], (255, 246, 236) if on else (255, 255, 255), a, r=4, outline=ORANGE if on else BORD, width=3 if on else 1)
        p.text(vv, x + w / 2 - 2, y0 + 81, vsize if j else 18, DK, MONO, a)
        x += w

BASE_TREE = [(0, "plan", "first-test", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
             (2, "lis", "View Results Tree", 1), (2, "lis", "Summary Report", 1)]

# ---------------- panels ----------------
def p0(p, t):
    c = C(0)
    if t < c[1]:
        a, dy = pop(t, 0.4)
        p.rr([250, 150 + dy, 950, 470 + dy], CARD, a, r=28, outline=GREEN, width=5)
        p.text("AVERAGE RESPONSE TIME", 600, 210 + dy, 30, MUTED, MONO, a)
        p.glow("516 ms", 600, 320 + dy, 120, GREEN, a, blur=18)
        p.text("about half a second", 600, 420 + dy, 32, WHITE, SEMI, a)
        pb, db = pop(t, c[0] + 3.6)
        p.glow("Great... right?", 600, 580 + db, 64, GOLD, pb, blur=14)
    elif t < c[2]:
        bars(p, t, c[1] + 0.2)
        pr, dr = pop(t, c[1] + 4.5)
        if pr > 0: p.chip("9 users ~0.25 s", 450, 170 + dr, 30, GREEN, pr, font=BOLD, fill=(10, 50, 25))
        pq, dq = pop(t, c[1] + 6.5)
        if pq > 0: p.chip("1 user: 3 SECONDS", 860, 120 + dq, 30, RED, pq, font=BOLD, fill=(60, 14, 20))
    else:
        ti = clamp((t - c[2]) / 0.4)
        p.rr([0, 60, PW, PH], PANEL, ti, r=0)
        p.chip("LESSON 3", 600, 150, 34, ORANGE, ti, fill=(60, 30, 10))
        p.glow("Read results", 600, 290, 110, WHITE, ti, blur=16)
        p.glow("like a PRO", 600, 420, 120, ORANGE, ti, blur=22)
        for j, (s, col) in enumerate([("MEDIAN", CYAN), ("90% LINE", GOLD), ("ERROR %", RED)]):
            pj, dj = pop(t, c[2] + 1.5 + j * 0.5)
            p.chip(s, 330 + j * 270, 570 + dj, 34, col, pj * ti, font=BOLD)

TODAY = [("SUMMARY", CYAN), ("AGGREGATE", PURPLE), ("AVERAGE", GOLD), ("PERCENTILES", ORANGE), ("ERRORS", RED)]
def p1(p, t):
    c = C(1)
    if t < c[2]:
        p.text("TODAY", 600, 110, 28, MUTED, MONO)
        for j, (s, col) in enumerate(TODAY):
            pj, dj = pop(t, c[0] + 1.0 + j * 1.2)
            x = 140 + j * 230; y = 240 + dj
            p.rr([x - 105, y - 70, x + 105, y + 70], CARD, pj, r=20, outline=col, width=4)
            p.text(str(j + 1), x, y - 30, 34, col, BOLD, pj)
            for m, ln_ in enumerate(p.wrap(s, 24, 190, MONO)): p.text(ln_, x, y + 10 + m * 30, 24, WHITE, MONO, pj)
        pb, db = pop(t, c[1])
        p.rr([140, 430 + db, 1060, 620 + db], (40, 24, 12), pb, r=24, outline=ORANGE, width=4)
        p.text("STAY TILL THE END", 600, 480 + db, 28, ORANGE, MONO, pb)
        p.text("which numbers go in your test REPORT", 600, 550 + db, 40, WHITE, BOLD, pb)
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

SUM_COLS = ["Label", "# Samples", "Average", "Min", "Max", "Std. Dev.", "Error %", "Throughput"]
SUM_VALS = ["HTTP Request", "10", "516", "200", "3000", "828.36", "0.00%", "1.0/sec"]
SUM_WD = [180, 130, 115, 80, 90, 125, 110, 140]
def p2(p, t):
    c = C(2)
    a = 1
    p.rr([30, 78, 1170, 704], LT, a, r=12, outline=(160, 164, 176), width=3)
    p.text("Summary Report", 70, 140, 34, DK, BOLD, a, anchor="lm")
    p.chip("example numbers", 1010, 140, 22, PURPLE, a, fill=(40, 30, 60))
    hi = set(); d_ = t
    if c[1] <= t < c[2]: hi = {1} if t < c[1] + 2.0 else {2, 3, 4}
    elif t >= c[2]:
        u = t - c[2]
        hi = {5} if u < 3.0 else ({6} if u < 5.2 else {7})
    elif t < c[1]: hi = {0} if t > c[0] + 2.4 else set()
    table(p, a, 50, 190, SUM_COLS, SUM_VALS, SUM_WD, hi)
    expl = {0: ("one row per request name", CYAN), 1: ("how many requests ran", CYAN), 2: ("response times, in ms", GOLD),
            5: ("how SPREAD OUT the times are", PURPLE), 6: ("share of requests that FAILED", RED), 7: ("requests per second (or /min)", GREEN)}
    k = min(hi) if hi else None
    if k is not None and k in expl:
        s, col = expl[k]
        p.chip(s, 600, 420, 36, col, 1, font=BOLD, fill=(col[0] // 5, col[1] // 5, col[2] // 5))
    if t > c[2] + 1:
        pn, dn = pop(t, c[2] + 1)
        p.text("ms = milliseconds  ·  1000 ms = 1 second", 600, 560 + dn, 28, MID, SEMI, pn)

AGG_COLS = ["Label", "#Samp", "Avg", "Median", "90%", "95%", "99%", "Min", "Max", "Err %", "Thrpt"]
AGG_VALS = ["HTTP Req", "10", "516", "240", "280", "3000", "3000", "200", "3000", "0.00%", "1.0/s"]
AGG_WD = [130, 90, 80, 110, 90, 90, 90, 80, 90, 105, 105]
def p3(p, t):
    c = C(3)
    if t < c[1]:
        ag = clamp((t - c[0] - 5.4) / 0.3)
        gui(p, 1, BASE_TREE + [(2, "lis", "Aggregate Report", ag)], sel=5 if ag > .5 else 1, title="first-test.jmx")
        menus(p, 1 - ag, 180, GY0 + 190, [(["Add", "Add Think Times", "Cut", "Copy"], 0),
                                     (["Sampler", "Logic Controller", "Config Element", "Listener", "Timer"], 3),
                                     (["View Results Tree", "Summary Report", "Aggregate Report", "Graph Results"], 2)], t, c[0] + 1.4, 1.1)
        return
    p.rr([30, 78, 1170, 704], LT, 1, r=12, outline=(160, 164, 176), width=3)
    p.text("Aggregate Report", 70, 140, 34, DK, BOLD, 1, anchor="lm")
    p.chip("example numbers", 1010, 140, 22, PURPLE, 1, fill=(40, 30, 60))
    new = clamp((t - c[1] - 2.5) / 0.3)
    table(p, 1, 50, 190, AGG_COLS, AGG_VALS, AGG_WD, hi={3, 4, 5, 6} if new > 0.5 else set(), size=18, vsize=20)
    if new > 0:
        p.chip("NEW: Median + 90% / 95% / 99% lines", 600, 420, 34, ORANGE, new, font=BOLD, fill=(60, 30, 10))
    if len(c) > 2 and t > c[2]:
        pq, dq = pop(t, c[2])
        p.glow("what do they MEAN?", 600, 560 + dq, 60, GOLD, pq, blur=12)

def p4(p, t):
    c = C(4)
    p.text("EXAMPLE: 10 RESPONSE TIMES (sorted)", 600, 110, 28, MUTED, MONO)
    nine = clamp((t - c[0] - 0.8) / 0.3)
    show_slow = t > c[1]
    for j in range(9):
        pass
    bars(p, t, c[0] + 0.8, 1, dim=None if show_slow else {9}, slow_red=True, labels=True)
    if not show_slow:
        p.rr([BX0 + 9 * BSP - 6, 150, BX0 + 9 * BSP + BW + 6, BASE], PANEL, 1, r=6)
        p.text("?", BX0 + 9 * BSP + BW / 2, 420, 60, MUTED, BOLD)
    pb, db = pop(t, c[0] + 5.5)
    p.chip("9 requests: 200 to 280 ms", 500, 220 + db, 30, GREEN, pb, font=BOLD, fill=(10, 50, 25))
    if show_slow:
        pr, dr = pop(t, c[1] + 1.8)
        p.chip("3000 ms = 3 s", 790, 300 + dr, 30, RED, pr, font=BOLD, fill=(60, 14, 20))
    if len(c) > 2 and t > c[2]:
        ps, ds = pop(t, c[2])
        p.glow("ONE slow user", 480, 400 + ds, 56, RED, ps, blur=12)

def p5(p, t):
    c = C(5)
    p.text("AVERAGE = sum / count", 600, 110, 30, MUTED, MONO)
    bars(p, 99, 0, 1)
    pa = clamp((t - c[0] - 2.5) / 0.4)
    if t < c[0] + 5.5 and pa > 0:
        p.chip("5160 / 10 = 516 ms", 450, 200, 34, GOLD, pa, font=BOLD, fill=(60, 45, 10))
    hline(p, 516, GOLD, clamp((t - c[0] - 4.5) / 0.4), "AVERAGE 516 ms", 520)
    if t > c[1]:
        pn, dn = pop(t, c[1] + 0.8)
        y = BASE - BH * 516 / 3000
        for j in range(9):
            x = BX0 + j * BSP + BW / 2
            p.d.line([(x, y + 8), (x, BASE - BH * VALS[j] / 3000 - 40)], fill=A(MUTED, pn * 0.6), width=2)
        p.chip("nobody waited 516 ms", 500, 380 + dn, 30, WHITE, pn, font=BOLD, fill=(40, 40, 56))
    if len(c) > 2 and t > c[2]:
        ps, ds = pop(t, c[2])
        p.glow("describes NOBODY", 520, 300 + ds, 64, RED, ps, blur=14)

def p6(p, t):
    c = C(6)
    p.text("MEDIAN = the middle value (sorted)", 600, 110, 30, MUTED, MONO)
    hi = {4, 5} if t > c[0] + 4.0 else None
    bars(p, 99, 0, 1, hi=hi)
    if t > c[0] + 4.0:
        pm, dm = pop(t, c[0] + 4.0)
        x = BX0 + 5 * BSP - (BSP - BW) / 2
        p.d.line([(x, 160), (x, BASE)], fill=A(CYAN, pm), width=4)
        p.chip("middle", x, 150 + dm, 26, CYAN, pm, font=BOLD, fill=(10, 40, 50))
    hline(p, 240, CYAN, clamp((t - c[0] - 6.2) / 0.4), "MEDIAN ≈ 240 ms", 500)
    if t > c[1]:
        ph, dh = pop(t, c[1] + 0.3)
        p.chip("half faster  ·  half slower", 470, 250 + dh, 30, CYAN, ph, font=BOLD, fill=(10, 40, 50))
        pk, dk = pop(t, c[1] + 3.0)
        p.chip("the slow one can't drag it up", 500, 330 + dk, 30, GREEN, pk, font=BOLD, fill=(10, 50, 25))

def p7(p, t):
    c = C(7)
    p.text("PERCENTILE LINES", 600, 110, 30, MUTED, MONO)
    bars(p, 99, 0, 1, hi=set(range(9)) if t < c[1] and t > c[0] + 3 else None)
    if t > c[0] + 3:
        pb, db = pop(t, c[0] + 3)
        x0, x1 = BX0 - 6, BX0 + 8 * BSP + BW + 6
        y = BASE + 52
        p.d.line([(x0, y), (x1, y)], fill=A(GOLD, pb), width=4)
        p.d.line([(x0, y - 14), (x0, y)], fill=A(GOLD, pb), width=4); p.d.line([(x1, y - 14), (x1, y)], fill=A(GOLD, pb), width=4)
        p.chip("90% of requests", (x0 + x1) / 2, y + 8, 20, GOLD, pb, font=BOLD, fill=(60, 45, 10))
    hline(p, 280, GOLD, clamp((t - c[0] - 5.5) / 0.4), "90% LINE = 280 ms", 480)
    if t > c[1]:
        pr, dr = pop(t, c[1] + 2.0)
        p.chip("95% + 99% LINES = 3000 ms", 700, 200 + dr, 30, RED, pr, font=BOLD, fill=(60, 14, 20))
    if len(c) > 2 and t > c[2]:
        ps, ds = pop(t, c[2])
        p.glow("1 in 10 waited 3 s", 470, 300 + ds, 56, WHITE, ps, blur=12)

def p8(p, t):
    c = C(8)
    for j, (h, sub, col, st) in enumerate([("THROUGHPUT", "requests per second", GREEN, c[0] + 0.3), ("ERROR %", "how many FAILED", RED, c[1] + 0.3)]):
        pj, dj = pop(t, st)
        x0 = 70 + j * 545; y0 = 110 + dj
        p.rr([x0, y0, x0 + 515, y0 + 280], CARD, pj, r=24, outline=col, width=4)
        p.text(h, x0 + 257, y0 + 60, 44, col, BOLD, pj)
        p.text(sub, x0 + 257, y0 + 120, 32, WHITE, SEMI, pj)
        if j == 0:
            for k in range(6):
                u = ((t * 0.9 + k / 6) % 1)
                p.d.ellipse([x0 + 60 + u * 390 - 10, y0 + 200 - 10, x0 + 60 + u * 390 + 10, y0 + 200 + 10], fill=A(GREEN, pj))
            p.text(">", x0 + 470, y0 + 200, 40, GREEN, BOLD, pj)
        else:
            for k in range(10):
                x = x0 + 70 + k * 40
                if k in (3, 7): p.cross(x, y0 + 205, 12, pj, wd=5)
                else: p.check(x, y0 + 205, 14, pj)
    if len(c) > 2 and t > c[2]:
        pa, da = pop(t, c[2])
        p.rr([150, 430 + da, 1050, 510 + da], (40, 24, 12), pa, r=20, outline=ORANGE, width=3)
        p.text("1. check ERRORS   >   2. then the TIMES", 600, 470 + da, 36, WHITE, BOLD, pa)
    if len(c) > 3 and t > c[3]:
        pb, db = pop(t, c[3] + 1.2)
        p.rr([150, 540 + db, 1050, 640 + db], (20, 30, 50), pb, r=20, outline=CYAN, width=3)
        p.text("10 requests are too few: run longer, more samples", 600, 590 + db, 32, CYAN, BOLD, pb)

def p9(p, t):
    c = C(9)
    p.rr([90, 90, 1110, 690], (246, 247, 250), 1, r=18, outline=(180, 184, 196), width=3)
    p.text("TEST REPORT", 140, 140, 32, DK, BOLD, 1, anchor="lm")
    pa, da = pop(t, c[0] + 1.0)
    p.text("Average: 516 ms", 140, 220 + da, 36, MID, MONO, pa, anchor="lm")
    if t > c[0] + 3.0:
        ps = clamp((t - c[0] - 3.0) / 0.3)
        p.d.line([(130, 222 + da), (130 + (F(MONO, 36).getlength("Average: 516 ms") + 20) * ps, 222 + da)], fill=A(RED, 1), width=6)
        p.chip("not just the average", 780, 220, 26, RED, ps, font=BOLD, fill=(60, 14, 20))
    items = ["90% or 95% line", "Error %", "Throughput", "number of users"]
    if t > c[1] and t < c[2]:
        for j, s in enumerate(items):
            pj, dj = pop(t, c[1] + 0.8 + j * 1.3)
            y = 310 + j * 80 + dj
            p.check(160, y, 22, pj); p.text(s, 200, y, 38, DK, SEMI, pj, anchor="lm")
    if t >= c[2]:
        pq, dq = pop(t, c[2])
        p.rr([130, 290 + dq, 1070, 560 + dq], (14, 60, 30), pq, r=20, outline=GREEN, width=4)
        lines = ["\"With 10 users, 95% of requests", "took under 1 second,", "with 0% errors.\""]
        for m, ln_ in enumerate(lines): p.text(ln_, 600, 350 + m * 70 + dq, 42, WHITE, BOLD, pq)
        if len(c) > 3 and t > c[3]:
            pm, dm = pop(t, c[3])
            p.chip("manager-friendly!", 600, 630 + dm, 32, ORANGE, pm, font=BOLD, fill=(60, 30, 10))

def p10(p, t):
    c = C(10)
    a, dy = pop(t, 0.1)
    p.glow("QUICK QUIZ", 600, 120 + dy, 70, GOLD, a, blur=14)
    qs = [("9 requests: 200 ms, 1 request: 3 s. Which shows the slow user: Median or 99% Line?", "THE 99% LINE", CYAN, 0, 1),
          ("Error % = 5. Is that good news?", "NO: 5 IN 100 FAILED", RED, 2, 3)]
    for j, (q, ans, col, qi, ai) in enumerate(qs):
        pq, dq = pop(t, c[qi])
        y = 210 + j * 250 + dq
        p.rr([70, y, 1130, y + 220], CARD, pq, r=22, outline=col, width=4)
        for m, ln_ in enumerate(p.wrap(q, 36, 1000)): p.text(ln_, 600, y + 45 + m * 46, 36, WHITE, SEMI, pq)
        if t < c[ai] and pq > 0:
            rem = max(0, c[ai] - t); p.text(f"pause & answer  {rem:.0f}", 600, y + 172, 30, MUTED, MONO, pq)
        pa, da = pop(t, c[ai])
        if pa > 0: p.chip(ans, 600, y + 172 + da, 34, col, pa, font=BOLD)

def p11(p, t):
    c = C(11)
    items = ["Averages hide slow users", "Median = the middle", "Percentile lines = the slow ones", "Always check Error % first"]
    for j, s in enumerate(items):
        pj, dj = pop(t, c[0] + 0.4 + j * 1.4)
        y = 120 + j * 72 + dj
        p.check(120, y, 24, pj); p.text(s, 170, y, 36, WHITE, SEMI, pj, anchor="lm")
    pn, dn = pop(t, c[1])
    p.rr([70, 430 + dn, 1130, 560 + dn], (40, 24, 12), pn, r=24, outline=ORANGE, width=4)
    p.text("NEXT: LESSON 4", 600, 465 + dn, 28, ORANGE, MONO, pn)
    p.text("Realistic users: ramp-up, loops, THINK TIME", 600, 522 + dn, 40, WHITE, BOLD, pn)
    ps, ds = pop(t, c[2] + 2.0)
    pul = 1 + 0.04 * math.sin(t * 7)
    w = 260 * pul; h = 50 * pul
    p.rr([600 - w, 640 - h + ds, 600 + w, 640 + h + ds], RED, ps, r=int(h))
    p.text("SUBSCRIBE  ·  CyRukh", 600, 640 + ds, int(40 * pul), WHITE, BOLD, ps)

PANELS = [("results: what do they mean?", p0), ("today's plan", p1), ("Summary Report", p2), ("Aggregate Report", p3),
          ("an example: 10 response times", p4), ("average", p5), ("median", p6), ("percentile lines", p7),
          ("throughput + errors", p8), ("the report tip", p9), ("quiz", p10), ("recap", p11)]
KEYS = [("Why averages lie", [("9 users fast, 1 user 3 s", 1), ("Lesson 3: read results", 2)]),
        ("Today", [("Summary + Aggregate Report", 0), ("Avg, median, percentiles", 0), ("Only test what you own", 3)]),
        ("Summary Report", [("# Samples, Average, Min, Max", 1), ("Std. Dev. = spread", 2), ("Error %, Throughput", 2)]),
        ("Aggregate Report", [("Add > Listener > Aggregate Report", 0), ("+ Median", 1), ("+ 90% / 95% / 99% lines", 1)]),
        ("Example data", [("9 requests: 200-280 ms", 0), ("1 request: 3000 ms", 1)]),
        ("Average", [("Sum / count = 516 ms", 0), ("Describes nobody here", 1)]),
        ("Median", [("Middle of the sorted times", 0), ("About 240 ms here", 0), ("Slow outliers can't drag it", 1)]),
        ("Percentile lines", [("90% took no more than 280 ms", 0), ("95% / 99% = 3000 ms", 1), ("Shows your slowest users", 2)]),
        ("Throughput + Error %", [("Requests per second", 0), ("Error % = failed share", 1), ("Errors first, then times", 2)]),
        ("What to report", [("Not just the average", 0), ("90/95% line + Error %", 1), ("Throughput + no. of users", 1)]),
        ("Test yourself", [("99% line shows slow users", 1), ("5% errors = 5 in 100 failed", 3)]),
        ("Lesson 3 done!", [("Next: realistic users", 1), ("Subscribe to CyRukh", 2)])]
PARTS = ["Hook", "Plan", "Summary", "Aggregate", "Example", "Average", "Median", "Percentiles", "Errors", "Tip", "Quiz", "Recap"]

if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 3 · READ RESULTS LIKE A PRO", PARTS)
