import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *

def C(i): return CUES[i]
def L(i, k): return LINES[i][k]

def user_icon(p, x, y, r, col, a=1.0):
    if a <= 0.01: return
    p.d.ellipse([x - r * .45, y - r, x + r * .45, y - r * .1], fill=A(col, a))
    p.d.pieslice([x - r * .8, y - r * .05, x + r * .8, y + r * 1.4], 180, 360, fill=A(col, a))

def server(p, x, y, s, a, col=CYAN, bad=0.0):
    for k in range(3):
        yy = y - 80 * s + k * 58 * s
        p.rr([x - 80 * s, yy, x + 80 * s, yy + 48 * s], (30, 36, 52), a, r=10, outline=RED if bad > .5 else col, width=4)
        p.d.ellipse([x + 46 * s, yy + 17 * s, x + 60 * s, yy + 31 * s], fill=A(RED if bad > .5 else GREEN, a))
        for j in range(3): p.d.line([(x - 60 * s, yy + 14 * s + j * 10 * s), (x + 10 * s, yy + 14 * s + j * 10 * s)], fill=A((90, 100, 130), a), width=3)

def typed(s, t, st, cps=22): return s[: max(0, int((t - st) * cps))]

# ---------------- panels ----------------
def p0(p, t):
    c = C(0)
    # live dashboard: users ramp, response time explodes
    x0, y0, x1, y1 = 90, 110, 1110, 560
    p.text("LAUNCH DAY  ·  LIVE", 90, 92, 24, RED if t < c[2] else MUTED, MONO, anchor="lm")
    for k in range(5): p.d.line([(x0, y0 + k * 110), (x1, y0 + k * 110)], fill=A(LINE, 1), width=2)
    u = clamp((t - 0.3) / 3.0)
    pts_u = [(x0 + (x1 - x0) * v / 40, y1 - (y1 - y0) * min(1, (v / 40) ** 0.7) * 0.85) for v in range(int(40 * u) + 1)]
    if len(pts_u) > 1: p.d.line(pts_u, fill=A(CYAN, 1), width=6)
    pts_r = []
    for v in range(int(40 * u) + 1):
        x = v / 40; r = 0.08 + (0 if x < 0.6 else (x - 0.6) ** 2 * 5.5)
        pts_r.append((x0 + (x1 - x0) * x, y1 - (y1 - y0) * min(r, 1)))
    if len(pts_r) > 1: p.d.line(pts_r, fill=A(RED, 1), width=6)
    users = int(1000 * min(1, u ** 0.7 * 1.05))
    p.chip(f"USERS {users:,}", 280, 640, 30, CYAN)
    p.chip("RESPONSE TIME", 640, 640, 30, RED)
    fz = clamp((t - 2.6) / 0.3) * (1 - clamp((t - c[2] + 0.2) / 0.3))
    if fz > 0:
        p.rr([330, 240, 870, 400], (60, 14, 22), fz, r=22, outline=RED, width=5)
        p.text("APP NOT RESPONDING", 600, 300, 44, WHITE, BOLD, fz)
        p.text("timeout after 30 s", 600, 355, 28, (255, 170, 170), MONO, fz)
    ti = clamp((t - c[2]) / 0.4)
    if ti > 0:
        p.rr([0, 60, PW, PH], PANEL, ti, r=0)
        p.glow("JMeter", 600, 260, 140, ORANGE, ti, blur=22)
        p.text("from ZERO", 600, 390, 70, WHITE, BOLD, ti)
        p.chip("LESSON 1  ·  WHAT IS JMETER + INSTALL", 600, 500, 30, CYAN, ti)
        for j in range(5):
            pj = clamp((t - c[2] - 0.6 - j * 0.15) / 0.3)
            user_icon(p, 400 + j * 100, 640, 30, ORANGE if j % 2 else CYAN, pj * ti)

def p1(p, t):
    c = C(1)
    a, dy = pop(t, c[0] + 0.6)
    p.glow("FREE", 330, 200 + dy, 150, GREEN, a, blur=22)
    p.glow("OPEN SOURCE", 820, 200 + dy, 84, WHITE, a, blur=14)
    p.text("by the Apache Software Foundation", 600, 300 + dy, 32, MUTED, SEMI, a)
    chips = [("$0 LICENSE", GREEN), ("NO TRIAL", GREEN), ("WINDOWS · MAC · LINUX", CYAN)]
    for j, (s, col) in enumerate(chips):
        pj, dj = pop(t, c[1] + 0.2 + j * 0.5)
        p.chip(s, [230, 520, 900][j], 380 + dj, 28, col, pj)
    # roadmap
    pr = ease((t - c[3] + 0.3) / 0.6) if len(c) > 3 else 0
    steps = ["Install", "First test", "Results", "Real users", "CLI + report"]
    if pr > 0:
        y = 560
        p.d.line([(140, y), (140 + 920 * pr, y)], fill=A(ORANGE, 1), width=8)
        for j, s in enumerate(steps):
            x = 140 + j * 230; on = pr * 4.0 >= j
            p.d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=A(ORANGE if j == 0 else PANEL, on), outline=A(ORANGE, on), width=5)
            p.text(str(j + 1), x, y, 28, BG if j == 0 else ORANGE, BOLD, on)
            p.text(s, x, y + 60, 28, WHITE if j == 0 else MUTED, SEMI, on)
        p.text("YOUR PATH", 600, 480, 26, ORANGE, MONO, pr)

def p2(p, t):
    c = C(2)
    for j, (q, col, li) in enumerate([("Functional test", CYAN, 0), ("Performance test", ORANGE, 1)]):
        pj, dj = pop(t, c[li] + 0.3)
        x0 = 70 + j * 545
        p.rr([x0, 90 + dj, x0 + 515, 300 + dj], CARD, pj, r=24, outline=col, width=4)
        p.text(q.upper(), x0 + 257, 135 + dj, 28, col, MONO, pj)
        p.text("Does it work?" if j == 0 else "Still FAST with", x0 + 257, 200 + dj, 42, WHITE, BOLD, pj)
        p.text("" if j == 0 else "1,000 users at once?", x0 + 257, 255 + dj, 42, WHITE, BOLD, pj)
        if j == 0: p.check(x0 + 257, 260 + dj, 24, pj)
        else:
            for k in range(7): user_icon(p, x0 + 80 + k * 60, 340 + dj, 16, ORANGE, pj * 0.6)
    ms = [("RESPONSE TIME", "ms", CYAN, 2), ("THROUGHPUT", "req / sec", GREEN, 3), ("ERROR RATE", "%", RED, 4)]
    for j, (lab, unit, col, li) in enumerate(ms):
        pj, dj = pop(t, c[li])
        cx = 220 + j * 380; cy = 560 + dj
        p.rr([cx - 170, cy - 150, cx + 170, cy + 130], CARD, pj, r=22, outline=col, width=4)
        p.text(lab, cx, cy - 115, 26, col, MONO, pj)
        v = ease((t - c[li] - 0.2) / 1.2)
        val = [f"{int(180 + 140 * v)}", f"{int(250 * v)}", f"{0.4 * v:.1f}"][j]
        p.text(val, cx, cy - 20, 76, WHITE, BOLD, pj)
        p.text(unit, cx, cy + 50, 30, MUTED, SEMI, pj)
        if j == 0:
            p.d.arc([cx - 60, cy + 70, cx + 60, cy + 190], 200, 200 + 140 * v, fill=A(col, pj), width=6)

def mini(p, x0, y0, w, h, kind, a, t, col):
    p.rr([x0, y0, x0 + w, y0 + h], CARD, a, r=20, outline=col, width=4)
    gx0, gy0, gx1, gy1 = x0 + 30, y0 + 80, x0 + w - 30, y0 + h - 30
    p.d.line([(gx0, gy1), (gx1, gy1)], fill=A(LINE, a), width=3); p.d.line([(gx0, gy0), (gx0, gy1)], fill=A(LINE, a), width=3)
    u = clamp(t / 1.6); pts = []
    for k in range(int(60 * u) + 1):
        x = k / 60
        if kind == "load": y = min(1, x / 0.3) * 0.55
        elif kind == "stress": y = min(1, (int(x * 6) + 1) / 6.5)
        elif kind == "spike": y = 0.2 + (0.75 if 0.45 < x < 0.6 else 0)
        else: y = min(1, x / 0.15) * 0.5
        pts.append((gx0 + (gx1 - gx0) * x, gy1 - (gy1 - gy0) * y))
    if len(pts) > 1: p.d.line(pts, fill=A(col, a), width=6)
    if kind == "stress" and u >= 1: p.cross(gx1 - 20, gy0 + 10, 16, a)
    if kind == "soak" and a > 0:
        cx, cy = gx1 - 30, gy0 + 20
        p.d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=A(col, a), width=4)
        ang = t * 3; p.d.line([(cx, cy), (cx + 15 * math.cos(ang), cy + 15 * math.sin(ang))], fill=A(col, a), width=4)

def p3(p, t):
    c = C(3)
    p.text("users over time", 600, 92, 26, MUTED, MONO)
    kinds = [("LOAD", "load", CYAN, 1), ("STRESS", "stress", RED, 2), ("SPIKE", "spike", GOLD, 3), ("ENDURANCE", "soak", GREEN, 4)]
    for j, (lab, kind, col, li) in enumerate(kinds):
        pj, dj = pop(t, c[li])
        x0 = 70 + (j % 2) * 545; y0 = 120 + (j // 2) * 300 + dj
        mini(p, x0, y0, 515, 280, kind, pj, t - c[li], col)
        p.text(lab, x0 + 30, y0 + 42, 32, col, BOLD, pj, anchor="lm")
        sub = ["expected users", "until it breaks", "sudden jump", "hours (soak)"][j]
        p.text(sub, x0 + 485, y0 + 42, 26, MUTED, SEMI, pj, anchor="rm")

def p4(p, t):
    c = C(4)
    # laptop with JMeter
    a, dy = pop(t, c[0] + 0.2)
    p.rr([90, 200 + dy, 390, 400 + dy], (30, 34, 48), a, r=14, outline=ORANGE, width=5)
    p.text("JMeter", 240, 300 + dy, 44, ORANGE, BOLD, a)
    p.d.polygon([(60, 400 + dy), (420, 400 + dy), (450, 440 + dy), (30, 440 + dy)], fill=A((60, 66, 86), a))
    server(p, 1000, 300, 1.2, a, CYAN)
    p.text("your app / API", 1000, 430, 26, MUTED, SEMI, a)
    n = 8
    for k in range(n):
        st = c[0] + 1.2 + k * 0.25
        if t < st: continue
        yy = 140 + k * 46
        user_icon(p, 500, yy + 20, 16, ORANGE if k % 2 else CYAN, a)
        u = ((t - st) * 0.8) % 1
        x = 540 + 330 * u
        p.d.line([(540, yy + 14), (880, 300)], fill=A(LINE, a * 0.6), width=2)
        p.d.ellipse([x - 7, yy + 14 + (300 - yy - 14) * u - 7, x + 7, yy + 14 + (300 - yy - 14) * u + 7], fill=A(ORANGE if k % 2 else CYAN, a))
    p.text("1 virtual user = 1 thread", 600, 540 if t < c[1] else 900, 34, WHITE, BOLD, a * (1 - clamp((t - c[1]) / 0.3)))
    # protocols
    pc, dc = pop(t, c[1] + 0.2)
    if t < c[2]:
        for j, s in enumerate(["WEBSITES", "REST APIs", "DATABASES", "AND MORE"]):
            pj, dj = pop(t, c[1] + 0.3 + j * 0.35)
            p.chip(s, 170 + j * 290, 560 + dj, 28, [CYAN, GREEN, GOLD, MUTED][j], pj)
        pj, dj = pop(t, c[1] + 3.2)
        p.text("built with Java  →  Windows · Mac · Linux", 600, 650 + dj, 30, MUTED, SEMI, pj)
    else:
        pb, db = pop(t, c[2])
        p.rr([140, 500 + db, 1060, 690 + db], (44, 18, 24), pb, r=22, outline=RED, width=4)
        p.text("JMeter is NOT a browser", 600, 545 + db, 42, WHITE, BOLD, pb)
        p.check(210, 625 + db, 20, pb); p.text("sends requests", 245, 625 + db, 30, GREEN, SEMI, pb, anchor="lm")
        p.cross(530, 625 + db, 14, pb, wd=7); p.text("no page drawing, no JavaScript", 560, 625 + db, 30, RED, SEMI, pb, anchor="lm")

TREE_ICONS = {"plan": GOLD, "tg": CYAN, "samp": GREEN, "lis": PURPLE}
def tree(p, x, y, items, t):
    for (lvl, kind, label, st) in items:
        a = clamp((t - st) / 0.3)
        if a <= 0: continue
        xx = x + lvl * 40
        if lvl: p.d.line([(xx - 24, y - 20), (xx - 24, y), (xx - 6, y)], fill=A(LINE, a), width=2)
        p.d.rounded_rectangle([xx, y - 13, xx + 26, y + 13], 6, fill=A(TREE_ICONS[kind], a))
        p.text(label, xx + 40, y, 28, WHITE, SEMI, a, anchor="lm"); y += 56
    return y

def p5(p, t):
    c = C(5)
    # left: JMeter-style tree
    p.rr([30, 80, 470, 700], (18, 20, 28), 1, r=16, outline=LINE, width=2)
    p.text("TEST TREE", 60, 112, 22, MUTED, MONO, anchor="lm")
    tree(p, 60, 170, [(0, "plan", "Test Plan", c[1]), (1, "tg", "Thread Group", c[2]), (2, "samp", "HTTP Request", c[3]), (2, "lis", "View Results Tree", c[4])], t)
    k = active(5, t)
    analog = {1: ("RECIPE BOOK", "Everything in your test", GOLD), 2: ("THE GUESTS", "Users · arrival speed · repeats", CYAN),
              3: ("THE ORDER", "e.g. HTTP request to /login", GREEN), 4: ("WAITER'S NOTEBOOK", "time taken · failures", PURPLE)}
    if k <= 0:
        a, dy = pop(t, 0.2)
        p.glow("A JMeter test", 835, 330 + dy, 64, WHITE, a, blur=12)
        p.text("= a restaurant", 835, 420 + dy, 48, ORANGE, BOLD, a)
        return
    lab, sub, col = analog[k]
    a, dy = pop(t, c[k])
    p.rr([500, 90 + dy, 1170, 330 + dy], CARD, a, r=22, outline=col, width=4)
    p.text(["", "TEST PLAN", "THREAD GROUP", "SAMPLER", "LISTENER"][k], 835, 135 + dy, 30, col, MONO, a)
    p.text("=  " + lab, 835, 210 + dy, 50, WHITE, BOLD, a)
    p.text(sub, 835, 280 + dy, 30, MUTED, SEMI, a)
    if k == 2:
        props = [("Number of Threads (users)", "10"), ("Ramp-up period (seconds)", "10"), ("Loop Count", "1")]
        for j, (nm, v) in enumerate(props):
            pj, dj = pop(t, c[2] + 1.5 + j * 0.6)
            y = 400 + j * 90 + dj
            p.text(nm, 520, y, 28, WHITE, SEMI, pj, anchor="lm")
            p.rr([1010, y - 30, 1160, y + 30], (12, 14, 20), pj, r=8, outline=CYAN, width=3)
            p.text(v, 1085, y, 32, CYAN, MONO, pj)
    elif k == 3:
        pj, dj = pop(t, c[3] + 1.0)
        p.rr([520, 380 + dj, 1160, 600 + dj], (12, 14, 20), pj, r=12, outline=GREEN, width=3)
        for j, (a1, b1) in enumerate([("Method", "GET"), ("Server", "your-test-site"), ("Path", "/login")]):
            p.text(a1, 550, 425 + j * 62 + dj, 28, MUTED, SEMI, pj, anchor="lm"); p.text(b1, 760, 425 + j * 62 + dj, 30, GREEN, MONO, pj, anchor="lm")
    elif k == 4:
        rows = [("/login", "212 ms", True), ("/home", "180 ms", True), ("/cart", "timeout", False)]
        for j, (u, ms, ok) in enumerate(rows):
            pj, dj = pop(t, c[4] + 1.2 + j * 0.5)
            y = 400 + j * 85 + dj
            p.rr([520, y - 32, 1160, y + 32], (12, 14, 20), pj, r=10, outline=GREEN if ok else RED, width=3)
            (p.check if ok else (lambda *a_, **k_: p.cross(a_[0], a_[1], 14, a_[3], wd=6)))(560, y, 18, pj)
            p.text(u, 600, y, 30, WHITE, MONO, pj, anchor="lm"); p.text(ms, 1130, y, 30, GREEN if ok else RED, MONO, pj, anchor="rm")

def terminal(p, x0, y0, x1, y1, a=1.0):
    p.rr([x0, y0, x1, y1], (8, 10, 14), a, r=16, outline=LINE, width=3)
    p.text("terminal", (x0 + x1) / 2, y0 + 26, 22, MUTED, MONOR, a)

def p6(p, t):
    c = C(6)
    if t < c[2]:
        a, dy = pop(t, c[0])
        p.chip("STEP 1", 140, 110 + dy, 30, ORANGE, a)
        p.text("Install Java", 230, 110 + dy, 46, WHITE, BOLD, a, anchor="lm")
        p.text("Java 17 or newer = safe choice", 720, 110 + dy, 30, MUTED, SEMI, a, anchor="lm")
        tp = clamp((t - c[0] - 3.0) / 0.3)
        terminal(p, 80, 190, 1120, 640, tp)
        if tp > 0:
            cmd = typed("java -version", t, c[1] + 1.4, 10)
            p.text("$ " + cmd + ("_" if int(t * 3) % 2 else ""), 120, 280, 40, GREEN, MONO, tp, anchor="lm")
            if t > c[1] + 3.2:
                p.text('openjdk version "21.0.x"', 120, 360, 34, WHITE, MONOR, tp, anchor="lm")
                p.text("OpenJDK Runtime Environment ...", 120, 410, 34, MUTED, MONOR, tp, anchor="lm")
                p.check(1050, 360, 28, clamp((t - c[1] - 3.4) / 0.3))
                p.text("version number = ready!", 600, 560, 38, GREEN, BOLD, clamp((t - c[1] - 3.6) / 0.3))
    else:
        a, dy = pop(t, c[2])
        p.chip("STEP 2", 140, 110 + dy, 30, ORANGE, a)
        p.text("Download JMeter", 230, 110 + dy, 46, WHITE, BOLD, a, anchor="lm")
        p.rr([80, 170, 1120, 690], (240, 242, 248), a, r=16)
        p.rr([110, 190, 1090, 250], (255, 255, 255), a, r=26, outline=(200, 204, 214), width=2)
        p.text(typed("https://jmeter.apache.org", t, c[2] + 0.6, 26), 150, 220, 30, (40, 44, 60), MONOR, a, anchor="lm")
        p.text("Download Releases", 150, 310, 40, (30, 34, 50), BOLD, clamp((t - c[2] - 2.0) / 0.3), anchor="lm")
        hb = clamp((t - c[2] - 3.4) / 0.3)
        p.text("Binaries", 150, 390, 34, (30, 34, 50), BOLD, hb, anchor="lm")
        p.rr([140, 420, 820, 480], (255, 236, 214) if t > c[2] + 4.6 else (245, 246, 250), hb, r=10, outline=ORANGE if t > c[2] + 4.6 else (210, 214, 224), width=4)
        p.text("apache-jmeter-x.y.zip", 165, 450, 32, (200, 90, 20), MONO, hb, anchor="lm")
        if t > c[2] + 4.6: p.chip("DOWNLOAD THIS", 990, 450, 26, ORANGE, hb)
        p.text("Source", 150, 550, 34, (150, 154, 170), BOLD, hb * 0.7, anchor="lm")
        p.text("apache-jmeter-x.y_src.zip", 165, 610, 30, (170, 174, 186), MONO, hb * 0.7, anchor="lm")
        if len(c) > 3 and t > c[3]: p.cross(760, 610, 18, clamp((t - c[3]) / 0.2), wd=7)

def p7(p, t):
    c = C(7)
    if t < c[2] - 0.2:
        a, dy = pop(t, c[0])
        p.chip("STEP 3", 140, 110 + dy, 30, ORANGE, a)
        p.text("Unzip to a simple folder", 230, 110 + dy, 44, WHITE, BOLD, a, anchor="lm")
        p.rr([80, 180, 1120, 690], (18, 20, 28), a, r=16, outline=LINE, width=2)
        p.rr([110, 200, 1090, 256], (30, 34, 46), a, r=10)
        p.text("C:\\jmeter\\", 140, 228, 32, GOLD, MONO, a, anchor="lm")
        p.check(1040, 228, 20, clamp((t - c[0] - 2.5) / 0.3))
        p.text("C:\\My Tools\\jmeter", 600, 228, 26, (255, 150, 150), MONO, clamp((t - c[0] - 3.5) / 0.3) * (1 if t < c[1] else 0), anchor="lm")
        if c[0] + 3.5 < t < c[1]: p.cross(950, 228, 12, 1, wd=5)
        items = [("bin", True), ("docs", False), ("extras", False), ("lib", False), ("licenses", False)]
        for j, (nm, hi) in enumerate(items):
            pj = clamp((t - c[0] - 0.8 - j * 0.15) / 0.3)
            y = 300 + j * 66
            hl = hi and t > c[1]
            p.d.rounded_rectangle([140, y - 20, 180, y + 18], 6, fill=A(GOLD, pj))
            p.text(nm, 200, y, 32, ORANGE if hl else WHITE, SEMI, pj, anchor="lm")
            if hl: p.rr([125, y - 30, 420, y + 30], None, pj, r=10, outline=ORANGE, width=4)
        if t > c[1]:
            pa, da = pop(t, c[1] + 1.2)
            p.chip("STEP 4", 700, 330 + da, 28, ORANGE, pa)
            p.text("Windows:", 560, 420 + da, 32, MUTED, SEMI, pa, anchor="lm")
            p.text("jmeter.bat", 760, 420 + da, 34, GREEN, MONO, pa, anchor="lm")
            pb = clamp((t - c[1] - 4.0) / 0.3)
            p.text("Mac/Linux:", 560, 500 + da, 32, MUTED, SEMI, pb, anchor="lm")
            p.text("./jmeter", 760, 500 + da, 34, GREEN, MONO, pb, anchor="lm")
    else:
        a = clamp((t - c[2] + 0.2) / 0.4); sc = 0.85 + 0.15 * ease((t - c[2] + 0.2) / 0.5)
        x0, y0, x1, y1 = 600 - 520 * sc, 380 - 300 * sc, 600 + 520 * sc, 380 + 300 * sc
        p.rr([x0, y0, x1, y1], (236, 238, 242), a, r=12, outline=(160, 164, 176), width=3)
        p.rr([x0, y0, x1, y0 + 44], (210, 214, 222), a, r=12)
        p.text("Apache JMeter  (Test Plan)", 600, y0 + 22, 24, (40, 44, 60), SEMI, a)
        p.rr([x0, y0 + 44, x1, y0 + 86], (226, 229, 236), a, r=0)
        for j in range(10): p.d.rounded_rectangle([x0 + 20 + j * 46, y0 + 52, x0 + 50 + j * 46, y0 + 78], 5, fill=A((150, 156, 172), a))
        p.d.line([(x0 + 330 * sc, y0 + 86), (x0 + 330 * sc, y1)], fill=A((180, 184, 196), a), width=2)
        hl = 0.6 + 0.4 * math.sin(t * 6)
        p.d.rounded_rectangle([x0 + 20, y0 + 110, x0 + 300 * sc, y0 + 154], 6, fill=A((255, 214, 170), a * hl))
        p.d.rounded_rectangle([x0 + 32, y0 + 120, x0 + 56, y0 + 144], 5, fill=A(GOLD, a))
        p.text("Test Plan", x0 + 70, y0 + 132, 28, (30, 34, 50), SEMI, a, anchor="lm")
        p.text("Test Plan", x0 + 370 * sc, y0 + 132, 34, (30, 34, 50), BOLD, a, anchor="lm")
        for j, nm in enumerate(["Name:", "Comments:", "User Defined Variables"]):
            p.text(nm, x0 + 370 * sc, y0 + 200 + j * 60, 24, (90, 96, 114), SEMI, a, anchor="lm")
            p.d.rounded_rectangle([x0 + 560 * sc, y0 + 184 + j * 60, x1 - 30, y0 + 216 + j * 60], 6, outline=A((190, 194, 206), a), width=2)
        if len(c) > 3 and t > c[3]:
            pw, dw = pop(t, c[3])
            p.chip("YOUR WORKSPACE", 600, 640 + dw, 30, ORANGE, pw, fill=(60, 30, 10))

def p8(p, t):
    c = C(8)
    if t < c[2]:
        for j, (lab, sub, col, li, ok) in enumerate([("GUI MODE", "build + debug", CYAN, 0, True), ("CLI MODE", "real load test", GREEN, 1, True)]):
            pj, dj = pop(t, c[li] + 0.3)
            x0 = 70 + j * 545
            p.rr([x0, 90 + dj, x0 + 515, 290 + dj], CARD, pj, r=22, outline=col, width=4)
            p.text(lab, x0 + 257, 140 + dj, 40, col, BOLD, pj)
            p.text(sub, x0 + 257, 205 + dj, 34, WHITE, SEMI, pj)
            if j == 0: p.text("not for heavy load", x0 + 257, 255 + dj, 26, (255, 160, 160), SEMI, pj)
        if t > c[1]:
            tp = clamp((t - c[1] - 0.5) / 0.3)
            terminal(p, 70, 330, 1130, 690, tp)
            cmd = typed("jmeter -n -t test.jmx -l results.jtl", t, c[1] + 1.0, 14)
            p.text("$ " + cmd, 100, 420, 36, GREEN, MONO, tp, anchor="lm")
            fl = [("-n", "no GUI (CLI mode)"), ("-t", "your test plan file"), ("-l", "where results are saved")]
            for j, (f_, d_) in enumerate(fl):
                pj = clamp((t - c[1] - 3.5 - j * 0.5) / 0.3)
                p.text(f_, 130, 500 + j * 56, 32, GOLD, MONO, pj, anchor="lm"); p.text(d_, 210, 500 + j * 56, 30, WHITE, SEMI, pj, anchor="lm")
    else:
        a, dy = pop(t, c[2])
        cx, cy, r = 600, 260 + dy, 120
        pts = [(cx, cy - r), (cx + r * .9, cy - r * .6), (cx + r * .8, cy + r * .35), (cx, cy + r), (cx - r * .8, cy + r * .35), (cx - r * .9, cy - r * .6)]
        p.d.polygon(pts, fill=A((20, 60, 40), a), outline=A(GREEN, a), width=8)
        p.check(cx, cy, 46, a)
        p.text("GOLDEN RULE", 600, 440 + dy, 34, GOLD, MONO, a)
        p.text("Only load test systems you OWN", 600, 510 + dy, 44, WHITE, BOLD, a)
        p.text("or have WRITTEN PERMISSION to test", 600, 570 + dy, 44, WHITE, BOLD, a)

def p9(p, t):
    c = C(9)
    a, dy = pop(t, 0.1)
    p.glow("QUICK QUIZ", 600, 120 + dy, 70, GOLD, a, blur=14)
    qs = [("Which part decides how many virtual users run?", "THREAD GROUP", CYAN, 0, 1), ("Which part records the results?", "LISTENER", PURPLE, 2, 3)]
    for j, (q, ans, col, qi, ai) in enumerate(qs):
        pq, dq = pop(t, c[qi])
        y = 240 + j * 230 + dq
        p.rr([70, y, 1130, y + 200], CARD, pq, r=22, outline=col, width=4)
        for m, ln_ in enumerate(p.wrap(q, 36, 980)): p.text(ln_, 600, y + 50 + m * 44, 36, WHITE, SEMI, pq)
        if t < c[ai] and pq > 0 and j == 0:
            rem = max(0, c[ai] - t); p.text(f"pause & answer  {rem:.0f}", 600, y + 150, 30, MUTED, MONO, pq)
        pa, da = pop(t, c[ai])
        if pa > 0: p.chip(ans, 600, y + 150 + da, 36, col, pa, font=BOLD)

def p10(p, t):
    c = C(10)
    items = ["Performance testing = speed under load", "JMeter is free & open source", "JMeter installed and running"]
    for j, s in enumerate(items):
        pj, dj = pop(t, c[0] + 0.4 + j * 1.0)
        y = 130 + j * 90 + dj
        p.check(120, y, 26, pj); p.text(s, 170, y, 38, WHITE, SEMI, pj, anchor="lm")
    pn, dn = pop(t, c[1])
    p.rr([70, 420 + dn, 1130, 560 + dn], (40, 24, 12), pn, r=24, outline=ORANGE, width=4)
    p.text("NEXT: LESSON 2", 600, 455 + dn, 28, ORANGE, MONO, pn)
    p.text("Your first test plan  ·  10 virtual users", 600, 515 + dn, 42, WHITE, BOLD, pn)
    ps, ds = pop(t, c[2] + 2.0)
    pul = 1 + 0.04 * math.sin(t * 7)
    w = 260 * pul; h = 50 * pul
    p.rr([600 - w, 635 - h + ds, 600 + w, 635 + h + ds], RED, ps, r=int(h))
    p.text("SUBSCRIBE  ·  CyRukh", 600, 635 + ds, int(40 * pul), WHITE, BOLD, ps)

PANELS = [("dashboard — production", p0), ("why JMeter?", p1), ("performance testing 101", p2), ("types of performance tests", p3),
          ("how JMeter works", p4), ("anatomy of a JMeter test", p5), ("install — steps 1 & 2", p6), ("install — steps 3 & 4", p7),
          ("the tip most beginners miss", p8), ("quiz", p9), ("recap", p10)]
KEYS = [("Slow apps lose users", [("Performance testing finds it first", 1)]),
        ("JMeter is free & open source", [("$0, no license, no trial", 1), ("Anyone can learn it", 1), ("Lesson 1: get it running", 3)]),
        ("Is it fast under load?", [("Response time", 2), ("Throughput", 3), ("Error rate", 4)]),
        ("4 test types", [("Load: expected users", 1), ("Stress: find the limit", 2), ("Spike: sudden jump", 3), ("Endurance: hours (soak)", 4)]),
        ("Virtual users = threads", [("Web, APIs, databases...", 1), ("Not a browser: no JavaScript", 2)]),
        ("4 building blocks", [("Test Plan", 1), ("Thread Group", 2), ("Sampler", 3), ("Listener", 4)]),
        ("Install: steps 1–2", [("Java 17+ installed", 1), ("Download the Binaries .zip", 2)]),
        ("Install: steps 3–4", [("Unzip, no spaces in path", 0), ("Run bin/jmeter", 1)]),
        ("GUI = build. CLI = load.", [("jmeter -n -t ... -l ...", 1), ("Only test with permission", 2)]),
        ("Test yourself", [("Thread Group = users", 1), ("Listener = results", 3)]),
        ("Lesson 1 done!", [("Next: first test plan", 1), ("Subscribe to CyRukh", 2)])]
PARTS = ["Hook", "Free", "Basics", "Types", "How", "Blocks", "Install 1", "Install 2", "Tip", "Quiz", "Recap"]

if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 1 · WHAT IS JMETER?", PARTS)
