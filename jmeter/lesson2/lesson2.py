import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from jm_engine import *

def C(i): return CUES[i]

def user_icon(p, x, y, r, col, a=1.0):
    if a <= 0.01: return
    p.d.ellipse([x - r * .45, y - r, x + r * .45, y - r * .1], fill=A(col, a))
    p.d.pieslice([x - r * .8, y - r * .05, x + r * .8, y + r * 1.4], 180, 360, fill=A(col, a))

def typed(s, t, st, cps=22): return s[: max(0, int((t - st) * cps))]

def terminal(p, x0, y0, x1, y1, a=1.0):
    p.rr([x0, y0, x1, y1], (8, 10, 14), a, r=16, outline=LINE, width=3)
    p.text("terminal", (x0 + x1) / 2, y0 + 26, 22, MUTED, MONOR, a)

# ---------- JMeter-style GUI mock (light window) ----------
LT = (236, 238, 242); DK = (30, 34, 50); MID = (90, 96, 114); BORD = (180, 184, 196)
KIND_COL = {"plan": GOLD, "tg": CYAN, "samp": GREEN, "lis": PURPLE}
GX0, GY0, GX1, GY1 = 30, 78, 1170, 704; TREE_W = 330

def gui(p, a, tree_items, sel=-1, title="Test Plan", start_hi=0.0, counter=None):
    """tree_items: list of (lvl, kind, label, alpha)."""
    if a <= 0.01: return
    p.rr([GX0, GY0, GX1, GY1], LT, a, r=12, outline=(160, 164, 176), width=3)
    p.rr([GX0, GY0, GX1, GY0 + 40], (210, 214, 222), a, r=12)
    p.text(f"Apache JMeter  ({title})", 600, GY0 + 20, 22, (40, 44, 60), SEMI, a)
    p.d.rectangle([GX0 + 2, GY0 + 40, GX1 - 2, GY0 + 82], fill=A((226, 229, 236), a))
    for j in range(9): p.d.rounded_rectangle([GX0 + 16 + j * 44, GY0 + 48, GX0 + 44 + j * 44, GY0 + 74], 5, fill=A((150, 156, 172), a))
    # green start button (index 9)
    sx = GX0 + 16 + 9 * 44 + 20
    if start_hi > 0:
        r_ = 30
        p.d.ellipse([sx - r_, GY0 + 61 - r_, sx + r_, GY0 + 61 + r_], outline=A(ORANGE, a * start_hi), width=5)
    p.d.polygon([(sx - 10, GY0 + 48), (sx - 10, GY0 + 74), (sx + 14, GY0 + 61)], fill=A((40, 170, 70), a))
    if counter is not None:
        p.rr([GX1 - 150, GY0 + 46, GX1 - 14, GY0 + 76], (255, 255, 255), a, r=6, outline=ORANGE, width=3)
        p.text(counter, GX1 - 82, GY0 + 61, 24, DK, MONO, a)
    p.d.line([(GX0 + TREE_W, GY0 + 82), (GX0 + TREE_W, GY1 - 4)], fill=A(BORD, a), width=2)
    y = GY0 + 116
    for idx, (lvl, kind, label, ia) in enumerate(tree_items):
        aa = a * ia
        if aa <= 0.01: y += 50; continue
        xx = GX0 + 18 + lvl * 30
        if idx == sel: p.d.rounded_rectangle([GX0 + 8, y - 20, GX0 + TREE_W - 8, y + 20], 6, fill=A((255, 214, 170), aa))
        p.d.rounded_rectangle([xx, y - 11, xx + 22, y + 11], 5, fill=A(KIND_COL[kind], aa))
        p.text(label, xx + 32, y, 24, DK, SEMI, aa, anchor="lm"); y += 50

def form(p, a, heading, fields, x=GX0 + TREE_W + 30, y0=GY0 + 120, valx=None):
    """fields: list of (label, value, alpha, highlight)"""
    if a <= 0.01: return
    p.text(heading, x, y0, 34, DK, BOLD, a, anchor="lm")
    valx = valx or x + 400
    for j, (lab, val, fa, hi) in enumerate(fields):
        yy = y0 + 80 + j * 78
        p.text(lab, x, yy, 26, MID, SEMI, a, anchor="lm")
        p.rr([valx, yy - 26, GX1 - 30, yy + 26], (255, 255, 255), a, r=8, outline=ORANGE if hi else BORD, width=4 if hi else 2)
        if fa > 0: p.text(val, valx + 18, yy, 30, (200, 90, 20) if hi else DK, MONO, a * fa, anchor="lm")

def menus(p, a, x, y, cols, t, st, step=0.9):
    """cascading context menus. cols: list of (items, highlighted_index). Each column opens step seconds later."""
    if a <= 0.01: return
    for k, (items, hi) in enumerate(cols):
        ak = a * clamp((t - st - k * step) / 0.25)
        if ak <= 0.01: break
        w = 300; h = 44 * len(items) + 12
        p.rr([x, y, x + w, y + h], (250, 250, 252), ak, r=8, outline=(120, 124, 140), width=2)
        for j, it in enumerate(items):
            yy = y + 6 + j * 44
            on = j == hi and t > st + k * step + 0.45
            if on: p.d.rectangle([x + 4, yy + 2, x + w - 4, yy + 42], fill=A((60, 120, 230), ak))
            p.text(it, x + 18, yy + 22, 24, WHITE if on else DK, SEMI, ak, anchor="lm")
            if k < len(cols) - 1 and j == hi: p.text(">", x + w - 20, yy + 22, 24, WHITE if on else MID, BOLD, ak)
        x += w - 10; y += 6 + hi * 44

def callout(p, s, x, y, col, a, size=30):
    if a > 0.01: p.chip(s, x, y, size, col, a, font=BOLD, fill=(col[0] // 5, col[1] // 5, col[2] // 5))

# ---------------- panels ----------------
def p0(p, t):
    c = C(0)
    if t < c[1]:
        gui(p, 1, [(0, "plan", "Test Plan", 1)], sel=0)
        form(p, 1, "Test Plan", [("Name:", "Test Plan", 1, False), ("Comments:", "", 0, False)])
        a, dy = pop(t, 1.2)
        p.glow("?", 760, 520 + dy, 200, ORANGE, a, blur=20)
        p.text("what now?", 980, 560 + dy, 40, (200, 90, 20), BOLD, a)
    else:
        ti = clamp((t - c[1]) / 0.4)
        p.rr([0, 60, PW, PH], PANEL, ti, r=0)
        p.glow("Your FIRST", 600, 200, 100, WHITE, ti, blur=16)
        p.glow("Test Plan", 600, 320, 120, ORANGE, ti, blur=22)
        p.chip("LESSON 2  ·  10 VIRTUAL USERS", 600, 440, 30, CYAN, ti)
        for j in range(10):
            pj = clamp((t - c[1] - 0.8 - j * 0.25) / 0.3)
            user_icon(p, 195 + j * 90, 590, 30, ORANGE if j % 2 else CYAN, pj * ti)

STEPS = [("THREAD GROUP", CYAN), ("HTTP REQUEST", GREEN), ("2 LISTENERS", PURPLE), ("SAVE", GOLD), ("RUN", ORANGE)]
def p1(p, t):
    c = C(1)
    if t < c[2]:
        p.text("TODAY'S PLAN", 600, 110, 28, MUTED, MONO)
        for j, (s, col) in enumerate(STEPS):
            pj, dj = pop(t, c[0] + 0.8 + j * 1.0)
            x = 140 + j * 230; y = 240 + dj
            p.rr([x - 105, y - 70, x + 105, y + 70], CARD, pj, r=20, outline=col, width=4)
            p.text(str(j + 1), x, y - 30, 34, col, BOLD, pj)
            for m, ln_ in enumerate(p.wrap(s, 24, 190, MONO)): p.text(ln_, x, y + 10 + m * 30, 24, WHITE, MONO, pj)
            if j < 4 and pj > 0.5: p.text(">", x + 115, y, 34, MUTED, BOLD, pj)
        pb, db = pop(t, c[1])
        p.rr([140, 430 + db, 1060, 620 + db], (40, 24, 12), pb, r=24, outline=ORANGE, width=4)
        p.text("STAY TILL THE END", 600, 480 + db, 28, ORANGE, MONO, pb)
        p.text("the tip that stops JMeter from FREEZING", 600, 550 + db, 40, WHITE, BOLD, pb)
    else:
        for j, (lab, sub, ok, col) in enumerate([("YOUR OWN computer / site", "or written permission", True, GREEN), ("Someone else's site", "no permission", False, RED)]):
            pj, dj = pop(t, c[2] + 0.2 + j * 0.6)
            x0 = 70 + j * 545; y0 = 120 + dj
            p.rr([x0, y0, x0 + 515, y0 + 300], CARD, pj, r=24, outline=col, width=4)
            (p.check(x0 + 257, y0 + 90, 46, pj) if ok else p.cross(x0 + 257, y0 + 90, 40, pj, wd=14))
            p.text(lab, x0 + 257, y0 + 195, 34, WHITE, BOLD, pj)
            p.text(sub, x0 + 257, y0 + 245, 28, MUTED, SEMI, pj)
        pe, de = pop(t, c[3] + 1.5)
        p.chip("EASIEST: A TINY SERVER ON YOUR COMPUTER", 600, 540 + de, 30, CYAN, pe)

def p2(p, t):
    c = C(2)
    if t < c[2]:
        terminal(p, 60, 90, 1140, 690)
        cmd = typed("python -m http.server 8000", t, c[0] + 2.0, 9)
        p.text("$ " + cmd + ("_" if int(t * 3) % 2 and len(cmd) < 26 else ""), 100, 180, 38, GREEN, MONO, anchor="lm")
        if t > c[0] + 5.4:
            p.text("Serving HTTP on 0.0.0.0 port 8000", 100, 250, 30, WHITE, MONOR, anchor="lm")
            p.text("(http://0.0.0.0:8000/) ...", 100, 295, 30, WHITE, MONOR, anchor="lm")
        if t > c[1]:
            pa, da = pop(t, c[1])
            p.rr([90, 380 + da, 1110, 520 + da], (20, 24, 34), pa, r=14, outline=GOLD, width=3)
            p.text("Mac / Linux:", 120, 420 + da, 28, GOLD, SEMI, pa, anchor="lm")
            p.text("python3 -m http.server 8000", 120, 475 + da, 34, GREEN, MONO, pa, anchor="lm")
            p.text("keep this window open while you test", 600, 620, 28, MUTED, SEMI, clamp((t - c[1] - 2) / 0.4))
    else:
        a = clamp((t - c[2]) / 0.4)
        p.rr([60, 90, 1140, 690], (248, 249, 252), a, r=14)
        p.rr([90, 110, 1110, 166], (255, 255, 255), a, r=26, outline=(200, 204, 214), width=2)
        p.text(typed("localhost:8000", t, c[2] + 0.3, 20), 130, 138, 30, (40, 44, 60), MONOR, a, anchor="lm")
        pd = clamp((t - c[2] - 1.2) / 0.3)
        p.text("Directory listing for /", 110, 230, 44, (20, 22, 30), BOLD, pd, anchor="lm")
        p.d.line([(110, 270), (1090, 270)], fill=A((200, 204, 214), pd), width=2)
        for j, f_ in enumerate(["index.html", "notes.txt", "photos/"]):
            p.text("• " + f_, 140, 320 + j * 52, 32, (40, 90, 200), SEMI, pd, anchor="lm")
        pc, dc = pop(t, c[2] + 3.0)
        p.chip("localhost  ·  port 8000", 600, 520 + dc, 34, CYAN, pc, fill=(10, 40, 50))
        ps, ds = pop(t, c[3] if len(c) > 3 else 99)
        p.check(420, 620 + ds, 28, ps); p.text("YOURS = safe to test", 465, 620 + ds, 36, GREEN, BOLD, ps, anchor="lm")

def p3(p, t):
    c = C(3)
    tg_a = clamp((t - c[0] - 4.2) / 0.3)
    items = [(0, "plan", "Test Plan", 1), (1, "tg", "Thread Group", tg_a)]
    gui(p, 1, items, sel=1 if tg_a > 0.5 else 0)
    if t < c[1] - 0.2:
        menus(p, 1, 160, GY0 + 140, [(["Add", "Paste", "Open...", "Merge"], 0),
                                     (["Threads (Users)", "Config Element", "Listener", "Timer"], 0),
                                     (["Thread Group", "setUp Thread Group", "tearDown Thread Group"], 0)], t, c[0] + 0.8, 1.0)
        return
    v = lambda li: clamp((t - c[li] - 0.6) / 0.3)
    hi = active(3, t)
    form(p, 1, "Thread Group", [("Number of Threads (users):", "10", v(1), hi == 1),
                               ("Ramp-up period (seconds):", "10", v(2), hi == 2),
                               ("Loop Count:", "1", v(3), hi == 3)], valx=GX0 + TREE_W + 450)
    if hi == 4 or t > c[3] + 3:
        pa = clamp((t - c[3] - 3) / 0.3) if hi < 4 else 1
        y = 560
        p.rr([GX0 + TREE_W + 20, y - 70, GX1 - 20, y + 110], (255, 246, 236), pa, r=12, outline=ORANGE, width=3)
        p.text("0s", GX0 + TREE_W + 50, y + 80, 22, MID, MONO, pa); p.text("10s", GX1 - 60, y + 80, 22, MID, MONO, pa)
        p.d.line([(GX0 + TREE_W + 50, y + 50), (GX1 - 60, y + 50)], fill=A(MID, pa), width=3)
        k = int(clamp((t - c[3] - 2.5) / 4.5) * 10 + 0.999)
        for j in range(k):
            x = GX0 + TREE_W + 70 + j * 68
            user_icon(p, x, y - 10, 24, ORANGE if j % 2 else (20, 150, 190), pa)
            p.text(f"{j + 1}", x, y + 30, 20, DK, MONO, pa)

def p4(p, t):
    c = C(4)
    hr_a = clamp((t - c[0] - 4.0) / 0.3)
    items = [(0, "plan", "Test Plan", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", hr_a)]
    gui(p, 1, items, sel=2 if hr_a > 0.5 else 1)
    if t < c[1] - 0.2:
        menus(p, 1, 180, GY0 + 190, [(["Add", "Add Think Times", "Cut", "Copy"], 0),
                                     (["Sampler", "Logic Controller", "Pre Processors", "Config Element", "Listener"], 0),
                                     (["Debug Sampler", "FTP Request", "HTTP Request", "JDBC Request"], 2)], t, c[0] + 0.8, 0.9)
        return
    v = lambda st: clamp((t - st) / 0.3)
    hi = active(4, t)
    f = [("Protocol [http]:", "http", v(c[1] + 0.3), hi == 1 and t < c[1] + 1.9),
         ("Server Name or IP:", "localhost", v(c[1] + 1.9), hi == 1 and t >= c[1] + 1.9),
         ("Port Number:", "8000", v(c[2] + 0.2), hi == 2 and t < c[2] + 2.0),
         ("Method:", "GET", v(c[2] + 2.0), hi == 2 and c[2] + 2.0 <= t < c[2] + 3.4),
         ("Path:", "/", v(c[2] + 3.4), hi == 2 and t >= c[2] + 3.4)]
    form(p, 1, "HTTP Request", f, y0=GY0 + 110, valx=GX0 + TREE_W + 300)
    if hi == 1 and t > c[1] + 3.5:
        pw = clamp((t - c[1] - 3.5) / 0.3)
        p.rr([GX0 + TREE_W + 30, GY0 + 540, GX1 - 30, GY0 + 610], (255, 230, 232), pw, r=10, outline=RED, width=3)
        p.cross(GX0 + TREE_W + 70, GY0 + 575, 14, pw, wd=6)
        p.text("http://localhost", GX0 + TREE_W + 100, GY0 + 575, 28, (200, 40, 50), MONO, pw, anchor="lm")
        p.check(GX0 + TREE_W + 470, GY0 + 575, 18, pw)
        p.text("just: localhost", GX0 + TREE_W + 500, GY0 + 575, 28, (30, 130, 60), MONO, pw, anchor="lm")
    if hi == 3: callout(p, "= THE ORDER EVERY GUEST PLACES", 760, 650, GREEN, pop(t, c[3])[0], 28)

def p5(p, t):
    c = C(5)
    v1 = clamp((t - c[0] - 5.0) / 0.3); v2 = clamp((t - c[1] - 1.0) / 0.3)
    items = [(0, "plan", "Test Plan", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
             (2, "lis", "View Results Tree", v1), (2, "lis", "Summary Report", v2)]
    gui(p, 1, items, sel=4 if v2 > .5 else 3 if v1 > .5 else 1)
    if t < c[0] + 5.0:
        menus(p, 1, 180, GY0 + 190, [(["Add", "Add Think Times", "Cut", "Copy"], 0),
                                     (["Sampler", "Logic Controller", "Config Element", "Listener", "Timer"], 3),
                                     (["View Results Tree", "Summary Report", "Aggregate Report", "Graph Results"], 0)], t, c[0] + 1.2, 1.1)
        return
    if t < c[2]:
        a, dy = pop(t, c[0] + 5.0)
        p.text("Listeners added", GX0 + TREE_W + 40, GY0 + 130, 34, DK, BOLD, a, anchor="lm")
        p.text("(the waiter's notebook)", GX0 + TREE_W + 40, GY0 + 180, 28, MID, SEMI, a, anchor="lm")
        return
    for j, (lab, sub, col) in enumerate([("View Results Tree", "every single request", PURPLE), ("Summary Report", "the totals", GOLD)]):
        pj, dj = pop(t, c[2] + 0.3 + j * 2.0)
        y0 = GY0 + 110 + j * 250 + dj
        p.rr([GX0 + TREE_W + 30, y0, GX1 - 30, y0 + 220], (255, 255, 255), pj, r=16, outline=col, width=4)
        p.text(lab, GX0 + TREE_W + 60, y0 + 55, 36, DK, BOLD, pj, anchor="lm")
        p.text("= " + sub, GX0 + TREE_W + 60, y0 + 120, 32, (120, 70, 200) if j == 0 else (190, 120, 0), SEMI, pj, anchor="lm")
        if j == 0:
            for k in range(6): p.check(GX0 + TREE_W + 80 + k * 50, y0 + 180, 14, pj)
        else:
            p.text("Samples 10 · Avg · Min · Max · Error %", GX0 + TREE_W + 60, y0 + 180, 24, MID, MONO, pj, anchor="lm")

def p6(p, t):
    c = C(6)
    items = [(0, "plan", "first-test", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
             (2, "lis", "View Results Tree", 1), (2, "lis", "Summary Report", 1)]
    if t < c[1]:
        gui(p, 1, [(0, "plan", "Test Plan", 1)] + items[1:], sel=0)
        pm = clamp((t - c[0] - 0.8) / 0.25)
        p.rr([GX0 + 10, GY0 + 40, GX0 + 340, GY0 + 300], (250, 250, 252), pm, r=8, outline=(120, 124, 140), width=2)
        for j, it in enumerate(["New", "Open...", "Save", "Save Test Plan as", "Exit"]):
            yy = GY0 + 50 + j * 48; on = j == 3 and t > c[0] + 2.0
            if on: p.d.rectangle([GX0 + 14, yy, GX0 + 336, yy + 44], fill=A((60, 120, 230), pm))
            p.text(it, GX0 + 30, yy + 22, 24, WHITE if on else DK, SEMI, pm, anchor="lm")
        pdlg = clamp((t - c[0] - 3.2) / 0.3)
        p.rr([400, 300, 1120, 560], (246, 247, 250), pdlg, r=12, outline=(120, 124, 140), width=3)
        p.text("Save", 430, 340, 28, DK, BOLD, pdlg, anchor="lm")
        p.text("File name:", 430, 420, 26, MID, SEMI, pdlg, anchor="lm")
        p.rr([590, 395, 1090, 445], (255, 255, 255), pdlg, r=6, outline=ORANGE, width=3)
        p.text(typed("first-test.jmx", t, c[0] + 3.6, 12), 605, 420, 28, DK, MONO, pdlg, anchor="lm")
        p.rr([960, 480, 1090, 530], (60, 120, 230), pdlg, r=8); p.text("Save", 1025, 505, 24, WHITE, BOLD, pdlg)
        return
    running = t > c[2] + 1.4
    k = int(clamp((t - c[2] - 1.4) / 9.0) * 10 + 0.999) if running else 0
    cnt = f"{k} / 10" if running and t < c[3] + 6.5 else "0 / 10"
    gui(p, 1, items, sel=0, title="first-test.jmx", start_hi=1 if c[2] < t < c[2] + 2.5 else 0, counter=cnt)
    if t < c[2]:
        a, dy = pop(t, c[1])
        p.chip(".jmx = JMeter test plan file", 750, 300 + dy, 30, GOLD, a)
        p.chip("SAVE OFTEN  (Ctrl + S)", 750, 420 + dy, 30, GREEN, pop(t, c[1] + 1.8)[0])
    else:
        sx = GX0 + 16 + 9 * 44 + 20
        if t < c[2] + 2.5:
            pa = clamp((t - c[2]) / 0.3)
            p.d.ellipse([sx - 34, GY0 + 27, sx + 34, GY0 + 95], outline=A(ORANGE, pa), width=6)
            callout(p, "START", sx, GY0 + 140, GREEN, pa, 30)
        if running:
            p.text("running...", 750, 300, 40, DK, BOLD)
            for j in range(k): user_icon(p, 470 + (j % 5) * 120, 420 + (j // 5) * 110, 34, ORANGE if j % 2 else (20, 150, 190))
        if len(c) > 3 and t > c[3]:
            pr_, dr = pop(t, c[3] + 0.3)
            p.d.line([(GX1 - 82, GY0 + 82), (GX1 - 200, GY0 + 170)], fill=A(ORANGE, pr_), width=5)
            callout(p, "active threads", GX1 - 230, GY0 + 200 + dr, ORANGE, pr_, 26)

def p7(p, t):
    c = C(7)
    items = [(0, "plan", "first-test", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
             (2, "lis", "View Results Tree", 1), (2, "lis", "Summary Report", 1)]
    gui(p, 1, items, sel=3, title="first-test.jmx", counter="0 / 10")
    x0 = GX0 + TREE_W + 20
    p.text("View Results Tree", x0 + 10, GY0 + 115, 30, DK, BOLD, anchor="lm")
    # list of results
    p.rr([x0, GY0 + 145, x0 + 290, GY1 - 16], (255, 255, 255), 1, r=6, outline=BORD, width=2)
    for j in range(10):
        a = clamp((t - 0.6 - j * 0.25) / 0.2)
        y = GY0 + 172 + j * 46
        if j == 0 and t > c[1]: p.d.rectangle([x0 + 4, y - 21, x0 + 286, y + 21], fill=A((210, 225, 255), 1))
        p.d.ellipse([x0 + 14, y - 11, x0 + 36, y + 11], fill=A((40, 170, 70), a))
        p.text("HTTP Request", x0 + 48, y, 22, DK, SEMI, a, anchor="lm")
    # right detail pane
    dx = x0 + 310
    p.rr([dx, GY0 + 145, GX1 - 16, GY1 - 16], (255, 255, 255), 1, r=6, outline=BORD, width=2)
    tab = 1 if t > c[2] else 0
    for j, tb in enumerate(["Sampler result", "Response data"]):
        on = j == tab
        p.rr([dx + 10 + j * 225, GY0 + 155, dx + 225 + j * 225, GY0 + 197], (60, 120, 230) if on else (226, 229, 236), 1, r=6)
        p.text(tb, dx + 117 + j * 225, GY0 + 176, 21, WHITE if on else DK, SEMI)
    if t < c[1]:
        if t < c[0] + 3:
            pa, da = pop(t, c[0] + 0.8)
            p.d.ellipse([dx + 40, GY0 + 260, dx + 80, GY0 + 300], fill=A((40, 170, 70), pa)); p.text("= success", dx + 95, GY0 + 280, 30, (30, 130, 60), BOLD, pa, anchor="lm")
            pb, db = pop(t, c[0] + 2.4)
            p.d.ellipse([dx + 40, GY0 + 340, dx + 80, GY0 + 380], fill=A((220, 50, 50), pb)); p.text("= failed", dx + 95, GY0 + 360, 30, (190, 40, 40), BOLD, pb, anchor="lm")
        else:
            p.d.ellipse([dx + 40, GY0 + 260, dx + 80, GY0 + 300], fill=A((40, 170, 70), 1)); p.text("= success", dx + 95, GY0 + 280, 30, (30, 130, 60), BOLD, anchor="lm")
            p.d.ellipse([dx + 40, GY0 + 340, dx + 80, GY0 + 380], fill=A((220, 50, 50), 1)); p.text("= failed", dx + 95, GY0 + 360, 30, (190, 40, 40), BOLD, anchor="lm")
    elif tab == 0:
        rows = [("Load time:", "4", False), ("Response code:", "200", True), ("Response message:", "OK", True)]
        for j, (a_, b_, hi) in enumerate(rows):
            pj = clamp((t - c[1] - 0.4 - j * 0.6) / 0.3)
            y = GY0 + 250 + j * 60
            p.text(a_, dx + 20, y, 22, MID, SEMI, pj, anchor="lm")
            p.text(b_, dx + 275, y, 28, (30, 130, 60) if hi else DK, MONO, pj, anchor="lm")
        pc, dc = pop(t, c[1] + 3.0)
        p.chip("200 = OK", dx + 210, GY0 + 470 + dc, 30, GREEN, pc, fill=(10, 50, 25))
        p.chip("load time in ms", dx + 210, GY0 + 550 + dc, 24, GOLD, pop(t, c[1] + 5.0)[0])
    else:
        html = ["<!DOCTYPE HTML>", "<html lang=\"en\">", "<head>...</head>", "<body>", "<h1>Directory listing", " for /</h1>", "<ul> ... </ul>"]
        for j, ln_ in enumerate(html):
            p.text(ln_, dx + 24, GY0 + 240 + j * 42, 22, DK, MONOR, clamp((t - c[2] - 0.3 - j * 0.12) / 0.2), anchor="lm")
        if len(c) > 3 and t > c[3]:
            pa, da = pop(t, c[3])
            p.rr([dx + 40, GY0 + 300 + da, GX1 - 56, GY0 + 420 + da], (14, 60, 30), pa, r=20, outline=GREEN, width=5)
            p.text("10 / 10 GREEN", (dx + GX1 - 16) / 2, GY0 + 360 + da, 44, WHITE, BOLD, pa)

def p8(p, t):
    c = C(8)
    items = [(0, "plan", "first-test", 1), (1, "tg", "Thread Group", 1), (2, "samp", "HTTP Request", 1),
             (2, "lis", "View Results Tree", 1), (2, "lis", "Summary Report", 1)]
    gui(p, 1, items, sel=4, title="first-test.jmx", counter="0 / 10")
    x0 = GX0 + TREE_W + 16
    p.text("Summary Report", x0 + 14, GY0 + 115, 30, DK, BOLD, anchor="lm")
    cols = ["Label", "# Samples", "Average", "Min", "Max", "Error %", "Throughput"]
    vals = ["HTTP Request", "10", "4", "2", "9", "0.00%", "1.1/sec"]
    wd = [170, 120, 105, 65, 65, 100, 160]
    bad = len(c) > 2 and t > c[2]
    hi = set()
    if c[0] < t < c[1]: hi = {1}
    elif c[1] <= t < c[2]:
        st = c[1]; d_ = t - st
        hi = {2, 3, 4} if d_ < 4.5 else ({5} if d_ < 6.5 else {6})
    x = x0
    for j, (cn, vv, w) in enumerate(zip(cols, vals, wd)):
        on = j in hi
        p.rr([x, GY0 + 150, x + w - 4, GY0 + 200], (255, 214, 170) if on else (226, 229, 236), 1, r=4)
        p.text(cn, x + w / 2 - 2, GY0 + 175, 19, DK, SEMI)
        p.rr([x, GY0 + 206, x + w - 4, GY0 + 256], (255, 246, 236) if on else (255, 255, 255), 1, r=4, outline=ORANGE if on else BORD, width=3 if on else 1)
        p.text(vv, x + w / 2 - 2, GY0 + 231, 22 if j else 19, DK, MONO)
        x += w
    if 1 in hi: callout(p, "1 request from each of 10 users", 820, 470, CYAN, pop(t, c[0] + 1)[0], 26)
    if hi & {2, 3, 4}: callout(p, "response times in ms", 820, 470, GOLD, 1, 28)
    if 5 in hi: callout(p, "0% errors", 820, 470, GREEN, 1, 30)
    if 6 in hi: callout(p, "requests per second", 820, 470, PURPLE, 1, 28)
    if bad:
        pa, da = pop(t, c[2])
        p.rr([x0, GY0 + 300 + da, GX1 - 20, GY0 + 380 + da], (255, 230, 232), pa, r=8, outline=RED, width=3)
        p.d.ellipse([x0 + 20, GY0 + 324 + da, x0 + 52, GY0 + 356 + da], fill=A((220, 50, 50), pa))
        p.text("Connection refused?", x0 + 70, GY0 + 340 + da, 28, (190, 40, 40), BOLD, pa, anchor="lm")
        if len(c) > 3:
            for j, s in enumerate(["Server Name = localhost", "Port Number = 8000", "Your server is still running"]):
                pj, dj = pop(t, c[3] + 0.4 + j * 1.0)
                y = GY0 + 440 + j * 70 + dj
                p.check(x0 + 40, y, 20, pj); p.text(s, x0 + 75, y, 30, DK, SEMI, pj, anchor="lm")

def p9(p, t):
    c = C(9)
    if t < c[2]:
        # memory meter filling up
        p.text("View Results Tree  =  keeps EVERYTHING in memory", 600, 110, 32, WHITE, BOLD)
        fill = clamp((t - 0.8) / 8.0)
        p.rr([120, 170, 1080, 240], CARD, 1, r=14, outline=LINE, width=3)
        col = GREEN if fill < .5 else GOLD if fill < .8 else RED
        p.rr([128, 178, 128 + 944 * fill, 232], col, 1, r=10)
        p.text(f"JMeter memory  {int(fill * 100)}%", 600, 205, 28, WHITE, MONO)
        n = int(fill * 24)
        for j in range(n):
            x = 150 + (j % 8) * 115; y = 300 + (j // 8) * 60
            p.rr([x, y, x + 100, y + 44], (40, 46, 64), 1, r=6, outline=LINE, width=2)
            p.text("req+resp", x + 50, y + 22, 18, MUTED, MONOR)
        if t > c[1]:
            pa, da = pop(t, c[1] + 0.5)
            p.rr([150, 490 + da, 1050, 680 + da], (44, 18, 24), pa, r=22, outline=RED, width=4)
            p.text("OFFICIAL JMETER GUIDE", 600, 530 + da, 26, (255, 170, 170), MONO, pa)
            p.text("Don't use it during a real load test", 600, 590 + da, 40, WHITE, BOLD, pa)
            p.text("(it can slow down or freeze JMeter)", 600, 640 + da, 28, (255, 190, 190), SEMI, pa)
    else:
        steps = [("CHECK", "View Results Tree,\nfew users", PURPLE), ("DISABLE", "right-click >\nDisable", GOLD), ("RUN BIG", "CLI mode\n(no GUI)", GREEN)]
        for j, (h, sub, col) in enumerate(steps):
            pj, dj = pop(t, c[2] + 0.3 + j * 1.0)
            x = 220 + j * 380; y = 260 + dj
            p.rr([x - 160, y - 140, x + 160, y + 140], CARD, pj, r=24, outline=col, width=4)
            p.text(h, x, y - 70, 40, col, BOLD, pj)
            for m, ln_ in enumerate(sub.split("\n")): p.text(ln_, x, y + 10 + m * 44, 30, WHITE, SEMI, pj)
            if j < 2 and pj > .5: p.text(">", x + 190, y, 50, MUTED, BOLD, pj)
        pt = clamp((t - c[2] - 3.5) / 0.3)
        terminal(p, 90, 470, 1110, 680, pt)
        p.text("$ " + typed("jmeter -n -t first-test.jmx -l results.jtl", t, c[2] + 3.8, 16), 120, 570, 30, GREEN, MONO, pt, anchor="lm")

def p10(p, t):
    c = C(10)
    a, dy = pop(t, 0.1)
    p.glow("QUICK QUIZ", 600, 120 + dy, 70, GOLD, a, blur=14)
    qs = [("10 threads, ramp-up 10 s: how fast do users start?", "~1 NEW USER / SECOND", CYAN, 0, 1),
          ("Server Name: localhost or http://localhost ?", "JUST localhost", PURPLE, 2, 3)]
    for j, (q, ans, col, qi, ai) in enumerate(qs):
        pq, dq = pop(t, c[qi])
        y = 240 + j * 230 + dq
        p.rr([70, y, 1130, y + 200], CARD, pq, r=22, outline=col, width=4)
        for m, ln_ in enumerate(p.wrap(q, 36, 1000)): p.text(ln_, 600, y + 45 + m * 44, 36, WHITE, SEMI, pq)
        if t < c[ai] and pq > 0:
            rem = max(0, c[ai] - t); p.text(f"pause & answer  {rem:.0f}", 600, y + 150, 30, MUTED, MONO, pq)
        pa, da = pop(t, c[ai])
        if pa > 0: p.chip(ans, 600, y + 152 + da, 34, col, pa, font=BOLD)

def p11(p, t):
    c = C(11)
    items = ["Thread Group: 10 users, ramp-up 10", "HTTP Request to localhost:8000", "2 Listeners, saved, run: all GREEN"]
    for j, s in enumerate(items):
        pj, dj = pop(t, c[0] + 0.4 + j * 1.0)
        y = 130 + j * 90 + dj
        p.check(120, y, 26, pj); p.text(s, 170, y, 38, WHITE, SEMI, pj, anchor="lm")
    pn, dn = pop(t, c[1])
    p.rr([70, 420 + dn, 1130, 560 + dn], (40, 24, 12), pn, r=24, outline=ORANGE, width=4)
    p.text("NEXT: LESSON 3", 600, 455 + dn, 28, ORANGE, MONO, pn)
    p.text("Read results like a pro  ·  why averages LIE", 600, 515 + dn, 40, WHITE, BOLD, pn)
    ps, ds = pop(t, c[2] + 2.0)
    pul = 1 + 0.04 * math.sin(t * 7)
    w = 260 * pul; h = 50 * pul
    p.rr([600 - w, 635 - h + ds, 600 + w, 635 + h + ds], RED, ps, r=int(h))
    p.text("SUBSCRIBE  ·  CyRukh", 600, 635 + ds, int(40 * pul), WHITE, BOLD, ps)

PANELS = [("JMeter — empty Test Plan", p0), ("today's plan", p1), ("a safe target: your own computer", p2),
          ("step 1 — Thread Group", p3), ("step 2 — HTTP Request", p4), ("step 3 — Listeners", p5),
          ("step 4 — save & run", p6), ("View Results Tree", p7), ("Summary Report", p8),
          ("the tip that stops freezing", p9), ("quiz", p10), ("recap", p11)]
KEYS = [("Your first JMeter test", [("10 virtual users", 1), ("Step by step", 1)]),
        ("5 steps today", [("Thread Group > HTTP Request", 0), ("Listeners > Save > Run", 0), ("Only test what you own", 3)]),
        ("A safe target", [("python -m http.server 8000", 0), ("localhost, port 8000", 2), ("Yours = safe to test", 3)]),
        ("Step 1: Thread Group", [("Threads (users): 10", 1), ("Ramp-up: 10 s", 2), ("Loop Count: 1", 3)]),
        ("Step 2: HTTP Request", [("Protocol: http", 1), ("Server: localhost (no http://)", 1), ("Port 8000 · GET · Path /", 2)]),
        ("Step 3: Listeners", [("View Results Tree", 0), ("Summary Report", 1)]),
        ("Step 4: Save & Run", [("File > Save Test Plan as", 0), ("first-test.jmx", 1), ("Green Start button", 2)]),
        ("Read each request", [("Green = OK, red = failed", 0), ("Code 200 = OK", 1), ("Response data tab", 2)]),
        ("Read the totals", [("# Samples = 10", 0), ("Avg / Min / Max in ms", 1), ("Error % and Throughput", 1)]),
        ("Don't freeze JMeter", [("Results Tree = debugging only", 1), ("Disable it for big tests", 2), ("Big tests: CLI mode", 2)]),
        ("Test yourself", [("Ramp-up = start speed", 1), ("Server Name = just the name", 3)]),
        ("Lesson 2 done!", [("Next: reading results", 1), ("Subscribe to CyRukh", 2)])]
PARTS = ["Hook", "Plan", "Target", "Threads", "HTTP", "Listeners", "Run", "Results", "Summary", "Tip", "Quiz", "Recap"]

if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 2 · YOUR FIRST TEST PLAN", PARTS)
