import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lesson2"))
from jm_engine import *
import lesson2
from lesson2 import gui, form, menus, callout, user_icon, GX0, GY0, GX1, GY1, DK, MID, BORD, LT

PINK = (236, 72, 153)
lesson2.KIND_COL["assert"] = PINK; lesson2.KIND_COL["cfg"] = GOLD; lesson2.KIND_COL["timer"] = ORANGE
TW = 430; lesson2.TREE_W = TW; FX = GX0 + TW + 30
def C(i): return CUES[i]
OKG = (40, 170, 70); BAD = (220, 50, 50)

def tree(ra=0.0, da=0.0, ja=0.0, csv=0.0, extra=()):
    t = [(0, "plan", "login-test", 1), (1, "tg", "Thread Group", 1)]
    if csv > 0: t.append((2, "cfg", "CSV Data Set Config", csv))
    t.append((2, "samp", "HTTP Request", 1))
    if ra > 0: t.append((3, "assert", "Response Assertion", ra))
    if da > 0: t.append((3, "assert", "Duration Assertion", da))
    if ja > 0: t.append((3, "assert", "JSON Assertion", ja))
    t += [(2, "lis", "View Results Tree", 1)] + list(extra)
    return t

def radio(p, x, y, on, label, a=1.0, size=24, hi=False):
    p.d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=A((255, 255, 255), a), outline=A(ORANGE if hi else MID, a), width=3 if hi else 2)
    if on: p.d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=A((60, 120, 230), a))
    p.text(label, x + 22, y, size, (200, 90, 20) if hi else DK, SEMI, a, anchor="lm")
    return p.tw(label, size, SEMI) + 60

def checkbox(p, x, y, on, a, label, size=24, hi=False):
    p.rr([x - 15, y - 15, x + 15, y + 15], (255, 255, 255), a, r=4, outline=ORANGE if hi else MID, width=3 if hi else 2)
    if on > 0: p.check(x, y, 12, a * on, OKG)
    p.text(label, x + 28, y, size, (200, 90, 20) if hi else DK, SEMI, a, anchor="lm")

def ra_form(p, t, st_field=99, st_rule=99, st_pat=99, pat=""):
    x = FX; y = GY0 + 115
    p.text("Response Assertion", x, y, 32, DK, BOLD, anchor="lm")
    p.text("Field to Test", x, y + 60, 24, MID, BOLD, anchor="lm")
    xx = x
    for j, lab in enumerate(["Text Response", "Response Code", "Response Headers", "URL Sampled"]):
        on = (j == 0 and t > st_field) or (j == 0 and st_field >= 99)
        hi = j == 0 and st_field < t < st_field + 2.5
        if j == 2: xx = x; y += 44
        xx += radio(p, xx + 14, y + 100, on, lab, hi=hi)
    y += 44
    p.text("Pattern Matching Rules", x, y + 120, 24, MID, BOLD, anchor="lm")
    xx = x
    for j, lab in enumerate(["Contains", "Matches", "Equals", "Substring", "Not"]):
        on = j == 0 and t > st_rule
        hi = j == 0 and st_rule < t < st_rule + 2.5
        xx += radio(p, xx + 14, y + 160, on, lab, hi=hi, size=22) - 6
    p.text("Patterns to Test", x, y + 220, 24, MID, BOLD, anchor="lm")
    p.rr([x, y + 245, GX1 - 30, y + 320], (255, 255, 255), 1, r=6, outline=ORANGE if t > st_pat else BORD, width=4 if t > st_pat else 2)
    if pat: p.text(pat, x + 20, y + 282, 30, (200, 90, 20), MONO, anchor="lm")
    p.rr([x, y + 335, x + 110, y + 375], (226, 229, 236), 1, r=6, outline=BORD, width=2); p.text("Add", x + 55, y + 355, 22, DK, SEMI)

def page(p, x, y, w, h, a, ok, label=None):
    p.rr([x, y, x + w, y + h], (250, 250, 252), a, r=14, outline=(160, 164, 176), width=3)
    p.rr([x, y, x + w, y + 36], (210, 214, 222), a, r=14)
    p.text("localhost:8000/login", x + w / 2, y + 18, 18, MID, MONOR, a)
    if ok:
        p.text("Welcome, user01!", x + w / 2, y + h / 2 + 10, 34, OKG, BOLD, a)
    else:
        p.text("Something went wrong", x + w / 2, y + h / 2, 30, BAD, BOLD, a)
        p.text("Please try again later", x + w / 2, y + h / 2 + 44, 22, MID, SEMI, a)
    if label: p.chip(label, x + w / 2, y + h + 40, 26, GREEN, a, font=BOLD, fill=(10, 50, 25))

# ---------------- panels ----------------
def p0(p, t):
    c = C(0)
    if t < c[2]:
        p.text("RAYAN'S TEST", 600, 100, 28, MUTED, MONO)
        for j in range(10):
            a = clamp((t - 0.3 - j * 0.15) / 0.2)
            y = 160 + j * 46
            p.d.ellipse([90, y - 14, 118, y + 14], fill=A(OKG, a))
            p.text("HTTP Request", 135, y, 24, WHITE, SEMI, a, anchor="lm")
            p.text("200 OK", 420, y, 24, GREEN, MONO, a, anchor="lm")
        pp, dp = pop(t, 3.0)
        page(p, 600, 170 + dp, 520, 300, pp, False)
        if t > 3.0:
            pr, dr = pop(t, 4.2)
            p.chip("all GREEN... but WRONG page", 860, 560 + dr, 30, RED, pr, font=BOLD, fill=(60, 14, 20))
        if t > c[1]:
            pb, db = pop(t, c[1])
            p.rr([60, 140 + db, 1140, 640 + db], (20, 14, 22), pb, r=26, outline=PINK, width=5)
            p.glow("STOP trusting 200 OK", 600, 300 + db, 74, WHITE, pb, blur=14)
            p.glow("Add ONE assertion", 600, 440 + db, 74, PINK, pb, blur=16)
    else:
        ti = clamp((t - c[2]) / 0.4)
        p.rr([0, 60, PW, PH], PANEL, ti, r=0)
        p.chip("LESSON 5", 600, 150, 34, ORANGE, ti, fill=(60, 30, 10))
        p.glow("Is the answer", 600, 290, 100, WHITE, ti, blur=16)
        p.glow("CORRECT?", 600, 420, 130, PINK, ti, blur=22)
        for j, (s, col) in enumerate([("ASSERTIONS", PINK), ("TEST DATA", GOLD)]):
            pj, dj = pop(t, c[2] + 1.5 + j * 0.5)
            p.chip(s, 400 + j * 400, 580 + dj, 36, col, pj * ti, font=BOLD)

def p1(p, t):
    c = C(1)
    if t < c[2]:
        p.text("TODAY", 600, 110, 28, MUTED, MONO)
        items = [("RESPONSE", "Assertion", PINK), ("DURATION", "Assertion", CYAN), ("JSON", "Assertion", GREEN), ("CSV", "test data", GOLD)]
        for j, (s, s2, col) in enumerate(items):
            pj, dj = pop(t, c[0] + 0.5 + j * 0.9)
            x = 165 + j * 290; y = 250 + dj
            p.rr([x - 130, y - 85, x + 130, y + 85], CARD, pj, r=20, outline=col, width=4)
            p.text(str(j + 1), x, y - 45, 34, col, BOLD, pj)
            p.text(s, x, y + 5, 30, WHITE, MONO, pj); p.text(s2, x, y + 48, 24, MUTED, SEMI, pj)
        pb, db = pop(t, c[1])
        p.rr([140, 430 + db, 1060, 620 + db], (40, 24, 12), pb, r=24, outline=ORANGE, width=4)
        p.text("STAY TILL THE END", 600, 480 + db, 28, ORANGE, MONO, pb)
        p.text("the CSV mistake that creates a FAKE user", 600, 550 + db, 36, WHITE, BOLD, pb)
    else:
        pa, da = pop(t, c[2] + 0.1)
        p.rr([150, 120 + da, 1050, 330 + da], CARD, pa, r=24, outline=CYAN, width=4)
        p.text("SAME SAFE TARGET", 600, 170 + da, 28, CYAN, MONO, pa)
        p.text("your own test app", 600, 250 + da, 54, WHITE, MONO, pa)
        for j, (lab, ok, col) in enumerate([("you OWN it, or have permission", True, GREEN), ("someone else's site", False, RED)]):
            pj, dj = pop(t, c[3] + 1.5 + j * 0.8)
            y = 430 + j * 110 + dj
            p.rr([150, y - 45, 1050, y + 45], CARD, pj, r=20, outline=col, width=3)
            (p.check(210, y, 26, pj) if ok else p.cross(210, y, 22, pj, wd=9))
            p.text(lab, 260, y, 36, WHITE, SEMI, pj, anchor="lm")

def p2(p, t):
    c = C(2)
    if t < c[2]:
        p.text("ASSERTION = A CHECK ON THE ANSWER", 600, 100, 28, MUTED, MONO)
        pa, da = pop(t, c[0] + 0.5)
        p.rr([80, 170 + da, 340, 330 + da], CARD, pa, r=20, outline=CYAN, width=4); p.text("response", 210, 250 + da, 34, WHITE, MONO, pa)
        pb, db = pop(t, c[0] + 1.6)
        p.text("→", 420, 250 + db, 70, MUTED, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", pb)
        p.rr([500, 170 + db, 760, 330 + db], (40, 14, 30), pb, r=20, outline=PINK, width=4); p.text("assertion", 630, 250 + db, 34, PINK, MONO, pb)
        p.text("→", 840, 250 + db, 70, MUTED, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", pb)
        pc, dc = pop(t, c[0] + 3.0)
        p.d.ellipse([920, 180 + dc, 1000, 260 + dc], fill=A(OKG, pc)); p.text("pass", 1060, 220 + dc, 30, GREEN, BOLD, pc)
        p.d.ellipse([920, 270 + dc, 1000, 350 + dc], fill=A(BAD, pc)); p.text("fail", 1060, 310 + dc, 30, RED, BOLD, pc)
        pd, dd = pop(t, c[0] + 5.0)
        p.chip("fails = RED, even with 200 OK", 600, 450 + dd, 34, RED, pd, font=BOLD, fill=(60, 14, 20))
        if t > c[1]:
            pe, de = pop(t, c[1] + 0.3)
            p.chip("checks the ANSWER, not just the hand-in", 600, 570 + de, 30, GOLD, pe, font=BOLD, fill=(60, 45, 10))
        return
    gui(p, 1, tree(ra=clamp((t - c[2] - 3.6) / 0.3)), sel=2, title="login-test.jmx")
    menus(p, 1, 190, GY0 + 240, [(["Add", "Insert Parent", "Cut", "Copy"], 0),
                                 (["Config Element", "Timer", "Pre Processors", "Post Processors", "Assertions", "Listener"], 4),
                                 (["Response Assertion", "Duration Assertion", "JSON Assertion", "Size Assertion"], 0)], t, c[2] + 0.6, 0.9)

def p3(p, t):
    c = C(3)
    gui(p, 1, tree(ra=1), sel=3, title="login-test.jmx")
    pat = "Welcome" if t > c[1] + 2.2 else ""
    ra_form(p, t, st_field=c[0] + 0.3, st_rule=c[0] + 2.2, st_pat=c[1] + 1.2, pat=pat)
    if t > c[2]:
        pa, da = pop(t, c[2] + 0.3)
        callout(p, "no 'Welcome' = FAILED", 880, 640 + da, RED, pa, 30)

def p4(p, t):
    c = C(4)
    if t < c[1]:
        gui(p, 1, tree(ra=1), sel=4, title="login-test.jmx")
        x0 = GX0 + TW + 20
        p.rr([x0, GY0 + 100, x0 + 280, GY1 - 16], (255, 255, 255), 1, r=6, outline=BORD, width=2)
        for j in range(10):
            a = clamp((t - 0.6 - j * 0.2) / 0.2)
            y = GY0 + 128 + j * 46
            bad = j in (2, 3, 6, 7)
            if j == 2 and t > c[0] + 4: p.d.rectangle([x0 + 4, y - 21, x0 + 276, y + 21], fill=A((210, 225, 255), 1))
            p.d.ellipse([x0 + 14, y - 11, x0 + 36, y + 11], fill=A(BAD if bad else OKG, a))
            p.text("HTTP Request", x0 + 48, y, 22, DK, SEMI, a, anchor="lm")
        dx = x0 + 295
        p.rr([dx, GY0 + 100, GX1 - 16, GY1 - 16], (255, 255, 255), 1, r=6, outline=BORD, width=2)
        p.rr([dx + 10, GY0 + 110, dx + 220, GY0 + 150], (60, 120, 230), 1, r=6); p.text("Sampler result", dx + 115, GY0 + 130, 21, WHITE, SEMI)
        if t > c[0] + 4:
            rows = [("Response code:", "200", DK), ("Assertion failure:", "true", BAD), ("Failure message:", "", DK)]
            for j, (a_, b_, col) in enumerate(rows):
                pj = clamp((t - c[0] - 4.2 - j * 0.6) / 0.3)
                y = GY0 + 200 + j * 56
                p.text(a_, dx + 20, y, 22, MID, SEMI, pj, anchor="lm"); p.text(b_, dx + 230, y, 26, col, MONO, pj, anchor="lm")
            pm = clamp((t - c[0] - 6.0) / 0.3)
            p.text("Test failed: text expected", dx + 20, GY0 + 360, 20, BAD, MONOR, pm, anchor="lm")
            p.text("to contain /Welcome/", dx + 20, GY0 + 392, 20, BAD, MONOR, pm, anchor="lm")
        return
    gui(p, 1, tree(ra=1, extra=[(2, "lis", "Assertion Results", clamp((t - c[1] - 0.5) / 0.3))]), sel=5, title="login-test.jmx")
    x0 = FX
    p.text("Assertion Results", x0, GY0 + 115, 30, DK, BOLD, anchor="lm")
    p.rr([x0, GY0 + 150, GX1 - 30, GY1 - 20], (255, 255, 255), 1, r=6, outline=BORD, width=2)
    for j in range(4):
        pj = clamp((t - c[1] - 1.2 - j * 0.4) / 0.3)
        y = GY0 + 190 + j * 90
        p.text("HTTP Request", x0 + 20, y, 24, DK, BOLD, pj, anchor="lm")
        p.text("  Response Assertion: text expected to contain /Welcome/", x0 + 20, y + 36, 19, BAD, MONOR, pj, anchor="lm")
    if t > c[2]:
        pg, dg = pop(t, c[2])
        callout(p, "GREEN = really CORRECT", 820, 640 + dg, GREEN, pg, 32)

def p5(p, t):
    c = C(5)
    under_tg = t > c[1]
    items = [(0, "plan", "login-test", 1), (1, "tg", "Thread Group", 1)]
    if under_tg: items.append((2, "assert", "Response Assertion", 1))
    items += [(2, "samp", "Login request", 1)]
    if not under_tg: items.append((3, "assert", "Response Assertion", 1))
    items += [(2, "samp", "Home page", 1), (2, "samp", "Search", 1), (2, "lis", "View Results Tree", 1)]
    gui(p, 1, items, sel=-1, title="login-test.jmx")
    y0 = GY0 + 116
    rows = [r[2] for r in items]
    def ypos(label): return y0 + rows.index(label) * 50
    pa = clamp((t - c[0] - 1.5) / 0.3) if not under_tg else clamp((t - c[1] - 0.8) / 0.3)
    targets = ["Login request"] if not under_tg else ["Login request", "Home page", "Search"]
    for k, lab in enumerate(targets):
        y = ypos(lab)
        p.d.rounded_rectangle([GX0 + 40, y - 21, GX0 + TW - 10, y + 21], 6, outline=A(PINK, pa), width=4)
    x = FX + 20
    if not under_tg:
        p.rr([x, 200, GX1 - 40, 360], (40, 14, 30), pa, r=20, outline=PINK, width=4)
        p.text("Under ONE request", (x + GX1 - 40) / 2, 250, 34, PINK, BOLD, pa)
        p.text("checks only THAT request", (x + GX1 - 40) / 2, 310, 30, WHITE, SEMI, pa)
    else:
        p.rr([x, 200, GX1 - 40, 360], (40, 14, 30), pa, r=20, outline=PINK, width=4)
        p.text("Under the THREAD GROUP", (x + GX1 - 40) / 2, 250, 34, PINK, BOLD, pa)
        p.text("checks EVERY request in it", (x + GX1 - 40) / 2, 310, 30, WHITE, SEMI, pa)
    if t > c[2]:
        pg, dg = pop(t, c[2] + 0.4)
        callout(p, "'Welcome' check: login request only", 810, 520 + dg, GREEN, pg, 26)

def p6(p, t):
    c = C(6)
    gui(p, 1, tree(ra=1, da=clamp((t - c[0] - 1.0) / 0.3)), sel=4 if t > c[0] + 1.0 else 2, title="login-test.jmx")
    if t > c[0] + 1.2:
        v = "2000" if t > c[1] + 2.0 else ""
        form(p, 1, "Duration Assertion", x=FX, fields=[("Duration in milliseconds:", v, 1, t > c[1] + 1.2)], valx=FX + 340)
    if t > c[1] + 3.0:
        x0, x1, y = FX + 20, GX1 - 50, 470
        p.d.line([(x0, y), (x1, y)], fill=A(MID, 1), width=4)
        for s in range(5):
            xx = x0 + (x1 - x0) * s / 4
            p.d.line([(xx, y - 8), (xx, y + 8)], fill=A(MID, 1), width=3); p.text(f"{s * 0.75:g} s" if s else "0", xx, y + 30, 20, MID, MONOR)
        lim = x0 + (x1 - x0) * 2 / 3
        p.d.line([(lim, y - 70), (lim, y + 10)], fill=A(BAD, 1), width=4); p.text("2 s", lim, y - 86, 24, BAD, BOLD)
        for k, v in enumerate([0.8, 1.2, 1.7, 2.6]):
            pk = clamp((t - c[1] - 3.4 - k * 0.5) / 0.3)
            xx = x0 + (x1 - x0) * v / 3
            p.d.ellipse([xx - 14, y - 40 - 14, xx + 14, y - 40 + 14], fill=A(BAD if v > 2 else OKG, pk))
    if t > c[2]:
        pg, dg = pop(t, c[2])
        callout(p, "correct but TOO SLOW = fail", 800, 610 + dg, RED, pg, 30)

def p7(p, t):
    c = C(7)
    if t < c[1]:
        p.text("AN API ANSWER (JSON)", 600, 100, 28, MUTED, MONO)
        pa, da = pop(t, 0.5)
        p.rr([250, 160 + da, 950, 520 + da], (8, 10, 14), pa, r=18, outline=LINE, width=3)
        for j, (s, col) in enumerate([("{", WHITE), ('  "status": "ok",', GREEN), ('  "user": "user01",', WHITE), ('  "items": 3', WHITE), ("}", WHITE)]):
            p.text(s, 300, 220 + j * 60 + da, 36, col, MONO, clamp((t - 1.0 - j * 0.2) / 0.3), anchor="lm")
        return
    gui(p, 1, tree(ra=1, da=1, ja=1), sel=5, title="login-test.jmx")
    x = FX; y = GY0 + 115
    p.text("JSON Assertion", x, y, 32, DK, BOLD, anchor="lm")
    p.text("Assert JSON Path exists:", x, y + 75, 24, MID, SEMI, anchor="lm")
    h1 = c[1] + 1.0 < t < c[1] + 4.5
    p.rr([x + 320, y + 50, GX1 - 30, y + 100], (255, 255, 255), 1, r=8, outline=ORANGE if h1 else BORD, width=4 if h1 else 2)
    if t > c[1] + 1.5: p.text("$.status", x + 340, y + 75, 28, (200, 90, 20), MONO, anchor="lm")
    tick = clamp((t - c[1] - 4.5) / 0.3)
    checkbox(p, x + 16, y + 150, tick, 1, "Additionally assert value", hi=c[1] + 4.3 < t < c[1] + 6)
    checkbox(p, x + 16, y + 205, 1, 1, "Match as regular expression")
    p.text("Expected Value:", x, y + 270, 24, MID, SEMI, anchor="lm")
    h2 = t > c[1] + 6.0
    p.rr([x + 320, y + 245, GX1 - 30, y + 295], (255, 255, 255), 1, r=8, outline=ORANGE if h2 else BORD, width=4 if h2 else 2)
    if t > c[1] + 6.5: p.text("ok", x + 340, y + 270, 28, (200, 90, 20), MONO, anchor="lm")
    if t > c[2]:
        pg, dg = pop(t, c[2])
        callout(p, "reads the JSON: status really 'ok'?", 810, 620 + dg, GREEN, pg, 26)

def p8(p, t):
    c = C(8)
    p.text("THE LOGIN TEST", 600, 100, 28, MUTED, MONO)
    diff = t > c[2]
    for j in range(10):
        a = clamp((t - 0.4 - j * 0.15) / 0.2)
        x = 130 + j * 104; y = 230
        user_icon(p, x, y, 34, ORANGE if j % 2 else CYAN, a)
        lab = f"user{j + 1:02d}" if diff else "testuser"
        p.text(lab, x, y + 80, 20, GREEN if diff else MUTED, MONO, a)
    if t > c[1] and not diff:
        pb, db = pop(t, c[1] + 0.3)
        p.chip("1 shared account ≠ real traffic", 600, 450 + db, 34, RED, pb, font=BOLD, fill=(60, 14, 20))
    if diff:
        pc, dc = pop(t, c[2] + 0.2)
        p.chip("FIX: one test user per line in a CSV file", 600, 450 + dc, 32, GREEN, pc, font=BOLD, fill=(10, 50, 25))

def csvfile(p, x, y, a, header=False, hi_header=0.0):
    rows = (["username,password"] if header else []) + [f"user{k:02d},Test#{k:02d}pw" for k in range(1, 6)]
    p.rr([x, y, x + 470, y + 60 + 52 * len(rows)], (8, 10, 14), a, r=16, outline=LINE, width=3)
    p.text("users.csv", x + 235, y + 28, 22, MUTED, MONOR, a)
    for j, r in enumerate(rows):
        yy = y + 80 + j * 52
        if header and j == 0 and hi_header > 0: p.rr([x + 12, yy - 22, x + 458, yy + 22], (90, 20, 30), a * hi_header, r=8)
        p.text(r, x + 30, yy, 28, GOLD if (header and j == 0) else WHITE, MONO, a, anchor="lm")

def p9(p, t):
    c = C(9)
    if t < c[1]:
        pa, da = pop(t, c[0] + 0.3)
        csvfile(p, 365, 120 + da, pa)
        pb, db = pop(t, c[0] + 3.0)
        p.chip("username , password   ·   one user per line", 600, 620 + db, 28, GOLD, pb, font=BOLD, fill=(60, 45, 10))
        return
    csva = clamp((t - c[1] - 4.0) / 0.3)
    gui(p, 1, tree(ra=1, csv=csva), sel=2 if csva > 0.5 else 1, title="login-test.jmx")
    if t < c[2]:
        menus(p, 1 - csva, 180, GY0 + 190, [(["Add", "Insert Parent", "Cut", "Copy"], 0),
                                       (["Sampler", "Logic Controller", "Config Element", "Timer", "Assertions"], 2),
                                       (["CSV Data Set Config", "HTTP Header Manager", "HTTP Cookie Manager", "User Defined Variables"], 0)], t, c[1] + 0.5, 0.9)
        return
    f1 = t > c[2] + 0.8; f2 = t > c[2] + 2.8
    form(p, 1, "CSV Data Set Config", x=FX, fields=[("Filename:", "users.csv" if f1 else "", 1, f1 and not f2), ("File encoding:", "UTF-8", 1, False),
                                                     ("Variable Names:", "username,password" if f2 else "", 1, f2), ("Ignore first line:", "False", 1, False),
                                                     ("Delimiter:", ",", 1, False), ("Recycle on EOF?:", "True", 1, False)], valx=FX + 260)

def p10(p, t):
    c = C(10)
    if t < c[1]:
        gui(p, 1, tree(ra=1, csv=1), sel=3, title="login-test.jmx")
        form(p, 1, "HTTP Request  ·  Parameters", x=FX, fields=[("username", "${username}" if t > c[0] + 4.0 else "testuser", 1, t > c[0] + 3.6),
                                                       ("password", "${password}" if t > c[0] + 6.5 else "Test#pw", 1, t > c[0] + 6.1)], valx=FX + 230)
        if t > c[0] + 7.0:
            pa, da = pop(t, c[0] + 7.0)
            callout(p, "${name} = value from the CSV", 800, 520 + da, GOLD, pa, 30)
        return
    p.text("EACH USER READS THE NEXT LINE", 600, 100, 28, MUTED, MONO)
    csvfile(p, 640, 150, 1)
    n = int(clamp((t - c[1] - 0.8) / 5.0) * 10)
    for j in range(min(n + 1, 10)):
        a = clamp((t - c[1] - 0.8 - j * 0.5) / 0.3)
        y = 170 + j * 48
        user_icon(p, 110, y + 8, 18, ORANGE if j % 2 else CYAN, a)
        p.text(f"user {j + 1:>2}  →  user{(j % 5) + 1:02d}", 150, y, 26, GREEN if j < 5 else GOLD, MONO, a, anchor="lm")
    if t > c[1] + 4.0:
        pr, dr = pop(t, c[1] + 4.0)
        p.chip("end of file: back to the top", 875, 520 + dr, 24, GOLD, pr, font=BOLD, fill=(60, 45, 10))
    if t > c[2]:
        pg, dg = pop(t, c[2])
        p.chip("different logins!", 875, 610 + dg, 32, GREEN, pg, font=BOLD, fill=(10, 50, 25))

def p11(p, t):
    c = C(11)
    if t < c[1]:
        pa, da = pop(t, 0.3)
        csvfile(p, 80, 110 + da, pa, header=True, hi_header=clamp((t - c[0] - 2.5) / 0.3))
        pb, db = pop(t, c[0] + 4.0)
        p.rr([620, 200 + db, 1130, 420 + db], (255, 255, 255), pb, r=16, outline=ORANGE, width=4)
        p.text("CSV Data Set Config", 875, 245 + db, 26, DK, BOLD, pb)
        p.text("Ignore first line:", 650, 330 + db, 26, MID, SEMI, pb, anchor="lm")
        p.text("True" if t > c[0] + 5.5 else "False", 1000, 330 + db, 30, (200, 90, 20), MONO, pb, anchor="lm")
        return
    pa, da = pop(t, c[1])
    csvfile(p, 80, 110, 1, header=True, hi_header=1)
    p.rr([620, 150 + da, 1130, 430 + da], (60, 14, 20), pa, r=20, outline=RED, width=4)
    p.text("Without it:", 875, 200 + da, 30, RED, BOLD, pa)
    p.text('user = "username"', 875, 270 + da, 30, WHITE, MONO, pa)
    p.text("login FAILS", 875, 340 + da, 36, RED, BOLD, pa)
    p.text("(not the server's fault)", 875, 395 + da, 24, MUTED, SEMI, pa)
    if t > c[2]:
        pg, dg = pop(t, c[2])
        p.chip("header line = Ignore first line: True", 600, 640 + dg, 30, GREEN, pg, font=BOLD, fill=(10, 50, 25))

def p12(p, t):
    c = C(12)
    a, dy = pop(t, 0.1)
    p.glow("QUICK QUIZ", 600, 120 + dy, 70, GOLD, a, blur=14)
    qs = [("200 OK, but the page shows an error. No assertion: green or red?", "GREEN (so add an assertion!)", CYAN, 0, 1),
          ("Every response must be faster than 1.5 s. Which assertion, what value?", "Duration Assertion: 1500 ms", ORANGE, 2, 3)]
    for j, (q, ans, col, qi, ai) in enumerate(qs):
        pq, dq = pop(t, c[qi])
        y = 210 + j * 250 + dq
        p.rr([70, y, 1130, y + 220], CARD, pq, r=22, outline=col, width=4)
        for m, ln_ in enumerate(p.wrap(q, 36, 1000)): p.text(ln_, 600, y + 45 + m * 46, 36, WHITE, SEMI, pq)
        if t < c[ai] and pq > 0:
            rem = max(0, c[ai] - t); p.text(f"pause & answer  {rem:.0f}", 600, y + 172, 30, MUTED, MONO, pq)
        pa, da = pop(t, c[ai])
        if pa > 0: p.chip(ans, 600, y + 172 + da, 32, col, pa, font=BOLD)

def p13(p, t):
    c = C(13)
    items = ["200 OK only means 'answered'", "Response / Duration / JSON Assertion", "Scope: one request or the whole group", "CSV file = a different user each time"]
    for j, s in enumerate(items):
        pj, dj = pop(t, c[0] + 0.4 + j * 1.4)
        y = 120 + j * 72 + dj
        p.check(120, y, 24, pj); p.text(s, 170, y, 34, WHITE, SEMI, pj, anchor="lm")
    pn, dn = pop(t, c[1])
    p.rr([70, 430 + dn, 1130, 560 + dn], (40, 24, 12), pn, r=24, outline=ORANGE, width=4)
    p.text("NEXT: LESSON 6", 600, 465 + dn, 28, ORANGE, MONO, pn)
    p.text("Record a real user + changing tokens", 600, 522 + dn, 40, WHITE, BOLD, pn)
    ps, ds = pop(t, c[2] + 2.0)
    pul = 1 + 0.04 * math.sin(t * 7)
    w = 260 * pul; h = 50 * pul
    p.rr([600 - w, 640 - h + ds, 600 + w, 640 + h + ds], RED, ps, r=int(h))
    p.text("SUBSCRIBE  ·  CyRukh", 600, 640 + ds, int(40 * pul), WHITE, BOLD, ps)

PANELS = [("all green... but wrong?", p0), ("today's plan", p1), ("what an assertion is", p2), ("Response Assertion", p3),
          ("run it again", p4), ("where you put it", p5), ("Duration Assertion", p6), ("JSON Assertion", p7),
          ("one user for everyone?", p8), ("CSV Data Set Config", p9), ("variables", p10), ("the CSV tip", p11), ("quiz", p12), ("recap", p13)]
KEYS = [("Is the answer correct?", [("200 OK = server answered", 1), ("Not: answer is right", 1), ("Lesson 5", 2)]),
        ("Today", [("3 assertions", 0), ("Test data from a CSV", 0), ("Only test what you own", 3)]),
        ("Assertion", [("A check on the response", 0), ("Fail = red, even 200 OK", 0), ("Add > Assertions", 2)]),
        ("Response Assertion", [("Field: Text Response", 0), ("Rule: Contains", 0), ("Pattern: Welcome", 1)]),
        ("Read the result", [("Failed = red", 0), ("Failure message shown", 0), ("Assertion Results listener", 1)]),
        ("Scope", [("Under a request: that one", 0), ("Under Thread Group: all", 1)]),
        ("Duration Assertion", [("Fails slow responses", 0), ("2000 ms = 2 s limit", 1)]),
        ("JSON Assertion", [("JSON Path: $.status", 1), ("Expected Value: ok", 1)]),
        ("Test data", [("Real users differ", 1), ("One user per CSV line", 2)]),
        ("CSV Data Set Config", [("users.csv", 0), ("Add > Config Element", 1), ("Variable Names", 2)]),
        ("Variables", [("${username} ${password}", 0), ("Next line each loop", 1), ("Recycles at the end", 1)]),
        ("The CSV tip", [("Header line?", 0), ("Ignore first line: True", 0), ("Else a fake user fails", 1)]),
        ("Test yourself", [("200 OK = green", 1), ("Duration 1500 ms", 3)]),
        ("Lesson 5 done!", [("Next: recording", 1), ("Subscribe to CyRukh", 2)])]
PARTS = ["Hook", "Plan", "Assert", "Response", "Result", "Scope", "Duration", "JSON", "Data", "CSV", "Vars", "Tip", "Quiz", "Recap"]

if __name__ == "__main__":
    main(PANELS, KEYS, "LESSON 5 · ASSERTIONS + TEST DATA", PARTS)
